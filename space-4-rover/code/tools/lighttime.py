"""Lesson 3: light time for a distance, and what a cycle costs.

    python3 tools/lighttime.py
    python3 tools/lighttime.py --uplink 60 --downlink 200 --bps 100 --delay 240 --execute 90
"""

import argparse

import _path  # noqa: F401
from roverlab import budget as b


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--uplink", type=int, help="uplink bytes")
    ap.add_argument("--downlink", type=int, default=200)
    ap.add_argument("--bps", type=float, default=100)
    ap.add_argument("--delay", type=float, default=240, help="one-way delay in seconds")
    ap.add_argument("--execute", type=float, default=60, help="seconds the rover spends running the plan")
    a = ap.parse_args(argv)
    if a.uplink is None:
        print("One-way light time = distance / speed of light (299,792 km/s)")
        for label, miles in (("Earth to Moon, average", 0.2389), ("Mars at its closest, per NASA", 35.0),
                             ("Mars at its farthest, per NASA", 250.0)):
            km = miles * 1e6 * b.KM_PER_MILE
            s = b.light_time_s(km)
            print(f"  {label:<32} {km / 1e6:7.1f} million km  {s:7.1f} s  = {s / 60:5.1f} min")
        return 0
    up, down = b.link_seconds(a.uplink, a.bps), b.link_seconds(a.downlink, a.bps)
    total = b.cycle_seconds(a.uplink, a.downlink, a.bps, a.delay, a.execute)
    print(f"uplink   {a.uplink} bytes at {a.bps:g} bit/s: {up:.1f} s on the link, then {a.delay:g} s in flight")
    print(f"execute  {a.execute:g} s")
    print(f"downlink {a.downlink} bytes at {a.bps:g} bit/s: {down:.1f} s on the link, then {a.delay:g} s in flight")
    print(f"total    {total:.0f} s = {total / 60:.1f} min before you know what happened")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
