#!/usr/bin/env python3
"""Log simulated photo positions from SITL, in the payload logger's CSV layout.

The real tool for this job is your Module 2 payload logger, pointed at SITL:

    cd ../../module-2-sensing-payloads/code/payload_logger
    python3 -m payload_logger --source mavlink --device tcp:127.0.0.1:5763 \
        --camera fake --min-height 50 --out ./sitl-survey

This script is the fallback and the cross-check. It writes only the five
columns Module 2 marks as required: time_utc, lat, lon, alt_m, filename.

    python3 -m sitl_helpers.position_logger --connect tcp:127.0.0.1:5763 --out sim_photos.csv

A row is written each time the aircraft has moved `--interval` meters while in
AUTO mode above `--min-height`, which is how the real logger should trigger to
get the MR-5 forward overlap (46 m x (1 - 0.75) = 11.5 m).
"""
from __future__ import annotations

import argparse
import csv
import math
import sys
import time
from datetime import datetime, timezone

from .link import Link

# The five columns Module 2 marks as required (csvlog.REQUIRED_COLUMNS).
HEADER = ["time_utc", "lat", "lon", "alt_m", "filename"]
R = 6378137.0


def moved_m(a, b) -> float:
    n = math.radians(b[0] - a[0]) * R
    e = math.radians(b[1] - a[1]) * R * math.cos(math.radians(a[0]))
    return math.hypot(n, e)


class DistanceTrigger:
    """Fires once every interval_m of ground distance."""

    def __init__(self, interval_m: float):
        self.interval_m = interval_m
        self.last = None

    def update(self, lat: float, lon: float) -> bool:
        if self.last is None or moved_m(self.last, (lat, lon)) >= self.interval_m:
            self.last = (lat, lon)
            return True
        return False


def run(link: Link, out_path: str, interval_m: float, min_height_m: float,
        timeout_s: float, stop_when_disarmed: bool = True) -> int:
    trigger = DistanceTrigger(interval_m)
    n = 0
    was_armed = False
    start = time.monotonic()
    with open(out_path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(HEADER)
        while time.monotonic() - start < timeout_s:
            link.pump(0.05)
            s = link.state
            was_armed = was_armed or s.armed
            if stop_when_disarmed and was_armed and not s.armed:
                break
            if s.mode == "AUTO" and s.rel_alt_m >= min_height_m and trigger.update(s.lat, s.lon):
                n += 1
                w.writerow([datetime.now(timezone.utc).isoformat(timespec="milliseconds"),
                            f"{s.lat:.7f}", f"{s.lon:.7f}", f"{s.rel_alt_m:.1f}",
                            f"sim_{n:05d}.jpg"])
                f.flush()
    return n


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--connect", default="tcp:127.0.0.1:5763")
    ap.add_argument("--out", default="sim_photos.csv")
    ap.add_argument("--interval", type=float, default=11.5)
    ap.add_argument("--min-height", type=float, default=50.0)
    ap.add_argument("--timeout", type=float, default=1800)
    a = ap.parse_args(argv)
    link = Link(a.connect, source_system=254, send_heartbeat=False)
    if not link.wait_heartbeat(30):
        print("no heartbeat", file=sys.stderr)
        return 2
    # Copter sends no position on this port until it is asked (see Link.request_streams).
    link.request_streams(10.0, names=("GLOBAL_POSITION_INT",))
    n = run(link, a.out, a.interval, a.min_height, a.timeout)
    print(f"wrote {n} rows to {a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
