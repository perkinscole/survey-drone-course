"""Ground planning: GOTO commands around the hazards the rover has reported.

    python3 tools/plan_route.py --to 4.0 1.5 --sols sols --seq 7

Reads every downlink.json under --sols, starts from the last reported
position, and prints a sequence you can save and send.
"""

import argparse
import json
import os

import _path  # noqa: F401
from roverlab import groundplan
from roverlab.sequence import Sequence


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--to", nargs=2, type=float, required=True, metavar=("X", "Y"))
    ap.add_argument("--sols", default="sols")
    ap.add_argument("--seq", type=int, default=1)
    ap.add_argument("--keepout", type=float, default=0.45)
    ap.add_argument("--scan", type=int, default=0, help="end with SCAN of this many readings")
    a = ap.parse_args(argv)
    start, hazards = (0.0, 0.0), []
    if os.path.isdir(a.sols):
        for name in sorted(os.listdir(a.sols)):
            path = os.path.join(a.sols, name, "downlink.json")
            if os.path.exists(path):
                with open(path) as f:
                    d = json.load(f)
                start = (d["x_m"], d["y_m"])
                hazards += [tuple(h) for h in d["hazards"]]
    path = groundplan.plan_route(start, tuple(a.to), hazards, a.keepout)
    if path is None:
        print("No route: the known hazards wall off the target, or the target is inside a keep-out circle.")
        return 1
    path = groundplan.simplify(path, hazards, a.keepout)
    commands = groundplan.route_to_commands(path)
    if a.scan:
        from roverlab.sequence import Command
        commands.append(Command("SCAN", (a.scan,)))
    print(f"# from ({start[0]:.2f}, {start[1]:.2f}), {len(hazards)} known hazard(s), keep-out {a.keepout:g} m")
    print(Sequence(a.seq, tuple(commands)).text(), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
