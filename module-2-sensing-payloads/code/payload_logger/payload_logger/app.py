"""The logger's main loop and command line."""

from __future__ import annotations

import argparse
import json
import logging
import os
import shutil
import signal
import sys

from . import config
from .camera import Camera, FakeCamera
from .clock import SimClock, SystemClock
from .csvlog import PhotoLog
from .messages import GpsStatus, Position, SystemTime
from .sources import MavlinkSource, ReplaySource, SourceError, SyntheticSource
from .timesync import TimeSync, format_utc
from .trigger import DistanceTrigger

log = logging.getLogger("payload_logger")

EXIT_OK = 0
EXIT_CONFIG = 2      # a setting is missing or wrong
EXIT_SOURCE = 3      # no position data
EXIT_CAMERA = 4      # the camera stopped working
EXIT_DISK = 5        # the SD card is nearly full

MAX_CAMERA_FAILURES = 3

# A burst is a few extra photos taken without moving, asked for by another
# program (the Module 4 detector) through a small file in the output folder.
BURST_REQUEST_FILE = "burst_request.json"
BURST_MAX_COUNT = 20


class Stop(Exception):
    def __init__(self, code: int, reason: str):
        super().__init__(reason)
        self.code = code
        self.reason = reason


class PayloadLogger:
    """Ties a position source, a trigger, a camera and the CSV log together."""

    def __init__(self, source, camera: Camera, trigger: DistanceTrigger, out_dir: str,
                 clock=None, time_source: str = "gps", min_free_mb: float = 500.0,
                 max_photos: int | None = None, free_mb=None, burst_interval_s: float = 0.5):
        if time_source not in ("gps", "pi"):
            raise ValueError("time_source must be 'gps' or 'pi'")
        self.source = source
        self.camera = camera
        self.trigger = trigger
        self.out_dir = out_dir
        self.clock = clock or SystemClock()
        self.time_source = time_source
        self.min_free_mb = min_free_mb
        self.max_photos = max_photos
        self._free_mb = free_mb or self._disk_free_mb
        self.timesync = TimeSync()
        self.gps: GpsStatus | None = None
        self.seq = 0
        self._camera_failures = 0
        self._waiting_reason = ""
        self.csv_path = os.path.join(out_dir, "photos.csv")
        self.burst_path = os.path.join(out_dir, BURST_REQUEST_FILE)
        self.burst_interval_s = burst_interval_s
        self._burst_left = 0
        self._burst_event = ""
        self._burst_last = float("-inf")
        self.log: PhotoLog | None = None  # opened at the first photo, so failed starts leave no empty folders

    def _disk_free_mb(self) -> float:
        path = os.path.abspath(self.out_dir)
        while not os.path.isdir(path):
            path = os.path.dirname(path)
        return shutil.disk_usage(path).free / 1e6

    def _wait(self, reason: str) -> None:
        """Log why no photos are being taken, once per reason."""
        if reason != self._waiting_reason:
            self._waiting_reason = reason
            if reason:
                log.warning("not taking photos: %s", reason)

    def handle(self, ev) -> None:
        if isinstance(ev, SystemTime):
            was_valid = self.timesync.valid
            self.timesync.update(ev)
            if self.timesync.valid and not was_valid:
                offset = self.timesync.offset_s(ev.mono_s, self.clock.time())
                log.info("GPS time received. Pi clock is %.1f s %s GPS time",
                         abs(offset), "behind" if offset > 0 else "ahead of")
        elif isinstance(ev, GpsStatus):
            self.gps = ev
        elif isinstance(ev, Position):
            self._on_position(ev)

    def _on_position(self, pos: Position) -> None:
        now = self.clock.monotonic()
        if self.gps is None or self.gps.fix_type < 3:
            self._wait("no 3D GPS fix yet")
            return
        if self.time_source == "gps" and not self.timesync.valid:
            self._wait("no GPS time yet (SYSTEM_TIME is still zero)")
            return
        self._check_burst_request()
        if self._burst_left > 0:
            self._burst_step(pos, now)
            return
        if not self.trigger.should_fire(pos, self.gps, now):
            return
        self._wait("")
        self._check_disk()
        self._take_photo(pos, now)
        if self.max_photos is not None and self.seq >= self.max_photos:
            raise Stop(EXIT_OK, f"reached {self.max_photos} photos")

    def _check_disk(self) -> None:
        free = self._free_mb()
        if free < self.min_free_mb:
            raise Stop(EXIT_DISK, f"only {free:.0f} MB free in {self.out_dir}, need {self.min_free_mb:.0f} MB. "
                                  "Copy the photos off the card and delete them.")

    # ---- bursts ---------------------------------------------------------

    def _clear_burst_request(self) -> None:
        try:
            os.remove(self.burst_path)
        except FileNotFoundError:
            pass

    def _check_burst_request(self) -> None:
        """Start a burst if burst_request.json has appeared in the output folder.

        The file holds {"count": 5, "event_id": 3}. The file is deleted when
        the last burst photo is logged, which is how the asker knows it is done.
        A file that cannot be read is deleted and ignored.
        """
        if self._burst_left > 0 or not os.path.exists(self.burst_path):
            return
        try:
            with open(self.burst_path, encoding="utf-8") as f:
                request = json.load(f)
            count = int(request["count"])
            event = str(request.get("event_id", ""))
        except (OSError, ValueError, KeyError, TypeError) as exc:
            log.error("ignoring %s: %s", BURST_REQUEST_FILE, exc)
            self._clear_burst_request()
            return
        if count < 1:
            log.error("ignoring %s: count is %d", BURST_REQUEST_FILE, count)
            self._clear_burst_request()
            return
        if count > BURST_MAX_COUNT:
            log.warning("burst of %d asked for, taking %d", count, BURST_MAX_COUNT)
            count = BURST_MAX_COUNT
        self._burst_left = count
        self._burst_event = event
        log.info("burst of %d photos started, event %s", count, event or "(none)")

    def _burst_step(self, pos: Position, now: float) -> None:
        """Take the next burst photo if the burst interval has passed."""
        if now - self._burst_last < self.burst_interval_s:
            return
        self._wait("")
        self._check_disk()
        before = self.seq
        self._take_photo(pos, now, burst_event=self._burst_event or "burst")
        self._burst_last = now
        if self.seq > before:
            self._burst_left -= 1
        if self._burst_left == 0:
            self._clear_burst_request()
            log.info("burst finished")

    def _take_photo(self, pos: Position, now: float, burst_event: str = "") -> None:
        if self.log is None:
            os.makedirs(self.out_dir, exist_ok=True)
            self.log = PhotoLog(self.csv_path)
        seq = self.seq + 1
        filename = f"IMG_{seq:05d}.jpg"
        dist = self.trigger.distance_since_last(pos)
        pi_wall = self.clock.time()
        offset = self.timesync.offset_s(now, pi_wall)
        # Time of the position message, not of this line of code.
        if self.time_source == "gps":
            stamp = self.timesync.utc_at(pos.mono_s)
        else:
            stamp = pi_wall - (now - pos.mono_s)
        try:
            info = self.camera.capture(os.path.join(self.out_dir, filename))
        except Exception as exc:
            self._camera_failures += 1
            log.error("camera capture failed (%d in a row): %s", self._camera_failures, exc)
            if self._camera_failures >= MAX_CAMERA_FAILURES:
                raise Stop(EXIT_CAMERA, "camera failed three times in a row. Check the ribbon cable W4 "
                                        "at both ends, then run: rpicam-hello --list-cameras") from exc
            return
        self._camera_failures = 0
        self.seq = seq
        self.trigger.fired(pos)
        self.log.write(
            seq=seq,
            time_utc=format_utc(stamp),
            lat=pos.lat,
            lon=pos.lon,
            alt_m=pos.alt_rel_m,
            alt_msl_m=pos.alt_msl_m,
            heading_deg=pos.heading_deg,
            groundspeed_m_s=pos.groundspeed_m_s,
            fix_type=self.gps.fix_type,
            satellites=self.gps.satellites,
            hdop=self.gps.hdop,
            dist_from_prev_m=dist,
            pos_age_s=now - pos.mono_s,
            clock_offset_s=offset,
            time_source=self.time_source,
            exposure_us=info.exposure_us,
            analogue_gain=info.analogue_gain,
            lens_position=info.lens_position,
            burst_event=burst_event,
            filename=filename,
        )
        log.info("photo %d at %.7f, %.7f, %.1f m%s", seq, pos.lat, pos.lon, pos.alt_rel_m,
                 "" if dist is None else f", {dist:.1f} m from the last one")

    def run(self) -> int:
        """Run until the source ends or something stops us. Returns an exit code."""
        code = EXIT_OK
        try:
            for ev in self.source.events():
                self.handle(ev)
        except Stop as stop:
            code = stop.code
            (log.info if code == EXIT_OK else log.error)("stopping: %s", stop.reason)
        except SourceError as exc:
            code = EXIT_SOURCE
            log.error("stopping: %s", exc)
        except KeyboardInterrupt:
            log.info("stopping: interrupted")
        finally:
            self.close()
        log.info("%d photos logged in %s", self.seq, self.csv_path)
        return code

    def close(self) -> None:
        if self.log is not None:
            self.log.close()
        self.camera.close()
        self.source.close()


# ------------------------------------------------------------- command line

def _env(name: str, default=None):
    value = os.environ.get(name)
    return default if value in (None, "") else value


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="payload_logger",
        description="Take a photo every set distance and log where each one was taken. "
                    "Every option can also be set with the PAYLOAD_ environment variable shown.",
    )
    p.add_argument("--source", choices=("mavlink", "replay", "synthetic"),
                   default=_env("PAYLOAD_SOURCE", "mavlink"), help="PAYLOAD_SOURCE")
    p.add_argument("--device", default=_env("PAYLOAD_DEVICE", "/dev/serial0"),
                   help="serial device or pymavlink address. PAYLOAD_DEVICE")
    p.add_argument("--baud", type=int, default=int(_env("PAYLOAD_BAUD", "921600")), help="PAYLOAD_BAUD")
    p.add_argument("--replay-file", default=_env("PAYLOAD_REPLAY_FILE"), help="JSON lines recording for --source replay")
    p.add_argument("--camera", choices=("pi", "fake"), default=_env("PAYLOAD_CAMERA", "pi"), help="PAYLOAD_CAMERA")
    p.add_argument("--out", default=_env("PAYLOAD_OUT", "./survey-data"),
                   help="folder for photos.csv and the photos. PAYLOAD_OUT")
    p.add_argument("--new-run-folder", action="store_true", default=_env("PAYLOAD_NEW_RUN_FOLDER", "0") == "1",
                   help="write into a new numbered folder under --out each start. PAYLOAD_NEW_RUN_FOLDER=1")
    p.add_argument("--trigger-distance", type=float, default=_env("PAYLOAD_TRIGGER_DISTANCE_M"),
                   help="meters between photos. Default: config.trigger_distance_m(). PAYLOAD_TRIGGER_DISTANCE_M")
    p.add_argument("--min-interval", type=float, default=float(_env("PAYLOAD_MIN_INTERVAL_S", "1.0")),
                   help="shortest time between photos, seconds. PAYLOAD_MIN_INTERVAL_S")
    p.add_argument("--min-height", type=float, default=_env("PAYLOAD_MIN_HEIGHT_M"),
                   help="take photos only at or above this height over takeoff, meters. PAYLOAD_MIN_HEIGHT_M")
    p.add_argument("--exposure-us", type=int, default=_env("PAYLOAD_EXPOSURE_US"), help="PAYLOAD_EXPOSURE_US")
    p.add_argument("--gain", type=float, default=_env("PAYLOAD_GAIN"), help="PAYLOAD_GAIN")
    p.add_argument("--lens-position", type=float, default=_env("PAYLOAD_LENS_POSITION"), help="PAYLOAD_LENS_POSITION")
    p.add_argument("--time-source", choices=("gps", "pi"), default=_env("PAYLOAD_TIME_SOURCE", "gps"),
                   help="clock used for time_utc. PAYLOAD_TIME_SOURCE")
    p.add_argument("--min-free-mb", type=float, default=float(_env("PAYLOAD_MIN_FREE_MB", "500")),
                   help="stop when the card has less free space than this. PAYLOAD_MIN_FREE_MB")
    p.add_argument("--burst-interval", type=float, default=float(_env("PAYLOAD_BURST_INTERVAL_S", "0.5")),
                   help="seconds between photos in a burst asked for with burst_request.json. PAYLOAD_BURST_INTERVAL_S")
    p.add_argument("--max-photos", type=int, default=None, help="stop after this many photos")
    p.add_argument("-v", "--verbose", action="store_true")
    return p


def _pick(cli_value, config_value, name: str, what: str):
    if cli_value is not None:
        return cli_value
    if config_value is not None:
        return config_value
    raise Stop(EXIT_CONFIG, f"{what} is not set. Finish the TODO(learner) for {name} in "
                            f"payload_logger/config.py, or pass it on the command line.")


def _next_run_folder(base: str) -> str:
    os.makedirs(base, exist_ok=True)
    taken = [int(n[4:]) for n in os.listdir(base) if n.startswith("run_") and n[4:].isdigit()]
    return os.path.join(base, f"run_{max(taken, default=0) + 1:03d}")


def build_logger(args) -> PayloadLogger:
    sim = args.source != "mavlink"
    clock = SimClock(wall_s=1804341600.0) if sim else SystemClock()

    distance = args.trigger_distance
    if distance is None:
        try:
            distance = config.trigger_distance_m()
        except NotImplementedError as exc:
            raise Stop(EXIT_CONFIG, f"{exc}. Or pass --trigger-distance.") from exc
    distance = float(distance)

    out_dir = _next_run_folder(args.out) if args.new_run_folder else args.out

    if args.source == "mavlink":
        source = MavlinkSource(args.device, args.baud, clock=clock, position_rate_hz=config.POSITION_RATE_HZ)
        source.connect()  # fail here, before the camera starts, if the autopilot is not there
    elif args.source == "replay":
        if not args.replay_file:
            raise Stop(EXIT_CONFIG, "--source replay needs --replay-file")
        source = ReplaySource(args.replay_file, clock=clock)
    else:
        source = SyntheticSource(clock=clock)

    if args.camera == "fake":
        camera: Camera = FakeCamera(args.exposure_us or 2000, args.gain or 1.0,
                                    0.0 if args.lens_position is None else args.lens_position)
    else:
        exposure = int(_pick(args.exposure_us, config.EXPOSURE_US, "EXPOSURE_US", "exposure time"))
        gain = float(_pick(args.gain, config.ANALOGUE_GAIN, "ANALOGUE_GAIN", "analogue gain"))
        lens = float(_pick(args.lens_position, config.LENS_POSITION, "LENS_POSITION", "lens position"))
        from .camera import PiCamera  # noqa: PLC0415
        try:
            camera = PiCamera(exposure, gain, lens)
        except Exception as exc:
            raise Stop(EXIT_CAMERA, f"cannot start the camera: {exc}. Check the ribbon cable W4 at both "
                                    "ends, then run: rpicam-hello --list-cameras") from exc

    trigger = DistanceTrigger(distance, min_interval_s=args.min_interval,
                              min_height_m=None if args.min_height is None else float(args.min_height))
    log.info("trigger every %.2f m, time from %s, writing to %s", distance, args.time_source, out_dir)
    return PayloadLogger(source, camera, trigger, out_dir, clock=clock, time_source=args.time_source,
                         min_free_mb=args.min_free_mb, max_photos=args.max_photos,
                         burst_interval_s=args.burst_interval)


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    logging.basicConfig(level=logging.DEBUG if args.verbose else logging.INFO,
                        format="%(levelname)s %(name)s: %(message)s", stream=sys.stderr)
    # systemd stops a service with SIGTERM. Treat it like Ctrl-C so the log closes cleanly.
    signal.signal(signal.SIGTERM, lambda *_: (_ for _ in ()).throw(KeyboardInterrupt()))
    try:
        logger = build_logger(args)
    except Stop as stop:
        log.error("cannot start: %s", stop.reason)
        return stop.code
    except SourceError as exc:
        log.error("cannot start: %s", exc)
        return EXIT_SOURCE
    return logger.run()
