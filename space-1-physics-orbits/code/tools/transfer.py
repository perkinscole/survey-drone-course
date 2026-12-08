"""Lesson 4: Hohmann transfers.

Examples:
  python3 tools/transfer.py --from-alt 400 --to-alt 35786
  python3 tools/transfer.py --mars
"""
import argparse

import _path  # noqa: F401
from orbitlab import orbits, transfers
from orbitlab.constants import AU, EARTH_YEAR_DAYS, MARS_ORBIT_AU, MARS_YEAR_DAYS, MU_EARTH, MU_SUN, R_EARTH


def show(h):
    print("  transfer semi-major axis %.0f km" % (h["a_transfer"] / 1000))
    print("  first burn   %+.3f km/s" % (h["dv1"] / 1000))
    print("  second burn  %+.3f km/s" % (h["dv2"] / 1000))
    print("  total        %.3f km/s" % (h["dv_total"] / 1000))


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--from-alt", type=float, help="starting circular altitude above the Earth, km")
    p.add_argument("--to-alt", type=float, help="final circular altitude above the Earth, km")
    p.add_argument("--mars", action="store_true", help="Earth's orbit to Mars's orbit around the Sun")
    a = p.parse_args(argv)
    if a.from_alt is not None and a.to_alt is not None:
        r1, r2 = R_EARTH + a.from_alt * 1000, R_EARTH + a.to_alt * 1000
        h = transfers.hohmann(MU_EARTH, r1, r2)
        print("Earth orbit, %.0f km to %.0f km, same plane" % (a.from_alt, a.to_alt))
        print("  speeds: %.3f km/s before, %.3f km/s after" % (
            orbits.circular_speed(MU_EARTH, r1) / 1000, orbits.circular_speed(MU_EARTH, r2) / 1000))
        show(h)
        print("  coast time   %.2f hours" % (h["time"] / 3600))
    if a.mars:
        r1, r2 = AU, MARS_ORBIT_AU * AU
        h = transfers.hohmann(MU_SUN, r1, r2)
        syn = transfers.synodic_period(EARTH_YEAR_DAYS, MARS_YEAR_DAYS)
        print("Around the Sun, Earth's orbit to Mars's orbit, both taken as circles in one plane")
        print("  speeds around the Sun: Earth %.2f km/s, Mars %.2f km/s" % (
            orbits.circular_speed(MU_SUN, r1) / 1000, orbits.circular_speed(MU_SUN, r2) / 1000))
        show(h)
        print("  coast time   %.0f days (%.1f months)" % (h["time"] / 86400, h["time"] / 86400 / 30.44))
        print("  Mars must be %.0f degrees ahead of the Earth at departure" % transfers.phase_angle_at_departure(h["time"] / 86400, MARS_YEAR_DAYS))
        print("  that line-up repeats every %.0f days (%.1f months)" % (syn, syn / 30.44))
        burn = transfers.burn_from_parking_orbit(MU_EARTH, R_EARTH + 400e3, h["dv1"])
        print("  the first burn, if made from a 400 km Earth orbit: %.2f km/s" % (burn / 1000))
    if not a.mars and a.from_alt is None:
        p.error("give --from-alt and --to-alt, or --mars")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
