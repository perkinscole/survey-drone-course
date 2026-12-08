"""Lesson 4: the rocket equation.

Examples:
  python3 tools/rocket_eq.py --dv 3854 --ve 3000
  python3 tools/rocket_eq.py --dv 3854 --isp 300 --empty-mass 1500
  python3 tools/rocket_eq.py --table
"""
import argparse

import _path  # noqa: F401
from orbitlab import rocket


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--dv", type=float, help="speed change wanted, m/s")
    p.add_argument("--ve", type=float, help="exhaust velocity, m/s")
    p.add_argument("--isp", type=float, help="specific impulse, s (used if --ve is not given)")
    p.add_argument("--empty-mass", type=float, help="mass at the end of the burn, kg")
    p.add_argument("--table", action="store_true", help="propellant fraction for a range of dv / ve")
    a = p.parse_args(argv)
    if a.table:
        print("%8s %12s %20s" % ("dv / ve", "mass ratio", "propellant fraction"))
        for x in (0.25, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 4.0):
            print("%8.2f %12.2f %19.1f %%" % (x, rocket.mass_ratio(x, 1.0), 100 * rocket.propellant_fraction(x, 1.0)))
        return 0
    if a.dv is None or (a.ve is None and a.isp is None):
        p.error("give --dv and one of --ve or --isp, or --table")
    ve = a.ve if a.ve else rocket.exhaust_velocity(a.isp)
    print("exhaust velocity    %.0f m/s  (specific impulse %.0f s)" % (ve, rocket.specific_impulse(ve)))
    print("mass ratio          %.3f  (full mass over empty mass)" % rocket.mass_ratio(a.dv, ve))
    print("propellant fraction %.1f %% of the starting mass" % (100 * rocket.propellant_fraction(a.dv, ve)))
    if a.empty_mass:
        prop = rocket.propellant_mass(a.dv, ve, a.empty_mass)
        print("propellant          %.0f kg to move %.0f kg, %.0f kg at the start" % (prop, a.empty_mass, prop + a.empty_mass))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
