"""Lesson 2: drive a square and see where dead reckoning puts you.

    python3 tools/square.py                       simulator, gyro heading
    python3 tools/square.py --no-gyro             heading from the encoders, scrub calibrated
    python3 tools/square.py --no-gyro --believed-scrub 1.0     encoders, scrub never measured
    python3 tools/square.py --side 1.0 --rover    on the Pi
"""

import argparse

import _common as c
from roverlab import sequence
from roverlab.executive import Executive


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--side", type=float, default=1.0, help="side of the square in m")
    ap.add_argument("--no-gyro", action="store_true")
    ap.add_argument("--believed-scrub", type=float, help="what the rover BELIEVES turn_scrub is. The simulated ground keeps the config value")
    ap.add_argument("--right-gain", type=float, default=1.0, help="simulator: right wheels this much bigger")
    ap.add_argument("--slip", type=float, default=0.03)
    ap.add_argument("--config")
    ap.add_argument("--rover", action="store_true")
    a = ap.parse_args(argv)
    cfg = c.load_config(a.config)
    if a.no_gyro:
        cfg.use_gyro = False
    seq = sequence.parse("SEQ 1\n" + f"DRIVE {a.side}\nTURN 90\n" * 4 + "END\n")
    if a.rover:
        hw = c.make_rover(cfg, True)
        try:
            r = Executive(hw, cfg).run(seq)
        finally:
            hw.close()
        c.print_result(r)
        print("Now measure from the start mark to the rover with the tape. That is the closing error.")
        return 0
    hw = c.make_rover(cfg, False)
    hw.slip, hw.gain = a.slip, (1.0, a.right_gain)
    if a.believed_scrub is not None:
        # The simulated ground keeps the true value. The rover is told another.
        import copy
        cfg = copy.copy(cfg)
        cfg.turn_scrub = a.believed_scrub
    r = Executive(hw, cfg).run(seq)
    c.print_result(r, hw.truth_pose())
    t = hw.truth_pose()
    import math
    print(f"closing error (truth, start to finish): {math.hypot(t.x, t.y):.2f} m over {4 * a.side:g} m driven")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
