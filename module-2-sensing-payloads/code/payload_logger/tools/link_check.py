#!/usr/bin/env python3
"""Bench check of wire W3: does the Pi hear the autopilot, and does the autopilot hear the Pi?

    python tools/link_check.py                       # /dev/serial0 at 921600
    python tools/link_check.py --baud 115200
    python tools/link_check.py --record bench.jsonl  # also save 30 s of messages for --source replay

Prints one line per second: fix type, satellites, HDOP, position, height,
and the difference between GPS time and the Pi clock.
"""

from __future__ import annotations

import argparse
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from payload_logger.clock import SystemClock  # noqa: E402
from payload_logger.messages import GpsStatus, Position, SystemTime  # noqa: E402
from payload_logger.sources import MavlinkSource, SourceError  # noqa: E402
from payload_logger.timesync import TimeSync  # noqa: E402


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--device", default=os.environ.get("PAYLOAD_DEVICE", "/dev/serial0"))
    p.add_argument("--baud", type=int, default=int(os.environ.get("PAYLOAD_BAUD", "921600")))
    p.add_argument("--seconds", type=float, default=30.0)
    p.add_argument("--record", help="write the messages to this JSON lines file")
    args = p.parse_args(argv)

    clock = SystemClock()
    src = MavlinkSource(args.device, args.baud, clock=clock)
    sync = TimeSync()
    gps = None
    rec = open(args.record, "w", encoding="utf-8") if args.record else None
    try:
        src.connect()
        print("PASS  Pi hears the autopilot (heartbeat received)")
        start = clock.monotonic()
        last_print = start
        got_position = False
        for ev in src.events():
            now = clock.monotonic()
            if isinstance(ev, SystemTime):
                sync.update(ev)
                if rec:
                    rec.write(json.dumps({"t": round(ev.mono_s - start, 3), "type": "SYSTEM_TIME",
                                          "time_unix_usec": ev.unix_usec}) + "\n")
            elif isinstance(ev, GpsStatus):
                gps = ev
                if rec:
                    rec.write(json.dumps({"t": round(ev.mono_s - start, 3), "type": "GPS_RAW_INT",
                                          "fix_type": ev.fix_type, "satellites_visible": ev.satellites,
                                          "eph": 65535 if ev.hdop is None else round(ev.hdop * 100)}) + "\n")
            elif isinstance(ev, Position):
                if not got_position:
                    got_position = True
                    print("PASS  autopilot hears the Pi (it started sending the position messages we asked for)")
                if rec:
                    rec.write(json.dumps({"t": round(ev.mono_s - start, 3), "type": "GLOBAL_POSITION_INT",
                                          "lat": round(ev.lat * 1e7), "lon": round(ev.lon * 1e7),
                                          "alt": round(ev.alt_msl_m * 1000), "relative_alt": round(ev.alt_rel_m * 1000),
                                          "vx": round(ev.vx_m_s * 100), "vy": round(ev.vy_m_s * 100),
                                          "hdg": 65535 if ev.heading_deg is None else round(ev.heading_deg * 100)}) + "\n")
                if now - last_print >= 1.0:
                    last_print = now
                    off = sync.offset_s(now, clock.time())
                    print(f"fix {gps.fix_type if gps else '?'}  sats {gps.satellites if gps else '?'}  "
                          f"hdop {gps.hdop if gps and gps.hdop is not None else '?'}  "
                          f"lat {ev.lat:.7f}  lon {ev.lon:.7f}  height {ev.alt_rel_m:6.2f} m  "
                          f"GPS time minus Pi clock {'no GPS time yet' if off is None else f'{off:+.3f} s'}")
            if now - start >= args.seconds:
                break
    except SourceError as exc:
        print(f"FAIL  {exc}")
        return 1
    finally:
        src.close()
        if rec:
            rec.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
