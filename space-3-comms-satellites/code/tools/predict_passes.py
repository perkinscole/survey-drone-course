#!/usr/bin/env python3
"""Next passes of one satellite over your site, from a TLE file (Lessons 3 and 4).

Needs skyfield:  pip install skyfield
Download a current TLE file yourself (Lesson 3 says where) and pass its path.
Your site comes from commslab/my_site.py unless you give --lat and --lon.

Examples:
  python3 tools/predict_passes.py weather.tle --sat 59051 --hours 48
  python3 tools/predict_passes.py weather.tle --sat 59051 --track 1 --freq 137.9 --csv predicted.csv
"""
import argparse
import csv
from datetime import datetime, timezone

import _path  # noqa: F401
from commslab import my_site, passes


def main(argv=None, now=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tle_file")
    ap.add_argument("--sat", required=True, help="catalog number, or part of the name as written in the file")
    ap.add_argument("--lat", type=float, default=my_site.SITE_LAT_DEG)
    ap.add_argument("--lon", type=float, default=my_site.SITE_LON_DEG)
    ap.add_argument("--height", type=float, default=my_site.SITE_HEIGHT_M or 0.0, help="meters above sea level")
    ap.add_argument("--start", help="UTC start, for example 2026-12-10T00:00. Default: now")
    ap.add_argument("--hours", type=float, default=48.0)
    ap.add_argument("--min-elevation", type=float, default=10.0, help="ignore passes lower than this (default 10)")
    ap.add_argument("--track", type=int, help="print the track of pass number N from the list (1 is the first)")
    ap.add_argument("--freq", type=float, default=137.9, help="MHz, for the Doppler column")
    ap.add_argument("--step", type=float, default=10.0, help="seconds between track rows")
    ap.add_argument("--csv", help="also write the track to this CSV file")
    args = ap.parse_args(argv)
    if args.lat is None or args.lon is None:
        print("no site: fill in commslab/my_site.py or give --lat and --lon")
        return 1
    with open(args.tle_file, encoding="utf-8") as f:
        name, l1, l2 = passes.find_tle(f.read(), args.sat)
    start = datetime.fromisoformat(args.start).replace(tzinfo=timezone.utc) if args.start else (now or datetime.now(timezone.utc))
    epoch = passes.tle_epoch_utc(l1, l2)
    age = (start - epoch).total_seconds() / 86400.0
    print(f"{name or args.sat}: elements from {epoch:%Y-%m-%d %H:%M} UTC, {age:.1f} days before the start time")
    if abs(age) > 7:
        print("WARNING: these elements are more than a week from the start time. Download a fresh file.")
    print(f"orbit height about {passes.mean_altitude_km(l2):.0f} km. Site {args.lat:.3f}, {args.lon:.3f}")
    found = passes.next_passes(name, l1, l2, args.lat, args.lon, args.height, start, args.hours, args.min_elevation)
    if not found:
        print("no passes above the minimum elevation in that time")
        return 0
    print("#   rise_utc             peak_utc  set_utc   minutes  max_el_deg  rise_az  set_az")
    for i, p in enumerate(found, 1):
        print(f"{i:<3} {p.rise_utc:%Y-%m-%d %H:%M:%S}  {p.peak_utc:%H:%M:%S}  {p.set_utc:%H:%M:%S}  "
              f"{p.duration_s / 60:>7.1f}  {p.max_elevation_deg:>10.1f}  {p.rise_azimuth_deg:>7.0f}  {p.set_azimuth_deg:>6.0f}")
    print("Times are UTC. Azimuth is the compass direction in degrees: 0 north, 90 east, 180 south, 270 west.")
    if args.track:
        if not 1 <= args.track <= len(found):
            print("no pass with that number")
            return 1
        p = found[args.track - 1]
        rows = passes.track(name, l1, l2, args.lat, args.lon, args.height, p.rise_utc, p.set_utc, args.freq * 1e6, args.step)
        print(f"\ntrack of pass {args.track} at {args.freq} MHz")
        print("utc       elevation_deg  azimuth_deg  range_km  range_rate_km_s  doppler_hz")
        for r in rows:
            print(f"{r.utc:%H:%M:%S}  {r.elevation_deg:>13.1f}  {r.azimuth_deg:>11.0f}  {r.range_km:>8.0f}  "
                  f"{r.range_rate_km_s:>15.2f}  {r.doppler_hz:>10.0f}")
        if args.csv:
            with open(args.csv, "w", newline="", encoding="utf-8") as f:
                w = csv.writer(f)
                w.writerow(["utc", "elevation_deg", "azimuth_deg", "range_km", "range_rate_km_s", "doppler_hz"])
                for r in rows:
                    w.writerow([r.utc.strftime("%Y-%m-%dT%H:%M:%SZ"), f"{r.elevation_deg:.2f}", f"{r.azimuth_deg:.1f}",
                                f"{r.range_km:.1f}", f"{r.range_rate_km_s:.4f}", f"{r.doppler_hz:.1f}"])
            print(f"wrote {args.csv}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
