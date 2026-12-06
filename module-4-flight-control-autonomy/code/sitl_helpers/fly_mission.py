#!/usr/bin/env python3
"""Upload a QGC WPL 110 mission to SITL, arm, start it and watch it to the end.

    python3 -m sitl_helpers.fly_mission --connect tcp:127.0.0.1:5762 missions/survey.waypoints

Sequence used: GUIDED mode, arm, AUTO mode, MAV_CMD_MISSION_START. Arming in
GUIDED avoids needing a throttle stick. For SITL only. On the real aircraft you
arm with the transmitter in your hands.
"""
from __future__ import annotations

import argparse
import csv
import sys
import time

from .link import Link
from .mission_file import read_wpl


def upload_and_start(link: Link, rows, arm_timeout: float = 60.0) -> None:
    if not link.wait_heartbeat(30):
        raise RuntimeError("no heartbeat from the autopilot")
    if not link.upload_mission(rows):
        raise RuntimeError("mission upload was not accepted")
    if not (link.set_mode("GUIDED") and link.wait_mode("GUIDED", 5)):
        raise RuntimeError("could not enter GUIDED")
    # SITL needs time for its position estimate before it will arm. Keep trying
    # and print the pre-arm messages so you can read why.
    end = time.monotonic() + arm_timeout
    while not link.state.armed:
        link.arm()
        link.wait(lambda s: s.armed, 2)
        if time.monotonic() > end:
            texts = [t for _, _, t in link.state.statustexts[-5:]]
            raise RuntimeError(f"would not arm. Last messages: {texts}")
    if not (link.set_mode("AUTO") and link.wait_mode("AUTO", 5)):
        raise RuntimeError("could not enter AUTO")
    if not link.start_mission():
        raise RuntimeError("MAV_CMD_MISSION_START was refused")


def watch(link: Link, timeout_s: float, log_path: str | None = None, quiet: bool = False) -> dict:
    """Watch until the vehicle disarms. Returns a summary and optionally writes
    a CSV of mode changes and status texts for the test card."""
    start = time.monotonic()
    events = []
    last_mode, last_seq, n_text = None, None, 0
    max_alt = 0.0
    while time.monotonic() - start < timeout_s:
        link.pump(0.1)
        s = link.state
        t = time.monotonic() - start
        max_alt = max(max_alt, s.rel_alt_m)
        if s.mode != last_mode:
            events.append((t, "mode", s.mode))
            last_mode = s.mode
        if s.mission_seq != last_seq:
            events.append((t, "mission_item", s.mission_seq))
            last_seq = s.mission_seq
        for _, sev, text in s.statustexts[n_text:]:
            events.append((t, "statustext", text))
        n_text = len(s.statustexts)
        if not quiet:
            while events and len(events) > getattr(watch, "_printed", 0):
                e = events[getattr(watch, "_printed", 0)]
                print(f"{e[0]:7.1f} s  {e[1]:12s} {e[2]}")
                watch._printed = getattr(watch, "_printed", 0) + 1
        if not s.armed and t > 1.0:
            break
    watch._printed = 0
    if log_path:
        with open(log_path, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["seconds", "event", "value"])
            w.writerows((f"{t:.1f}", k, v) for t, k, v in events)
    return {"seconds": time.monotonic() - start, "max_alt_m": max_alt, "events": events,
            "landed": not link.state.armed}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("mission")
    ap.add_argument("--connect", default="tcp:127.0.0.1:5762")
    ap.add_argument("--timeout", type=float, default=1500)
    ap.add_argument("--log", help="CSV file for mode changes and messages")
    a = ap.parse_args(argv)
    link = Link(a.connect)
    upload_and_start(link, read_wpl(a.mission))
    result = watch(link, a.timeout, a.log)
    print(f"flight time {result['seconds'] / 60:.1f} min, highest {result['max_alt_m']:.0f} m, "
          f"landed: {result['landed']}")
    return 0 if result["landed"] else 1


if __name__ == "__main__":
    sys.exit(main())
