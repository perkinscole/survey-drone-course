"""Lesson 1: g from a pendulum, with its error budget.

Example:  python3 tools/g_pendulum.py --length 1.000 --swings 20 --time 40.1
"""
import argparse

import _path  # noqa: F401
from orbitlab import kinematics


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--length", type=float, required=True, help="pivot to the middle of the bob, m")
    p.add_argument("--length-error", type=float, default=0.005, help="how wrong the length could be, m")
    p.add_argument("--swings", type=int, required=True, help="full swings timed (there and back is one)")
    p.add_argument("--time", type=float, required=True, help="stopwatch time for all swings, s")
    p.add_argument("--time-error", type=float, default=0.2, help="how wrong the time could be, s")
    p.add_argument("--latitude", type=float, default=42.3, help="your latitude, degrees, for the reference value")
    a = p.parse_args(argv)
    b = kinematics.pendulum_error_budget(a.length, a.length_error, a.time, a.time_error, a.swings)
    ref = kinematics.local_gravity(a.latitude)
    print("period            %.4f s" % b["period_s"])
    print("g measured        %.3f m/s^2" % b["g"])
    print("error budget")
    print("  from length     %.2f %%   (%.4f m in %.3f m)" % (100 * b["from_length"], a.length_error, a.length))
    print("  from time       %.2f %%   (%.2f s in %.1f s, doubled because T is squared)" % (100 * b["from_time"], a.time_error, a.time))
    print("  worst case      %.2f %%   so g lies between %.2f and %.2f" % (100 * b["worst_case"], b["g_low"], b["g_high"]))
    print("  root sum square %.2f %%" % (100 * b["rss"]))
    print("reference         %.3f m/s^2 at latitude %.1f (sea level formula). The round figure is 9.81" % (ref, a.latitude))
    miss = (b["g"] - ref) / ref
    inside = b["g_low"] <= ref <= b["g_high"]
    print("your miss         %+.2f %%   %s your worst-case budget" % (100 * miss, "inside" if inside else "OUTSIDE"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
