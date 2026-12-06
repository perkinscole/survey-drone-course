#!/usr/bin/env python3
"""The onboard program: watch photos, and on a tarp candidate pause, take a
burst at the same height, log it, and resume.

This file is the glue. The decisions are in state_machine.py and the image
work is in tarp_detector.py. Run it from the code/ folder.

In SITL, with sample images injected near a pretend tarp position:

    python3 -m detector.companion --connect tcp:127.0.0.1:5763 \
        --sim-tarp 42.2015 -71.3995 --events events.csv

On the Pi, reading the photos your Module 2 logger writes:

    python3 -m detector.companion --connect /dev/serial0 --photo-dir ~/survey-data \
        --events ~/survey-data/events.csv

The pilot's controls, in order of strength:
  1. Any change of the flight mode switch. The program sees a mode it did not
     ask for and stands down for the rest of the flight.
  2. The enable switch on RC channel 8 (--enable-channel). Below 1800
     microseconds the program stands down. No RC data counts as off.
  3. Not starting this program at all. The survey flies the same without it.
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import sys
import time
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from detector import tarp_detector as td  # noqa: E402
from detector.state_machine import (Config, Log, PauseBurstResume, SafetyMonitor,  # noqa: E402
                                    SetMode, Snapshot, StartBurst)
from sitl_helpers.link import Link  # noqa: E402
from sitl_helpers.position_logger import DistanceTrigger, moved_m  # noqa: E402

SAMPLES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples")
MSG_SYS_STATUS, MSG_GLOBAL_POSITION_INT, MSG_RC_CHANNELS = 1, 33, 65


# ---- where photos come from -------------------------------------------------

class SimFrames:
    """For SITL. Every interval_m of flight it "takes a photo": a sample image
    with the tarp if the aircraft is within radius_m of the pretend tarp,
    otherwise a sample image of empty ground."""

    def __init__(self, tarp_latlon, interval_m: float = 11.5, radius_m: float = 20.0,
                 positive: str = "pos_grass.jpg", negative: str = "neg_grass.jpg"):
        self.tarp = tarp_latlon
        self.radius_m = radius_m
        self.trigger = DistanceTrigger(interval_m)
        self.pos = td.load(os.path.join(SAMPLES, positive))
        self.neg = td.load(os.path.join(SAMPLES, negative))
        self.sample_height_m = 60.0     # the height the sample images were drawn for

    def poll(self, state):
        if state.mode != "AUTO" or not self.trigger.update(state.lat, state.lon):
            return []
        near = moved_m((state.lat, state.lon), self.tarp) <= self.radius_m
        rgb, shrink = self.pos if near else self.neg
        # The samples are drawn at 60 m scale, so tell the detector 60 m. On
        # the aircraft the height always comes from the log row.
        return [(rgb, shrink, self.sample_height_m, "sim_tarp" if near else "sim_ground")]

    def start_burst(self, count, event_id, state):
        self._burst_left = count

    def burst_done(self) -> bool:
        self._burst_left = max(0, getattr(self, "_burst_left", 0) - 1)   # one "photo" per tick
        return self._burst_left == 0


class LoggerFrames:
    """For the aircraft. Reads new rows of the Module 2 logger's photos.csv
    (columns time_utc, lat, lon, alt_m, filename are the contract) and loads
    each new photo.

    The Module 2 logger owns the camera, and it only takes a photo when the
    aircraft has moved. So a burst is a request to the logger: this class
    writes burst_request.json into the photo folder and waits for the extra
    rows to appear in photos.csv.

    TODO(learner): teach your Module 2 logger to honor the request. In its
    main loop, when burst_request.json exists, take `count` photos at the
    current position with at least 0.5 s between them, then delete the file.
    Done looks like: with the aircraft still on the bench (props off) and the
    logger running, you create burst_request.json by hand containing
    {"count": 5, "event_id": 0}, and 5 new rows appear in photos.csv within
    15 seconds, all with the same position to within 2 m, and the request
    file is gone.
    """

    def __init__(self, photo_dir: str):
        self.dir = photo_dir
        self.csv_path = os.path.join(photo_dir, "photos.csv")
        self.request_path = os.path.join(photo_dir, "burst_request.json")
        self.rows_seen = self._count_rows()      # ignore photos from before we started
        self._burst_target = None

    def _rows(self):
        if not os.path.exists(self.csv_path):
            return []
        with open(self.csv_path, newline="") as f:
            return list(csv.DictReader(f))

    def _count_rows(self) -> int:
        return len(self._rows())

    def poll(self, state):
        rows = self._rows()
        new, self.rows_seen = rows[self.rows_seen:], max(self.rows_seen, len(rows))
        frames = []
        for r in new:
            try:
                rgb, shrink = td.load(os.path.join(self.dir, r["filename"]))
                frames.append((rgb, shrink, float(r["alt_m"]), r["filename"]))
            except (OSError, ValueError, KeyError) as exc:
                print(f"skipping photo row: {exc}", file=sys.stderr)
        return frames

    def start_burst(self, count, event_id, state):
        self._burst_target = self._count_rows() + count
        tmp = self.request_path + ".tmp"
        with open(tmp, "w") as f:
            json.dump({"count": count, "event_id": event_id}, f)
        os.replace(tmp, self.request_path)

    def burst_done(self) -> bool:
        return self._burst_target is not None and self._count_rows() >= self._burst_target


# ---- the loop ---------------------------------------------------------------

class EventLog:
    HEADER = ["time_utc", "event", "lat", "lon", "alt_m", "mode", "state", "text"]

    def __init__(self, path: str | None):
        self.file = open(path, "a", newline="") if path else None
        self.writer = csv.writer(self.file) if self.file else None
        if self.file and self.file.tell() == 0:
            self.writer.writerow(self.HEADER)

    def write(self, event: str, s, sm_state: str, text: str = "") -> None:
        row = [datetime.now(timezone.utc).isoformat(timespec="milliseconds"), event,
               f"{s.lat:.7f}", f"{s.lon:.7f}", f"{s.rel_alt_m:.1f}", s.mode, sm_state, text]
        print(" | ".join(row[1:]))
        if self.writer:
            self.writer.writerow(row)
            self.file.flush()
            os.fsync(self.file.fileno())


def snapshot(link: Link, enable_channel: int) -> Snapshot:
    s = link.state
    pwm = s.rc.get(enable_channel, 0)
    return Snapshot(mode=s.mode, armed=s.armed, rel_alt_m=s.rel_alt_m,
                    groundspeed_ms=s.groundspeed_ms, enabled=pwm >= 1800,
                    heartbeat_age_s=time.monotonic() - s.last_heartbeat if s.last_heartbeat else 99.0,
                    voltage_v=s.voltage_v)


def run(link: Link, frames, config: Config, events: EventLog, enable_channel: int = 8,
        stop=lambda: False, thresholds: td.Thresholds = td.Thresholds()) -> PauseBurstResume:
    sm = PauseBurstResume(config)
    monitor = SafetyMonitor(hold_mode=config.hold_mode, min_height_m=config.min_height_m)
    for msg_id in (MSG_SYS_STATUS, MSG_GLOBAL_POSITION_INT, MSG_RC_CHANNELS):
        link.request_message(msg_id, 5)
    last_state = sm.state
    bursting = False
    while not stop():
        link.pump(0.1)
        snap = snapshot(link, enable_channel)
        candidate = False
        for rgb, shrink, height_m, name in frames.poll(link.state):
            found = td.detect(rgb, height_m, shrink, thresholds)
            if found:
                candidate = True
                c = found[0]
                events.write("candidate", link.state, sm.state.value,
                             f"{name}: {c.area_m2:.1f} m2 at pixel ({c.x_px:.0f}, {c.y_px:.0f})")
        done = bursting and frames.burst_done()
        actions = monitor.filter(sm.tick(time.monotonic(), snap, candidate, done), snap)
        if done:
            bursting = False
        for a in actions:
            if isinstance(a, SetMode):
                link.send_set_mode(a.name)
                events.write("command", link.state, sm.state.value, f"set mode {a.name}")
            elif isinstance(a, StartBurst):
                frames.start_burst(a.count, a.event_id, link.state)
                bursting = True
                events.write("burst", link.state, sm.state.value, f"{a.count} photos, event {a.event_id}")
            elif isinstance(a, Log):
                events.write("log", link.state, sm.state.value, a.text)
        if sm.state != last_state:
            events.write("state", link.state, sm.state.value, f"{last_state.value} to {sm.state.value}")
            last_state = sm.state
    return sm


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--connect", default="tcp:127.0.0.1:5763")
    ap.add_argument("--baud", type=int, default=921600)
    ap.add_argument("--sim-tarp", nargs=2, type=float, metavar=("LAT", "LON"))
    ap.add_argument("--photo-dir", help="folder holding the Module 2 logger's photos.csv")
    ap.add_argument("--events", help="CSV file for the event log")
    ap.add_argument("--min-height", type=float, default=50.0,
                    help="no pause below this height. Lower only at the tarp test field")
    ap.add_argument("--hold-mode", default="BRAKE")
    ap.add_argument("--burst", type=int, default=5)
    ap.add_argument("--enable-channel", type=int, default=8)
    a = ap.parse_args(argv)
    if bool(a.sim_tarp) == bool(a.photo_dir):
        ap.error("give exactly one of --sim-tarp or --photo-dir")
    frames = SimFrames(tuple(a.sim_tarp)) if a.sim_tarp else LoggerFrames(a.photo_dir)
    # source_system 2: a different MAVLink system ID from the ground station.
    link = Link(a.connect, source_system=2, baud=a.baud, send_heartbeat=False)
    if not link.wait_heartbeat(60):
        print("no heartbeat from the autopilot", file=sys.stderr)
        return 2
    cfg = Config(hold_mode=a.hold_mode, min_height_m=a.min_height, burst_count=a.burst)
    try:
        run(link, frames, cfg, EventLog(a.events), a.enable_channel)
    except KeyboardInterrupt:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
