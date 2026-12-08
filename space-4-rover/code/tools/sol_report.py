"""Build Session B: the mission report, from the sol records.

    python3 tools/sol_report.py --sols sols
    python3 tools/sol_report.py --sols sols --measured 4.05 1.42

--measured is where the rover REALLY ended, from your tape measure, in the
same site frame. The difference from where it believes it is, is the
navigation error of the whole mission.
"""

import argparse
import json
import math
import os

import _path  # noqa: F401
from roverlab import budget


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sols", default="sols")
    ap.add_argument("--measured", nargs=2, type=float, metavar=("X", "Y"))
    ap.add_argument("--bps", type=float, default=100.0)
    a = ap.parse_args(argv)
    rows, up, down, faults, last = [], 0, 0, [], None
    for name in sorted(n for n in os.listdir(a.sols) if n.startswith("sol_")):
        d = os.path.join(a.sols, name)
        tl = json.load(open(os.path.join(d, "timeline.json"))) if os.path.exists(os.path.join(d, "timeline.json")) else {}
        up += tl.get("uplink_bytes", 0)
        dl_path = os.path.join(d, "downlink.json")
        if not os.path.exists(dl_path):
            rows.append(f"| {name} | no downlink | | | | |")
            continue
        last = dl = json.load(open(dl_path))
        down += dl["bytes"]
        if dl["fault"]:
            faults.append(f"{name}: {dl['fault']} ({dl['mode']})")
        rows.append(f"| {name} | {dl['commands_done']} of {dl['commands_total']} | {dl['mode']} {dl['fault']} | "
                    f"({dl['x_m']:.2f}, {dl['y_m']:.2f}) | {dl['odometer_m']:.2f} | {tl.get('uplink_bytes', 0)} up, {dl['bytes']} down |")
    print("| Sol | Commands done | Mode and fault | Believed position (m) | Odometer (m) | Bytes |")
    print("| --- | --- | --- | --- | --- | --- |")
    print("\n".join(rows))
    print(f"\nData volume: {up} bytes up, {down} bytes down, {up + down} in all. "
          f"At {a.bps:g} bit/s that is {budget.link_seconds(up + down, a.bps):.0f} s of link time.")
    print("Faults handled: " + ("; ".join(faults) if faults else "none"))
    if a.measured and last:
        err = math.hypot(a.measured[0] - last["x_m"], a.measured[1] - last["y_m"])
        pct = 100 * err / last["odometer_m"] if last["odometer_m"] else 0.0
        print(f"Navigation error at the end: {err:.2f} m, which is {pct:.1f}% of the {last['odometer_m']:.2f} m driven.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
