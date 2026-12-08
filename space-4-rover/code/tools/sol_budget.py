"""Lesson 3: energy for one sol, from each of the rover's two batteries.

    python3 tools/sol_budget.py --computer-w 1.2 --awake-min 30 --motor-w 3.1 --drive-s 120 \\
        --bank-wh 18.5 --pack-wh 9.6

energy = power x time. Each battery is checked on its own, because the
computer cannot borrow from the motor pack or the other way round.
"""

import argparse

import _path  # noqa: F401
from roverlab.budget import energy_wh


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--computer-w", type=float, required=True, help="computer and sensors, watts, measured")
    ap.add_argument("--awake-min", type=float, required=True, help="minutes the computer is on per sol")
    ap.add_argument("--motor-w", type=float, required=True, help="motor pack watts while driving, measured")
    ap.add_argument("--drive-s", type=float, required=True, help="seconds of driving per sol")
    ap.add_argument("--bank-wh", type=float, required=True, help="power bank capacity in watt-hours, from its label")
    ap.add_argument("--pack-wh", type=float, required=True, help="motor pack capacity in watt-hours")
    ap.add_argument("--usable", type=float, default=0.7, help="share of the label capacity you plan to use")
    a = ap.parse_args(argv)
    rows = (("computer, from the power bank", energy_wh(a.computer_w, a.awake_min * 60), a.bank_wh),
            ("motors, from the NiMH pack", energy_wh(a.motor_w, a.drive_s), a.pack_wh))
    for name, used, cap in rows:
        sols = cap * a.usable / used if used else float("inf")
        print(f"{name:<32} {used:6.3f} Wh per sol   {cap:5.1f} Wh label x {a.usable:g} usable = {sols:6.1f} sols")
    print("The battery with fewer sols ends the mission.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
