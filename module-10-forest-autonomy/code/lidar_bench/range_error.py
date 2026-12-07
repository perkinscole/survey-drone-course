"""Reduce the Lesson 1 bench measurements: rangefinder reading against tape
measure, by surface.

Type your readings into a CSV with this header and one row per reading:

    surface,tape_m,lidar_m
    bark,1.00,1.02
    thin stick,2.00,          <- leave lidar_m empty when the sensor gave no
                                 reading, or read the wall behind the target

    python3 -m lidar_bench.range_error my_readings.csv
    python3 -m lidar_bench.range_error lidar_bench/sample_readings.csv

For each surface and distance it prints the number of readings, how many
were missed, the mean error (lidar minus tape) and the spread. Then, for
each surface, the farthest tape distance at which at least 4 readings in 5
came back within the tolerance.
"""

import argparse
import csv
import sys
from collections import defaultdict

import numpy as np


def load(path):
    out = defaultdict(list)
    with open(path, newline="") as f:
        for r in csv.DictReader(f):
            s = r["surface"].strip()
            if not s or s.startswith("#"):
                continue
            raw = (r.get("lidar_m") or "").strip()
            out[(s, float(r["tape_m"]))].append(float(raw) if raw else None)
    if not out:
        raise ValueError(f"{path}: no readings")
    return out


def summarise(readings, tolerance_m=0.10):
    rows = []
    for (surface, tape), vals in sorted(readings.items()):
        got = np.array([v for v in vals if v is not None], dtype=float)
        err = got - tape
        within = int(np.sum(np.abs(err) <= tolerance_m))
        rows.append({
            "surface": surface, "tape_m": tape, "n": len(vals), "missed": len(vals) - len(got),
            "mean_error_m": float(err.mean()) if len(got) else None,
            "spread_m": float(err.std()) if len(got) else None,
            "usable": within >= 0.8 * len(vals),
        })
    return rows


def usable_range(rows):
    """Farthest distance per surface reached without an unusable distance
    before it."""
    out = {}
    for s in sorted({r["surface"] for r in rows}):
        best = 0.0
        for r in sorted((r for r in rows if r["surface"] == s), key=lambda r: r["tape_m"]):
            if not r["usable"]:
                break
            best = r["tape_m"]
        out[s] = best
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("csv")
    ap.add_argument("--tolerance", type=float, default=0.10, help="error that still counts as a hit, m")
    a = ap.parse_args(argv)
    rows = summarise(load(a.csv), a.tolerance)
    print(f"{'surface':<14}{'tape m':>7}{'n':>4}{'missed':>8}{'mean err':>10}{'spread':>8}  usable")
    for r in rows:
        me = f"{r['mean_error_m']:+.3f}" if r["mean_error_m"] is not None else "   none"
        sp = f"{r['spread_m']:.3f}" if r["spread_m"] is not None else " none"
        print(f"{r['surface']:<14}{r['tape_m']:>7.2f}{r['n']:>4d}{r['missed']:>8d}{me:>10}{sp:>8}  {'yes' if r['usable'] else 'NO'}")
    print(f"\nUsable range by surface (4 in 5 readings within {a.tolerance} m):")
    for s, d in usable_range(rows).items():
        print(f"  {s:<14}{d:.2f} m")
    return 0


if __name__ == "__main__":
    sys.exit(main())
