#!/usr/bin/env python3
"""Check a finished photo log against MR-5 (overlap) and MR-6 (position stamp).

    python tools/check_log.py survey-data/photos.csv
    python tools/check_log.py walk/photos.csv --photos walk --line 42.2000,-71.4300,42.2009,-71.4300
    python tools/check_log.py bench/photos.csv --point 42.2000,-71.4300

What it can and cannot prove:

MR-5 forward overlap (75% along the line). Worked out from the distance
between neighboring photos and the photo footprint at the survey height
(60 m unless you pass --height or --logged-height). A walk test at ground
level is judged as if it had been flown at 60 m, because the trigger distance
is what is being tested. Side overlap (65% between lines) depends on the
flight plan and is checked in Module 6, not here.

MR-6 position stamp. Every row must have time, latitude, longitude and
height, a 3D fix and GPS time. Position error can only be measured against
something you surveyed yourself: pass --line (the two ends of a measured
straight line you walked) or --point (a fixed point the aircraft sat on).
Without one of those the script reports the stamp as complete but the 5 m
error as NOT CHECKED.

Exit code 0 if every check that ran passed, 1 if any failed, 2 for a file it cannot read.
"""

from __future__ import annotations

import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from payload_logger import config, geo  # noqa: E402
from payload_logger.csvlog import REQUIRED_COLUMNS, read_rows  # noqa: E402
from payload_logger.timesync import parse_utc  # noqa: E402

MAX_CLOCK_STEP_S = 1.0      # time_utc must match the Pi clock plus offset this well
MAX_HDOP = 2.0
MAX_STAMP_LAG_M = 1.0       # pos_age_s x groundspeed: how far the aircraft moved before the photo


class Report:
    def __init__(self) -> None:
        self.lines: list[tuple[str, str, str]] = []

    def add(self, status: str, name: str, detail: str) -> None:
        self.lines.append((status, name, detail))

    @property
    def failed(self) -> bool:
        return any(s == "FAIL" for s, _, _ in self.lines)

    def print(self) -> None:
        for status, name, detail in self.lines:
            print(f"{status:<12}{name:<34}{detail}")


def _float(row: dict, key: str):
    try:
        return float(row[key])
    except (KeyError, ValueError, TypeError):
        return None


def _pair(text: str, n: int) -> list[float]:
    parts = [float(x) for x in text.split(",")]
    if len(parts) != n:
        raise argparse.ArgumentTypeError(f"expected {n} numbers separated by commas")
    return parts


def check(rows: list[dict], columns: list[str], *, height_m: float | None, logged_height: bool,
          min_overlap: float, max_error_m: float, photos_dir: str | None,
          line: list[float] | None, point: list[float] | None, max_exposure_us: float | None) -> Report:
    rep = Report()

    missing = [c for c in REQUIRED_COLUMNS if c not in columns]
    if missing:
        rep.add("FAIL", "columns", f"missing {', '.join(missing)}")
        return rep
    rep.add("PASS", "columns", f"{len(columns)} columns, all required ones present")
    if not rows:
        rep.add("FAIL", "rows", "the log has no photos")
        return rep
    rep.add("PASS", "rows", f"{len(rows)} photos")

    # ---- MR-6: complete stamp on every row
    bad = []
    for i, r in enumerate(rows, start=1):
        try:
            parse_utc(r["time_utc"])
            lat, lon, alt = float(r["lat"]), float(r["lon"]), float(r["alt_m"])
            if not (-90 <= lat <= 90 and -180 <= lon <= 180) or (lat == 0 and lon == 0):
                raise ValueError("position out of range")
            if not r["filename"].strip():
                raise ValueError("no file name")
            del alt
        except (ValueError, KeyError) as exc:
            bad.append(f"row {i} ({exc})")
    rep.add("FAIL" if bad else "PASS", "MR-6 stamp complete",
            "; ".join(bad[:5]) if bad else "time, lat, lon, height and file name on every row")
    if bad:
        return rep

    if "fix_type" in columns:
        n = sum(1 for r in rows if (_float(r, "fix_type") or 0) < 3)
        rep.add("FAIL" if n else "PASS", "MR-6 GPS fix", f"{n} rows without a 3D fix" if n else "3D fix on every row")
    if "hdop" in columns:
        vals = [v for v in (_float(r, "hdop") for r in rows) if v is not None]
        if vals:
            worst = max(vals)
            rep.add("FAIL" if worst > MAX_HDOP else "PASS", "MR-6 satellite geometry",
                    f"worst HDOP {worst:.2f} (limit {MAX_HDOP})")
    if "time_source" in columns:
        n = sum(1 for r in rows if r.get("time_source") != "gps")
        rep.add("FAIL" if n else "PASS", "MR-6 time source",
                f"{n} rows stamped from the Pi clock, not GPS time" if n else "GPS time on every row")
    if "clock_offset_s" in columns:
        vals = [v for v in (_float(r, "clock_offset_s") for r in rows) if v is not None]
        if vals:
            rep.add("INFO", "Pi clock against GPS time",
                    f"Pi clock was {abs(vals[0]):.1f} s {'behind' if vals[0] > 0 else 'ahead'} at the first photo, "
                    f"drifted {abs(vals[-1] - vals[0]):.3f} s by the last")
            if max(vals) - min(vals) > MAX_CLOCK_STEP_S:
                rep.add("FAIL", "MR-6 clock steady", f"offset moved by {max(vals) - min(vals):.1f} s during the run "
                        "(the Pi clock was reset while logging)")
    times = [parse_utc(r["time_utc"]) for r in rows]
    back = sum(1 for a, b in zip(times, times[1:]) if b <= a)
    rep.add("FAIL" if back else "PASS", "MR-6 time order",
            f"{back} rows go back in time" if back else "times increase down the file")

    if "pos_age_s" in columns and "groundspeed_m_s" in columns:
        lags = [(_float(r, "pos_age_s") or 0.0) * (_float(r, "groundspeed_m_s") or 0.0) for r in rows]
        worst = max(lags)
        rep.add("FAIL" if worst > MAX_STAMP_LAG_M else "PASS", "MR-6 stamp lag",
                f"aircraft moved at most {worst:.2f} m between position message and trigger (limit {MAX_STAMP_LAG_M} m)")

    if photos_dir is not None:
        gone = [r["filename"] for r in rows
                if not os.path.isfile(os.path.join(photos_dir, r["filename"]))
                or os.path.getsize(os.path.join(photos_dir, r["filename"])) == 0]
        rep.add("FAIL" if gone else "PASS", "MR-6 photo files",
                f"{len(gone)} missing or empty, first {gone[0]}" if gone else "every row has its photo")
    else:
        rep.add("NOT CHECKED", "MR-6 photo files", "pass --photos FOLDER to check each file exists")

    pts = [(float(r["lat"]), float(r["lon"])) for r in rows]
    if line is not None:
        a, b = (line[0], line[1]), (line[2], line[3])
        errs = [geo.cross_track_m(lat, lon, a, b) for lat, lon in pts]
        worst = max(errs)
        rep.add("FAIL" if worst > max_error_m else "PASS", f"MR-6 position error ({max_error_m:g} m)",
                f"largest distance from your measured line {worst:.2f} m, typical {sorted(errs)[len(errs) // 2]:.2f} m")
    elif point is not None:
        errs = [geo.distance_m(lat, lon, point[0], point[1]) for lat, lon in pts]
        worst = max(errs)
        rep.add("FAIL" if worst > max_error_m else "PASS", f"MR-6 position error ({max_error_m:g} m)",
                f"largest distance from your fixed point {worst:.2f} m")
    else:
        rep.add("NOT CHECKED", f"MR-6 position error ({max_error_m:g} m)",
                "needs --line or --point from a reference you measured")

    # ---- MR-5: forward overlap
    if len(rows) < 2:
        rep.add("FAIL", "MR-5 forward overlap", "needs at least two photos")
    else:
        worst_overlap, worst_at, worst_gap = 2.0, 0, 0.0
        for i in range(1, len(rows)):
            gap = geo.distance_m(*pts[i - 1], *pts[i])
            h = (float(rows[i]["alt_m"]) + float(rows[i - 1]["alt_m"])) / 2 if logged_height else height_m
            if h <= 0:
                rep.add("FAIL", "MR-5 forward overlap", f"row {i + 1}: logged height {h:.1f} m. Use --height instead")
                return rep
            fp = geo.footprint_m(h, config.ALONG_TRACK_PX, config.PIXEL_PITCH_M, config.FOCAL_LENGTH_M)
            ov = geo.overlap_fraction(gap, fp)
            if ov < worst_overlap:
                worst_overlap, worst_at, worst_gap = ov, i + 1, gap
        where = "logged heights" if logged_height else f"{height_m:g} m height"
        rep.add("FAIL" if worst_overlap < min_overlap else "PASS", f"MR-5 forward overlap ({min_overlap:.0%})",
                f"lowest {worst_overlap:.1%} at row {worst_at} (photos {worst_gap:.2f} m apart, judged at {where})")

    if max_exposure_us is not None and "exposure_us" in columns:
        vals = [v for v in (_float(r, "exposure_us") for r in rows) if v is not None]
        if vals:
            worst = max(vals)
            rep.add("FAIL" if worst > max_exposure_us else "PASS", "motion blur (exposure time)",
                    f"longest exposure {worst:.0f} us, one pixel of blur at {max_exposure_us:.0f} us")
    return rep


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("csv", help="photos.csv written by the payload logger")
    p.add_argument("--photos", help="folder holding the photo files (default: do not check files)")
    p.add_argument("--height", type=float, default=config.SURVEY_HEIGHT_M,
                   help="height in meters used for the overlap check (default: MR-3 survey height)")
    p.add_argument("--logged-height", action="store_true", help="use each row's alt_m for the overlap check (real flights)")
    p.add_argument("--min-overlap", type=float, default=config.FORWARD_OVERLAP)
    p.add_argument("--max-error", type=float, default=config.MAX_POSITION_ERROR_M)
    p.add_argument("--line", type=lambda s: _pair(s, 4), metavar="LAT1,LON1,LAT2,LON2",
                   help="the two ends of the measured line you walked")
    p.add_argument("--point", type=lambda s: _pair(s, 2), metavar="LAT,LON", help="a fixed reference point")
    p.add_argument("--no-exposure-check", action="store_true")
    args = p.parse_args(argv)

    try:
        columns, rows = read_rows(args.csv)
    except OSError as exc:
        print(f"cannot read {args.csv}: {exc}", file=sys.stderr)
        return 2
    limit = None
    if not args.no_exposure_check:
        gsd = geo.gsd_m(config.SURVEY_HEIGHT_M, config.PIXEL_PITCH_M, config.FOCAL_LENGTH_M)
        limit = gsd / config.SURVEY_SPEED_M_S * 1e6
    rep = check(rows, columns, height_m=args.height, logged_height=args.logged_height,
                min_overlap=args.min_overlap, max_error_m=args.max_error, photos_dir=args.photos,
                line=args.line, point=args.point, max_exposure_us=limit)
    rep.print()
    unchecked = sum(1 for status, _, _ in rep.lines if status == "NOT CHECKED")
    result = "FAIL" if rep.failed else "PASS"
    print(f"RESULT: {result}" + (f", with {unchecked} check(s) not run" if unchecked else ""))
    return 1 if rep.failed else 0


if __name__ == "__main__":
    sys.exit(main())
