"""Lesson 1: g from a dropped object timed by counting video frames.

Example:  python3 tools/g_drop.py --height 2.00 --frames 153 --fps 240
"""
import argparse

import _path  # noqa: F401
from orbitlab import kinematics


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--height", type=float, required=True, help="bottom of the object at release to the floor, m")
    p.add_argument("--height-error", type=float, default=0.01)
    p.add_argument("--frames", type=float, required=True, help="frames from release to first touch")
    p.add_argument("--frames-error", type=float, default=2.0, help="frames you could be wrong by, both ends together")
    p.add_argument("--fps", type=float, required=True, help="frames per second the video was RECORDED at")
    a = p.parse_args(argv)
    b = kinematics.drop_error_budget(a.height, a.height_error, a.frames, a.frames_error, a.fps)
    print("fall time         %.4f s" % b["time_s"])
    print("no-air prediction %.4f s with g = 9.81" % kinematics.fall_time(a.height, 9.81))
    print("g measured        %.2f m/s^2" % b["g"])
    print("error budget")
    print("  from height     %.2f %%" % (100 * b["from_height"]))
    print("  from time       %.2f %%   (%.0f frames in %.0f, doubled because t is squared)" % (100 * b["from_time"], a.frames_error, a.frames))
    print("  worst case      %.2f %%   so g lies between %.2f and %.2f" % (100 * b["worst_case"], b["g_low"], b["g_high"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
