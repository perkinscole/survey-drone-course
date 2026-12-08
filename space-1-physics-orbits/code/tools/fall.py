"""Lesson 2: step a fall with air drag, and fit the drag from a timed fall.

Fit Cd*A from one coffee filter falling 2 m in 2.3 s, then predict four stacked:
  python3 tools/fall.py --mass 0.0015 --height 2.0 --fit-time 2.3
  python3 tools/fall.py --mass 0.0060 --height 2.0 --cd-area 0.0350
"""
import argparse

import _path  # noqa: F401
from orbitlab import drag, kinematics


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--mass", type=float, required=True, help="kg")
    p.add_argument("--height", type=float, required=True, help="m")
    p.add_argument("--cd-area", type=float, help="Cd times frontal area, m^2")
    p.add_argument("--fit-time", type=float, help="a measured fall time, s. Finds the Cd*A that matches it")
    p.add_argument("--dt", type=float, default=0.001, help="time step, s")
    a = p.parse_args(argv)
    if a.fit_time:
        cda = drag.fit_cd_area(a.mass, a.height, a.fit_time)
        print("Cd*A that gives %.2f s over %.2f m: %.4f m^2" % (a.fit_time, a.height, cda))
    elif a.cd_area:
        cda = a.cd_area
    else:
        p.error("give --cd-area or --fit-time")
    print("no-air fall time   %.3f s" % kinematics.fall_time(a.height, 9.81))
    print("terminal speed     %.2f m/s" % drag.terminal_speed(a.mass, cda))
    for dt in (a.dt * 100, a.dt * 10, a.dt):
        t, v = drag.fall_with_drag(a.mass, cda, a.height, dt=dt)
        print("dt = %-7g fall time %.3f s, speed at the floor %.2f m/s" % (dt, t, v))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
