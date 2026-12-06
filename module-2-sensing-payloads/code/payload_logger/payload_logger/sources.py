"""Where position messages come from.

Three sources give the same events (see messages.py):

    MavlinkSource    the real autopilot, over the serial wire W3 (or UDP for SITL)
    ReplaySource     a recorded stream in a JSON lines file
    SyntheticSource  a made-up straight survey line, for tests and demos

Only MavlinkSource imports pymavlink.
"""

from __future__ import annotations

import json
import logging
import math
import queue
import random
import threading
from typing import Iterator

from .clock import SimClock, SystemClock
from .geo import offset_latlon
from .messages import Event, GpsStatus, Position, SystemTime

log = logging.getLogger("payload_logger.source")

# MAVLink message numbers (common message set).
MSG_SYSTEM_TIME = 2
MSG_GPS_RAW_INT = 24
MSG_GLOBAL_POSITION_INT = 33
MAV_CMD_SET_MESSAGE_INTERVAL = 511


class SourceError(RuntimeError):
    """The source cannot give positions. The message says what to check."""


# ---------------------------------------------------------------- conversion

def event_from_fields(msg_type: str, f: dict, mono_s: float) -> Event | None:
    """Turn raw MAVLink fields (integers in MAVLink units) into an event."""
    if msg_type == "GLOBAL_POSITION_INT":
        hdg = f.get("hdg", 65535)
        return Position(
            mono_s=mono_s,
            lat=f["lat"] / 1e7,
            lon=f["lon"] / 1e7,
            alt_msl_m=f["alt"] / 1000.0,
            alt_rel_m=f["relative_alt"] / 1000.0,
            vx_m_s=f.get("vx", 0) / 100.0,
            vy_m_s=f.get("vy", 0) / 100.0,
            heading_deg=None if hdg == 65535 else hdg / 100.0,
        )
    if msg_type == "GPS_RAW_INT":
        eph = f.get("eph", 65535)
        return GpsStatus(
            mono_s=mono_s,
            fix_type=int(f["fix_type"]),
            satellites=int(f.get("satellites_visible", 0)),
            hdop=None if eph == 65535 else eph / 100.0,
        )
    if msg_type == "SYSTEM_TIME":
        return SystemTime(mono_s=mono_s, unix_usec=int(f["time_unix_usec"]))
    return None


# -------------------------------------------------------------------- replay

class ReplaySource:
    """Plays a JSON lines recording: {"t": seconds, "type": "...", fields...}.

    Runs as fast as it can. If the clock is a SimClock it is moved to each
    message's time, so the logger sees the same timing as the recording.
    """

    def __init__(self, path: str, clock=None):
        self.path = path
        self.clock = clock

    def events(self) -> Iterator[Event]:
        with open(self.path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                rec = json.loads(line)
                t = float(rec.pop("t"))
                ev = event_from_fields(rec.pop("type"), rec, t)
                if ev is None:
                    continue
                if isinstance(self.clock, SimClock):
                    self.clock.set(t)
                yield ev

    def close(self) -> None:
        pass


# ----------------------------------------------------------------- synthetic

def synthetic_records(
    start_lat: float = 42.2000000,
    start_lon: float = -71.4300000,
    heading_deg: float = 0.0,
    speed_m_s: float = 5.0,
    length_m: float = 200.0,
    height_m: float = 60.0,
    rate_hz: float = 10.0,
    start_unix_s: float = 1804341600.0,
    noise_m: float = 0.0,
    seed: int = 1,
    no_time_for_s: float = 0.0,
) -> Iterator[dict]:
    """Records for one straight line, in the same form ReplaySource reads.

    The start point is a made-up place, not a survey site.
    no_time_for_s: SYSTEM_TIME reports 0 for this long, as it does before the
    GPS has told the autopilot the time.
    """
    rng = random.Random(seed)
    steps = int(length_m / speed_m_s * rate_hz) + 1
    h = math.radians(heading_deg)
    for i in range(steps):
        t = i / rate_hz
        d = speed_m_s * t
        east = d * math.sin(h) + (rng.gauss(0, noise_m) if noise_m else 0.0)
        north = d * math.cos(h) + (rng.gauss(0, noise_m) if noise_m else 0.0)
        lat, lon = offset_latlon(start_lat, start_lon, east, north)
        if i % int(rate_hz) == 0:
            unix_usec = 0 if t < no_time_for_s else int((start_unix_s + t) * 1e6)
            yield {"t": t, "type": "SYSTEM_TIME", "time_unix_usec": unix_usec, "time_boot_ms": int(t * 1000)}
            yield {"t": t, "type": "GPS_RAW_INT", "fix_type": 3, "satellites_visible": 14, "eph": 80}
        yield {
            "t": t,
            "type": "GLOBAL_POSITION_INT",
            "lat": round(lat * 1e7),
            "lon": round(lon * 1e7),
            "alt": round((85.0 + height_m) * 1000),
            "relative_alt": round(height_m * 1000),
            "vx": round(speed_m_s * math.cos(h) * 100),
            "vy": round(speed_m_s * math.sin(h) * 100),
            "hdg": round((heading_deg % 360) * 100),
        }


class SyntheticSource:
    """A straight survey line with no hardware. See synthetic_records()."""

    def __init__(self, clock=None, **kwargs):
        self.clock = clock
        self.kwargs = kwargs

    def events(self) -> Iterator[Event]:
        for rec in synthetic_records(**self.kwargs):
            rec = dict(rec)
            t = rec.pop("t")
            ev = event_from_fields(rec.pop("type"), rec, t)
            if isinstance(self.clock, SimClock):
                self.clock.set(t)
            if ev is not None:
                yield ev

    def close(self) -> None:
        pass


# ------------------------------------------------------------------- MAVLink

class MavlinkSource:
    """Positions from the autopilot with pymavlink.

    device: "/dev/serial0" on the aircraft (wire W3 to TELEM2), or a pymavlink
    address such as "udpin:127.0.0.1:14550" for SITL in Module 4.

    A background thread reads the link and stamps each message with the time
    it arrived. The logger's main loop can then spend half a second saving a
    photo without the stamps on waiting messages going wrong.
    """

    WANTED = ["GLOBAL_POSITION_INT", "GPS_RAW_INT", "SYSTEM_TIME"]  # pymavlink wants a list here

    def __init__(self, device: str, baud: int = 921600, clock=None,
                 heartbeat_timeout_s: float = 10.0, silence_timeout_s: float = 5.0,
                 position_rate_hz: float = 10.0):
        self.device = device
        self.baud = baud
        self.clock = clock or SystemClock()
        self.heartbeat_timeout_s = heartbeat_timeout_s
        self.silence_timeout_s = silence_timeout_s
        self.position_rate_hz = position_rate_hz
        self._queue: queue.Queue = queue.Queue()
        self._stop = threading.Event()
        self._conn = None
        self._thread: threading.Thread | None = None

    def _where(self) -> str:
        return f"{self.device} at {self.baud} baud"

    def connect(self) -> None:
        try:
            from pymavlink import mavutil  # noqa: PLC0415
        except ImportError as exc:
            raise SourceError("pymavlink is not installed. Run: pip install pymavlink") from exc
        self._mavutil = mavutil
        try:
            self._conn = mavutil.mavlink_connection(
                self.device,
                baud=self.baud,
                source_system=1,
                source_component=mavutil.mavlink.MAV_COMP_ID_ONBOARD_COMPUTER,
            )
        except Exception as exc:  # serial.SerialException, OSError, ...
            raise SourceError(
                f"cannot open {self.device}: {exc}. Check the device name, that the serial "
                "port is enabled in raspi-config, and that this user is in the dialout group."
            ) from exc
        log.info("waiting for autopilot heartbeat on %s", self._where())
        hb = self._conn.wait_heartbeat(timeout=self.heartbeat_timeout_s)
        if hb is None:
            raise SourceError(
                f"no heartbeat on {self._where()} after {self.heartbeat_timeout_s:.0f} s. "
                "Check in this order: autopilot powered, W3 continuity and TX to RX crossing, "
                "SERIAL2_PROTOCOL = 2, SERIAL2_BAUD matches, serial console disabled on the Pi."
            )
        log.info("heartbeat from system %d component %d", self._conn.target_system, self._conn.target_component)
        self._request_rates()
        self._thread = threading.Thread(target=self._reader, name="mavlink-reader", daemon=True)
        self._thread.start()

    def _set_interval(self, msg_id: int, hz: float) -> None:
        self._conn.mav.command_long_send(
            self._conn.target_system,
            self._conn.target_component,
            MAV_CMD_SET_MESSAGE_INTERVAL,
            0,
            msg_id,
            int(1e6 / hz),  # interval in microseconds
            0, 0, 0, 0, 0,
        )

    def _request_rates(self) -> None:
        self._set_interval(MSG_GLOBAL_POSITION_INT, self.position_rate_hz)
        self._set_interval(MSG_GPS_RAW_INT, 2.0)
        self._set_interval(MSG_SYSTEM_TIME, 1.0)

    def _heartbeat(self) -> None:
        m = self._mavutil.mavlink
        self._conn.mav.heartbeat_send(m.MAV_TYPE_ONBOARD_CONTROLLER, m.MAV_AUTOPILOT_INVALID, 0, 0, 0)

    def _reader(self) -> None:
        last_hb = self.clock.monotonic()
        while not self._stop.is_set():
            try:
                msg = self._conn.recv_match(type=self.WANTED, blocking=True, timeout=0.5)
            except Exception as exc:  # link dropped
                self._queue.put(SourceError(f"read failed on {self._where()}: {exc}"))
                return
            now = self.clock.monotonic()
            if now - last_hb >= 1.0:
                last_hb = now
                try:
                    self._heartbeat()
                except Exception:  # sending is best effort
                    log.debug("heartbeat send failed", exc_info=True)
            if msg is None:
                continue
            ev = event_from_fields(msg.get_type(), msg.to_dict(), now)
            if ev is not None:
                self._queue.put(ev)

    def events(self) -> Iterator[Event]:
        if self._conn is None:
            self.connect()
        asked_again = False
        while not self._stop.is_set():
            try:
                item = self._queue.get(timeout=self.silence_timeout_s)
            except queue.Empty:
                if not asked_again:
                    # The autopilot may have rebooted and forgotten the rates.
                    log.warning("no position messages for %.1f s, asking for them again", self.silence_timeout_s)
                    self._request_rates()
                    asked_again = True
                    continue
                raise SourceError(
                    f"heartbeat seen but no position messages on {self._where()} for "
                    f"{2 * self.silence_timeout_s:.0f} s. The Pi hears the autopilot but the autopilot "
                    "may not hear the Pi: check the Pi TX to TELEM2 RX wire of W3."
                ) from None
            if isinstance(item, Exception):
                raise item
            asked_again = False
            yield item

    def close(self) -> None:
        self._stop.set()
        if self._thread is not None:
            self._thread.join(timeout=2.0)
        if self._conn is not None:
            self._conn.close()
