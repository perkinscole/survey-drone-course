"""Build Session A, Part 1: a thrown ball with and without air.

Example:  python3 tools/projectile.py --speed 12 --angle 40 --mass 0.058 --cd-area 0.0018
Add --mine to run it with the steps you wrote in orbitlab/my_work.py.
"""
import argparse
import math

import _path  # noqa: F401
from orbitlab import integrator
from orbitlab.constants import AIR_DENSITY


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--speed", type=float, required=True, help="launch speed, m/s")
    p.add_argument("--angle", type=float, default=45.0, help="launch angle above level, degrees")
    p.add_argument("--mass", type=float, default=0.058, help="kg")
    p.add_argument("--cd-area", type=float, default=0.0, help="Cd times frontal area, m^2. 0 is no air")
    p.add_argument("--dt", type=float, default=0.001)
    p.add_argument("--mine", action="store_true", help="use my_better_step from my_work.py")
    a = p.parse_args(argv)
    step = integrator.leapfrog_step
    if a.mine:
        from orbitlab import my_work
        step = my_work.my_better_step
    k = AIR_DENSITY * a.cd_area / (2.0 * a.mass)
    formula = a.speed ** 2 * math.sin(math.radians(2 * a.angle)) / 9.81
    print("no-air formula        range %.2f m" % formula)
    for label, kk in (("stepped, no air", 0.0), ("stepped, with air", k)):
        for dt in (a.dt * 100, a.dt):
            rng, t, top = integrator.projectile_range(a.speed, a.angle, kk, dt, step=step)
            print("%-18s dt = %-6g range %.2f m, time %.2f s, top %.2f m" % (label, dt, rng, t, top))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
