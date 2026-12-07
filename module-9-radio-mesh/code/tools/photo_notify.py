#!/usr/bin/env python3
"""Send a short notice over the mesh for photos the payload logger has taken (Lesson 4).

Runs on the Raspberry Pi next to the Module 2 payload logger. It only reads
the logger's photos.csv. It never writes to it and never talks to the autopilot.

Examples:
  python3 tools/photo_notify.py ~/survey-data/run_012/photos.csv --dry-run
  python3 tools/photo_notify.py ~/survey-data/run_012/photos.csv --port /dev/ttyACM0
"""
import argparse
import sys
import time

import _path  # noqa: F401
from meshlab import my_site
from meshlab.notify import Throttle, encode_photo, follow_csv

FLOOR_INTERVAL_S = 10.0  # course rule: never faster than this, whatever my_site says


def notices(rows, throttle: Throttle, clock=time.time):
    """Yield the notice text for each row the throttle lets through."""
    for row in rows:
        try:
            text = encode_photo(int(row["seq"]), float(row["lat"]), float(row["lon"]), float(row["alt_m"]))
        except (KeyError, ValueError):
            continue  # a row without a position is not worth airtime
        if throttle.ready(clock()):
            yield text


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("photos_csv", help="the payload logger's photos.csv for the current run")
    ap.add_argument("--port", help="serial port of the mesh node on the Pi")
    ap.add_argument("--interval", type=float, default=None, help="seconds between notices. Default: NOTIFY_MIN_INTERVAL_S in my_site.py")
    ap.add_argument("--idle-stop", type=float, default=None, help="stop after this many seconds with no new photo")
    ap.add_argument("--hop-limit", type=int, default=None, choices=range(0, 8), metavar="0..7",
                    help="hop limit for the notices. Default: the node's own setting. 0 means never repeated")
    ap.add_argument("--dry-run", action="store_true", help="print the notices, send nothing")
    args = ap.parse_args(argv)

    interval = args.interval if args.interval is not None else my_site.NOTIFY_MIN_INTERVAL_S
    if interval is None:
        print("Set NOTIFY_MIN_INTERVAL_S in meshlab/my_site.py first (Lesson 4), or pass --interval.", file=sys.stderr)
        return 2
    if interval < FLOOR_INTERVAL_S:
        print(f"Interval {interval} s is under the {FLOOR_INTERVAL_S:.0f} s floor. Using {FLOOR_INTERVAL_S:.0f} s.", file=sys.stderr)
        interval = FLOOR_INTERVAL_S
    throttle = Throttle(interval)

    interface = None
    if not args.dry_run:
        try:
            import meshtastic.serial_interface
        except ImportError:
            print('The meshtastic library is not installed. Run: pip install "meshtastic[cli]"', file=sys.stderr)
            return 2
        interface = meshtastic.serial_interface.SerialInterface(devPath=args.port)
    sent = 0
    try:
        for text in notices(follow_csv(args.photos_csv, stop_after_idle_s=args.idle_stop), throttle):
            print(text)
            if interface is not None:
                interface.sendText(text, hopLimit=args.hop_limit)
            sent += 1
    except KeyboardInterrupt:
        pass
    finally:
        if interface is not None:
            interface.close()
    print(f"{sent} notices sent, {throttle.skipped} photos passed over by the throttle", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
