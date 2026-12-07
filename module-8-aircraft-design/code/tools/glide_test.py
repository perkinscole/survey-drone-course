#!/usr/bin/env python3
"""Build Session A: reduce hand-launched glide throws to glide ratio, speed and drag.

    python3 tools/glide_test.py data/glide_throws_SYNTHETIC.csv --mass-g 14 --area 0.0252 --span 0.36

The CSV has one row per throw:
    cg_mm,release_height_m,distance_m,time_s,note
cg_mm is the balance point in millimeters aft of the wing leading edge.
Rows whose note starts with "bad" are counted but left out of the medians.
"""

import argparse
import csv
import statistics

from _common import CODE  # noqa: F401
from sizing import air, drag, wing


def read_throws(path):
    throws = []
    with open(path, newline="") as handle:
        for row in csv.DictReader(line for line in handle if not line.startswith("#")):
            throws.append({
                "cg_mm": float(row["cg_mm"]),
                "release_height_m": float(row["release_height_m"]),
                "distance_m": float(row["distance_m"]),
                "time_s": float(row["time_s"]),
                "note": (row.get("note") or "").strip(),
            })
    return throws


def reduce_group(throws, mass_g, area_m2, span_m, oswald_e=0.7):
    """Medians for one center of gravity position."""
    good = [t for t in throws if not t["note"].lower().startswith("bad")]
    if len(good) < 3:
        raise ValueError("need at least 3 good throws at each center of gravity position")
    reduced = [drag.glide_from_throw(t["release_height_m"], t["distance_m"], t["time_s"]) for t in good]
    ratio = statistics.median(r["glide_ratio"] for r in reduced)
    speed = statistics.median(r["speed_ms"] for r in reduced)
    ratios = sorted(r["glide_ratio"] for r in reduced)
    weight = air.weight_n(mass_g / 1000.0)
    aspect = wing.aspect_ratio(span_m, area_m2)
    cl = wing.cl_required(weight, speed, area_m2)
    return {
        "good": len(good), "thrown": len(throws),
        "glide_ratio": ratio, "ratio_low": ratios[0], "ratio_high": ratios[-1],
        "speed_ms": speed, "cl": cl,
        "cd0": drag.cd0_from_glide(ratio, cl, aspect, oswald_e),
        "reynolds": wing.reynolds(speed, wing.mean_chord(span_m, area_m2)),
    }


def by_cg(throws):
    groups = {}
    for t in throws:
        groups.setdefault(t["cg_mm"], []).append(t)
    return dict(sorted(groups.items()))


def report(throws, mass_g, area_m2, span_m, oswald_e=0.7):
    chord_mm = 1000.0 * wing.mean_chord(span_m, area_m2)
    lines = ["%7s %7s %6s %12s %14s %8s %6s %7s %9s"
             % ("cg mm", "% chord", "good", "glide ratio", "low to high", "m/s", "CL", "CD0", "Reynolds")]
    for cg, group in by_cg(throws).items():
        try:
            r = reduce_group(group, mass_g, area_m2, span_m, oswald_e)
        except ValueError:
            lines.append("%7.0f %7.0f %6s  fewer than 3 good throws: no steady glide at this position"
                         % (cg, 100 * cg / chord_mm, "%d/%d" % (
                             sum(1 for t in group if not t["note"].lower().startswith("bad")), len(group))))
            continue
        lines.append("%7.0f %7.0f %6s %12.1f %14s %8.1f %6.2f %7.3f %9.0f"
                     % (cg, 100 * cg / chord_mm, "%d/%d" % (r["good"], r["thrown"]), r["glide_ratio"],
                        "%.1f to %.1f" % (r["ratio_low"], r["ratio_high"]), r["speed_ms"], r["cl"],
                        r["cd0"], r["reynolds"]))
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("throws_csv")
    parser.add_argument("--mass-g", type=float, required=True)
    parser.add_argument("--area", type=float, required=True, help="wing area, square m")
    parser.add_argument("--span", type=float, required=True, help="wing span, m")
    parser.add_argument("--e", type=float, default=0.7, help="Oswald efficiency assumed")
    args = parser.parse_args(argv)
    print(report(read_throws(args.throws_csv), args.mass_g, args.area, args.span, args.e))


if __name__ == "__main__":
    main()
