#!/usr/bin/env python3
"""Compare two photo logs: the Python payload logger's and the F Prime one's.

Both files are CSV with at least the columns lat and lon (degrees), one row
per photo, in the order the photos were taken. These are the column names the
Module 2 payload logger writes.

Usage:
    python3 compare_logs.py python_log.csv fprime_log.csv
    python3 compare_logs.py python_log.csv fprime_log.csv --same-flight

Without --same-flight the two logs are from two passes over the same line, so
only counts and photo spacing are compared. With --same-flight both loggers
watched the same flight at the same time (SITL), so each photo in the first
log is also matched to the nearest photo in the second.
"""

from __future__ import annotations

import argparse
import csv
import math
import statistics
import sys

EARTH_RADIUS_M = 6371000.0


def distance_m(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Flat-earth ground distance. Same model as the F Prime DistanceTrigger."""
    mean_lat = math.radians((lat1 + lat2) / 2)
    north = math.radians(lat2 - lat1) * EARTH_RADIUS_M
    east = math.radians(lon2 - lon1) * EARTH_RADIUS_M * math.cos(mean_lat)
    return math.hypot(north, east)


def read_positions(path: str) -> list[tuple[float, float]]:
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames is None or "lat" not in reader.fieldnames or "lon" not in reader.fieldnames:
            raise ValueError(f"{path}: needs lat and lon columns")
        return [(float(r["lat"]), float(r["lon"])) for r in reader if r["lat"] and r["lon"]]


def spacings_m(points: list[tuple[float, float]]) -> list[float]:
    return [distance_m(*a, *b) for a, b in zip(points, points[1:])]


def summarize(points: list[tuple[float, float]]) -> dict[str, float]:
    gaps = spacings_m(points)
    if not gaps:
        return {"photos": len(points), "mean_m": 0.0, "min_m": 0.0, "max_m": 0.0}
    return {
        "photos": len(points),
        "mean_m": statistics.fmean(gaps),
        "min_m": min(gaps),
        "max_m": max(gaps),
    }


def nearest_offsets_m(a: list[tuple[float, float]], b: list[tuple[float, float]]) -> list[float]:
    """For each photo in a, the distance to the nearest photo in b."""
    return [min(distance_m(*p, *q) for q in b) for p in a] if b else []


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("first")
    parser.add_argument("second")
    parser.add_argument("--same-flight", action="store_true")
    args = parser.parse_args(argv)

    a, b = read_positions(args.first), read_positions(args.second)
    for name, points in ((args.first, a), (args.second, b)):
        s = summarize(points)
        print(
            f"{name}: {s['photos']} photos, spacing mean {s['mean_m']:.1f} m, "
            f"min {s['min_m']:.1f} m, max {s['max_m']:.1f} m"
        )
    print(f"photo count difference: {abs(len(a) - len(b))}")
    if args.same_flight and a and b:
        offsets = nearest_offsets_m(a, b)
        print(
            f"nearest-photo offset: median {statistics.median(offsets):.1f} m, max {max(offsets):.1f} m"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
