#!/usr/bin/env python3
"""How much does a GPS position wander when the aircraft does not move? (Lesson 1)

Input, one of:
  a ground station telemetry log (.tlog), read with pymavlink
  a CSV file with a header row containing lat and lon columns (decimal degrees)

    python gps_scatter.py flight.tlog
    python gps_scatter.py notes.csv --limit 5

Prints the mean position, and how far the samples sit from it: typical
(median), the distance 95% of samples are inside, and the largest. Compares
the 95% figure with MR-6 (5 m).

This measures scatter (how repeatable the position is), not accuracy (how far
the mean is from the truth). A GPS can be steady and still be a few meters off.
"""

from __future__ import annotations

import argparse
import csv
import math
import sys

EARTH_RADIUS_M = 6371000.0


def read_csv(path: str) -> list[tuple[float, float]]:
    with open(path, newline="", encoding="utf-8") as f:
        return [(float(r["lat"]), float(r["lon"])) for r in csv.DictReader(f) if r.get("lat") and r.get("lon")]


def read_tlog(path: str, message: str = "GPS_RAW_INT") -> list[tuple[float, float]]:
    from pymavlink import mavutil  # only needed for .tlog files

    log = mavutil.mavlink_connection(path)
    pts = []
    while True:
        msg = log.recv_match(type=[message], blocking=False)
        if msg is None:
            break
        if message == "GPS_RAW_INT" and msg.fix_type < 3:
            continue
        pts.append((msg.lat / 1e7, msg.lon / 1e7))
    return pts


def scatter(points: list[tuple[float, float]]) -> dict:
    """Distances in meters of each point from the mean position."""
    if len(points) < 2:
        raise ValueError("need at least two positions")
    lat0 = sum(p[0] for p in points) / len(points)
    lon0 = sum(p[1] for p in points) / len(points)
    m_per_deg_lat = math.radians(1.0) * EARTH_RADIUS_M
    m_per_deg_lon = m_per_deg_lat * math.cos(math.radians(lat0))
    d = sorted(math.hypot((lat - lat0) * m_per_deg_lat, (lon - lon0) * m_per_deg_lon) for lat, lon in points)

    def pct(q: float) -> float:
        return d[min(len(d) - 1, math.ceil(q * len(d)) - 1)]

    return {"n": len(d), "mean_lat": lat0, "mean_lon": lon0,
            "median_m": pct(0.50), "p95_m": pct(0.95), "max_m": d[-1]}


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("file")
    p.add_argument("--message", default="GPS_RAW_INT", choices=("GPS_RAW_INT", "GLOBAL_POSITION_INT"),
                   help="for .tlog files: raw GPS (default) or the autopilot's fused position")
    p.add_argument("--limit", type=float, default=5.0, help="MR-6 position error limit, meters")
    args = p.parse_args(argv)
    points = read_csv(args.file) if args.file.lower().endswith(".csv") else read_tlog(args.file, args.message)
    try:
        s = scatter(points)
    except ValueError as exc:
        print(f"{args.file}: {exc}", file=sys.stderr)
        return 2
    print(f"samples            {s['n']}")
    print(f"mean position      {s['mean_lat']:.7f}, {s['mean_lon']:.7f}")
    print(f"typical (median)   {s['median_m']:.2f} m from the mean")
    print(f"95% of samples     within {s['p95_m']:.2f} m")
    print(f"largest            {s['max_m']:.2f} m")
    ok = s["p95_m"] <= args.limit
    print(f"MR-6 ({args.limit:g} m)         {'scatter is inside the limit' if ok else 'scatter is OUTSIDE the limit'}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
