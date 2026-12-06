#!/usr/bin/env python3
"""Write a made-up MAVLink position stream as JSON lines, for --source replay.

    python tools/make_recording.py data/walk_100m.jsonl --length 100 --speed 1.4 --height 1.0 --noise 0.3

The file data/walk_100m.jsonl in this repo was made with exactly that command.
It stands in for a walk along a 100 m line until you have a real recording.
"""

from __future__ import annotations

import argparse
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from payload_logger.sources import synthetic_records  # noqa: E402


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("out")
    p.add_argument("--length", type=float, default=200.0, help="meters")
    p.add_argument("--speed", type=float, default=5.0, help="m/s")
    p.add_argument("--height", type=float, default=60.0, help="meters above takeoff")
    p.add_argument("--heading", type=float, default=0.0, help="degrees, 0 is north")
    p.add_argument("--noise", type=float, default=0.0, help="random position error, meters (one standard deviation)")
    p.add_argument("--no-time-for", type=float, default=0.0, help="seconds before SYSTEM_TIME becomes valid")
    p.add_argument("--seed", type=int, default=1)
    args = p.parse_args(argv)
    with open(args.out, "w", encoding="utf-8") as f:
        f.write("# Synthetic stream from tools/make_recording.py. Not a real flight or a real site.\n")
        for rec in synthetic_records(length_m=args.length, speed_m_s=args.speed, height_m=args.height,
                                     heading_deg=args.heading, noise_m=args.noise,
                                     no_time_for_s=args.no_time_for, seed=args.seed):
            f.write(json.dumps(rec, separators=(",", ":")) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
