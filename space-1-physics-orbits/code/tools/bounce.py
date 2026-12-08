"""Lesson 2: what a bounce did to a ball's energy.

Example:  python3 tools/bounce.py --drop 1.00 --bounce 0.55 --mass 0.058
"""
import argparse

import _path  # noqa: F401
from orbitlab import energy


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--drop", type=float, required=True, help="drop height, floor to bottom of ball, m")
    p.add_argument("--bounce", type=float, required=True, help="height of the first bounce, m")
    p.add_argument("--mass", type=float, help="mass of the ball, kg")
    a = p.parse_args(argv)
    b = energy.bounce(a.drop, a.bounce, a.mass)
    print("speed into the floor   %.2f m/s   (from energy: sqrt(2 g h))" % b["speed_in"])
    print("speed out of the floor %.2f m/s" % b["speed_out"])
    print("energy kept            %.0f %%" % (100 * b["energy_kept"]))
    print("energy lost            %.0f %%" % (100 * b["energy_lost"]))
    print("speed ratio out / in   %.2f   (the coefficient of restitution)" % b["restitution"])
    if a.mass:
        print("energy lost            %.3f J" % b["energy_lost_j"])
        print("impulse from the floor %.3f N s   (m times the two speeds added)" % b["impulse"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
