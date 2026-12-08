"""Lesson 3: circular orbit speed and period from altitude.

Examples:
  python3 tools/periods.py 400 20200 35786
  python3 tools/periods.py --moon
  python3 tools/periods.py --period-hours 23.9345    (what altitude has this period?)
"""
import argparse

import _path  # noqa: F401
from orbitlab import gravity, orbits
from orbitlab.constants import MOON_DISTANCE, MOON_MASS_RATIO, MU_EARTH, R_EARTH


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("altitudes", nargs="*", type=float, help="altitudes above the Earth's surface, km")
    p.add_argument("--moon", action="store_true", help="the Moon's period from its distance")
    p.add_argument("--period-hours", type=float, help="find the altitude of a circular orbit with this period")
    a = p.parse_args(argv)
    if a.altitudes:
        print("%10s %10s %9s %11s %9s %9s" % ("alt km", "radius km", "v km/s", "period min", "hours", "g m/s^2"))
    for alt in a.altitudes:
        r = R_EARTH + alt * 1000.0
        T = orbits.period(MU_EARTH, r)
        print("%10.0f %10.0f %9.3f %11.2f %9.3f %9.3f" % (
            alt, r / 1000, orbits.circular_speed(MU_EARTH, r) / 1000, T / 60, T / 3600, gravity.acceleration(MU_EARTH, r)))
    if a.period_hours:
        r = orbits.semi_major_axis_from_period(MU_EARTH, a.period_hours * 3600.0)
        print("period %.4f h: radius %.0f km, altitude %.0f km, speed %.3f km/s" % (
            a.period_hours, r / 1000, (r - R_EARTH) / 1000, orbits.circular_speed(MU_EARTH, r) / 1000))
    if a.moon:
        t1 = orbits.period(MU_EARTH, MOON_DISTANCE) / 86400
        t2 = orbits.period(MU_EARTH * (1 + MOON_MASS_RATIO), MOON_DISTANCE) / 86400
        print("Moon at %.0f km from the Earth's center" % (MOON_DISTANCE / 1000))
        print("  period with the Earth's mu alone        %.2f days" % t1)
        print("  period with the Moon's mass added to mu %.2f days" % t2)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
