#!/usr/bin/env python3
"""Quality checks on the payload logger CSV against MR-3 to MR-7.

Reports, in this order:

    1. Row problems: unparsed rows, duplicated rows, time going backwards,
       positions outside the site box, impossible jumps between photos.
    2. Height against MR-3 (60 m planned, never below 50 m, never above 120 m).
    3. Along-track overlap on each transect against MR-5 (75%).
    4. Cross-track overlap between neighboring transects against MR-5 (65%).
    5. Area covered against MR-4 and photo time span against MR-7.
    6. GPS fix, hdop and position age, if the logger wrote those columns (MR-6).
    7. With --photos: camera clock in each photo's EXIF against the CSV time.

Usage:
    python3 check_coverage.py flight.csv
    python3 check_coverage.py flight.csv --bbox 42.49 42.51 -72.51 -72.49 \
        --expected-lines 8 --photos photos/

Exit code 0 means every check passed. Exit code 1 means at least one failed.
The report is evidence for the field report, pass or fail. Never edit the CSV
to make it pass. Work on a copy and keep the original read-only.
"""

from __future__ import annotations

import argparse
import os
import sys
from dataclasses import dataclass, field

import surveylib as sl

# TODO(learner): set these from your survey protocol before the field flight.
# Done looks like: the numbers here match the protocol the biologist signed,
# and the report from your SITL run of the real site passes with them.
GAP_ALONG_OVERLAP = 0.60       # a photo pair below this is a gap (a missed photo gives about 0.50)
HEIGHT_TOLERANCE_M = 5.0       # allowed mean deviation from the planned height
MAX_SPEED_MS = 12.0            # no quadcopter of ours moves faster between photos
CLOCK_TOLERANCE_S = 2.0        # camera clock against logger time
MAX_HDOP = 2.0                 # hdop: a GPS geometry number, lower is better. Set with Module 2's notes
MAX_POSITION_AGE_S = 0.5       # age of the autopilot position when the photo was taken
LONG_SIDE_ACROSS_TRACK = True  # how the camera sits in the pod. Check your pod drawing.


@dataclass
class Report:
    lines: list[str] = field(default_factory=list)
    failures: list[str] = field(default_factory=list)
    numbers: dict = field(default_factory=dict)

    def say(self, text: str = "") -> None:
        self.lines.append(text)

    def check(self, name: str, ok: bool, detail: str) -> None:
        self.lines.append(f"[{'PASS' if ok else 'FAIL'}] {name}: {detail}")
        if not ok:
            self.failures.append(name)

    @property
    def passed(self) -> bool:
        return not self.failures

    def text(self) -> str:
        return "\n".join(self.lines)


def find_duplicates(photos: list[sl.Photo]) -> tuple[list[sl.Photo], list[int]]:
    """Return (photos without repeats, row numbers of the repeats).

    A repeat is a row with a file name already seen, or the same time and
    position as an earlier row.
    """
    seen_names: set[str] = set()
    seen_fixes: set[tuple] = set()
    kept, repeats = [], []
    for p in photos:
        fix = (p.time, p.lat, p.lon)
        if p.filename in seen_names or fix in seen_fixes:
            repeats.append(p.row)
            continue
        seen_names.add(p.filename)
        seen_fixes.add(fix)
        kept.append(p)
    return kept, repeats


def check_rows(photos, problems, bbox, report: Report) -> list[sl.Photo]:
    report.say("1. Rows")
    report.check("rows parse", not problems,
                 f"{len(problems)} unparsed row(s)" + (": " + "; ".join(problems[:3]) if problems else ""))

    photos, repeats = find_duplicates(photos)
    report.numbers["duplicate_rows"] = repeats
    report.check("no duplicated rows", not repeats,
                 f"{len(repeats)} repeat(s)" + (f" at rows {repeats[:10]}" if repeats else ""))

    bad_range = [p.row for p in photos if not (-90 <= p.lat <= 90 and -180 <= p.lon <= 180)]
    report.check("latitude and longitude in range", not bad_range,
                 f"{len(bad_range)} row(s) out of range" + (f" at rows {bad_range[:10]}" if bad_range else ""))

    if bbox:
        lat_min, lat_max, lon_min, lon_max = bbox
        outside = [p.row for p in photos
                   if not (lat_min <= p.lat <= lat_max and lon_min <= p.lon <= lon_max)]
        outside_set = set(outside)
        looks_swapped = [p.row for p in photos
                         if p.row in outside_set
                         and lat_min <= p.lon <= lat_max and lon_min <= p.lat <= lon_max]
        detail = f"{len(outside)} row(s) outside the site box"
        if outside:
            detail += f" at rows {outside[:10]}"
        if looks_swapped:
            detail += f". {len(looks_swapped)} of them fit the box with lat and lon swapped"
        report.numbers["outside_bbox"] = outside
        report.numbers["looks_swapped"] = looks_swapped
        report.check("positions inside the site box", not outside, detail)
    else:
        report.say("[SKIP] positions inside the site box: no --bbox given. "
                   "A swapped latitude and longitude can pass the range check, so give one.")

    backwards = [b.row for a, b in zip(photos, photos[1:]) if b.time <= a.time]
    report.numbers["time_backwards"] = backwards
    report.check("time increases row to row", not backwards,
                 f"{len(backwards)} row(s) not later than the row before"
                 + (f" at rows {backwards[:10]}" if backwards else ""))

    jumps = []
    for a, b in zip(photos, photos[1:]):
        dt = (b.time - a.time).total_seconds()
        dist = sl.distance_m(a.lat, a.lon, b.lat, b.lon)
        if dt > 0 and dist / dt > MAX_SPEED_MS:
            jumps.append(b.row)
    report.numbers["jumps"] = jumps
    report.check(f"no jump faster than {MAX_SPEED_MS:g} m/s between photos", not jumps,
                 f"{len(jumps)} jump(s)" + (f" at rows {jumps[:10]}" if jumps else ""))
    return photos


def check_height(photos, planned_height, report: Report) -> None:
    report.say()
    report.say("2. Height (MR-3)")
    alts = [p.alt_m for p in photos]
    mean = sum(alts) / len(alts)
    low = [p.row for p in photos if p.alt_m < sl.MR3_MIN_HEIGHT_M]
    high = [p.row for p in photos if p.alt_m > sl.MR3_MAX_HEIGHT_M]
    report.numbers.update(height_mean=mean, height_min=min(alts), height_max=max(alts),
                          below_floor=low, above_ceiling=high)
    report.say(f"    mean {mean:.1f} m, lowest {min(alts):.1f} m, highest {max(alts):.1f} m, "
               f"planned {planned_height:g} m, ground detail at the mean {sl.gsd_m(mean) * 100:.1f} cm per pixel")
    report.check("mean height near plan", abs(mean - planned_height) <= HEIGHT_TOLERANCE_M,
                 f"mean is {mean - planned_height:+.1f} m from plan, allowed {HEIGHT_TOLERANCE_M:g} m")
    report.check(f"never below {sl.MR3_MIN_HEIGHT_M:g} m", not low,
                 f"{len(low)} photo(s) below" + (f" at rows {low[:10]}" if low else ""))
    report.check(f"never above {sl.MR3_MAX_HEIGHT_M:g} m", not high,
                 f"{len(high)} photo(s) above" + (f" at rows {high[:10]}" if high else ""))
    report.check("ground detail meets MR-2 (3 cm or smaller)", sl.gsd_m(max(alts)) <= 0.03,
                 f"{sl.gsd_m(max(alts)) * 100:.1f} cm per pixel at the highest photo")


def check_overlap(photos, expected_lines, report: Report) -> None:
    report.say()
    report.say("3. Along-track overlap (MR-5, 75%)")
    transects, axis = sl.split_transects(photos)
    report.numbers["transects"] = len(transects)
    report.numbers["axis_deg"] = axis
    if len(transects) < 1:
        report.check("transects found", False, "no straight line of 3 or more photos found")
        return
    report.say(f"    {len(transects)} transect(s) found, lines run along {axis:.0f} degrees from north")

    worst_overall = 1.0
    all_gaps = []
    means = []
    for n, t in enumerate(transects, start=1):
        pos = sl.along_positions(t, axis)
        overlaps = []
        for i in range(len(pos) - 1):
            height = (t.photos[i].alt_m + t.photos[i + 1].alt_m) / 2
            along_fp, _ = sl.footprint_m(height, LONG_SIDE_ACROSS_TRACK)
            ov = 1.0 - abs(pos[i + 1] - pos[i]) / along_fp
            overlaps.append(ov)
            if ov < GAP_ALONG_OVERLAP:
                all_gaps.append((n, t.photos[i].filename, t.photos[i + 1].filename, ov))
        mean_ov = sum(overlaps) / len(overlaps)
        means.append(mean_ov)
        worst_overall = min(worst_overall, min(overlaps))
        report.say(f"    line {n}: {len(t.photos)} photos, mean overlap {mean_ov * 100:.0f}%, "
                   f"worst pair {min(overlaps) * 100:.0f}%")
    report.numbers.update(along_mean_min=min(means), along_worst=worst_overall, along_gaps=all_gaps)
    report.check("mean along-track overlap on every line", min(means) >= sl.MR5_ALONG_OVERLAP,
                 f"lowest line mean {min(means) * 100:.0f}%, required {sl.MR5_ALONG_OVERLAP * 100:.0f}%")
    gap_text = f"{len(all_gaps)} gap(s) below {GAP_ALONG_OVERLAP * 100:.0f}%"
    for n, a, b, ov in all_gaps[:5]:
        gap_text += f"; line {n} between {a} and {b} ({ov * 100:.0f}%)"
    report.check("no along-track gaps", not all_gaps, gap_text)

    report.say()
    report.say("4. Cross-track overlap (MR-5, 65%)")
    ordered = sorted(transects, key=lambda t: t.cross_m)
    mean_height = sum(p.alt_m for p in photos) / len(photos)
    along_fp, cross_fp = sl.footprint_m(mean_height, LONG_SIDE_ACROSS_TRACK)
    side = []
    for a, b in zip(ordered, ordered[1:]):
        spacing = abs(b.cross_m - a.cross_m)
        ov = 1.0 - spacing / cross_fp
        side.append((spacing, ov))
        report.say(f"    lines {spacing:.1f} m apart, overlap {ov * 100:.0f}%")
    report.numbers["cross_overlaps"] = [ov for _, ov in side]
    if side:
        worst = min(ov for _, ov in side)
        report.check("cross-track overlap between every pair of lines", worst >= sl.MR5_CROSS_OVERLAP,
                     f"worst {worst * 100:.0f}%, required {sl.MR5_CROSS_OVERLAP * 100:.0f}%")
    else:
        report.say("[SKIP] cross-track overlap: only one line found")
    if expected_lines is not None:
        report.check("number of lines matches the flight plan", len(transects) == expected_lines,
                     f"found {len(transects)}, plan has {expected_lines}")
    else:
        report.say("[SKIP] number of lines against the plan: no --expected-lines given")

    report.say()
    report.say("5. Area and time (MR-4, MR-7)")
    line_len = max(max(sl.along_positions(t, axis)) - min(sl.along_positions(t, axis)) for t in transects)
    span = ordered[-1].cross_m - ordered[0].cross_m
    area_ha = (line_len + along_fp) * (span + cross_fp) / 10000.0
    minutes = (photos[-1].time - photos[0].time).total_seconds() / 60.0
    report.numbers.update(area_ha=area_ha, photo_minutes=minutes)
    report.say(f"    photographed box about {line_len + along_fp:.0f} m x {span + cross_fp:.0f} m, "
               f"{area_ha:.1f} ha including the photo edges (MR-4 plans up to {sl.MR4_MAX_AREA_HA:g} ha of site per flight)")
    report.check("first photo to last photo inside MR-7", 0 < minutes <= sl.MR7_MAX_FLIGHT_MIN,
                 f"{minutes:.1f} min, limit {sl.MR7_MAX_FLIGHT_MIN:g} min for the whole flight. "
                 "Takeoff and landing times come from the flight log, not from this file")


def _num(photo, column):
    try:
        return float(photo.raw.get(column, ""))
    except (TypeError, ValueError):
        return None


def check_fix_quality(photos, report: Report) -> None:
    """Uses the Module 2 logger's optional columns when they are in the file."""
    columns = [c for c in ("fix_type", "hdop", "pos_age_s") if any(c in p.raw for p in photos[:1])]
    report.say()
    report.say("6. Position quality columns (MR-6)")
    if not columns:
        report.say("[SKIP] no fix_type, hdop or pos_age_s column in this file")
        return
    if "fix_type" in columns:
        bad = [p.row for p in photos if (_num(p, "fix_type") or 0) < 3]
        report.check("3D GPS fix on every photo", not bad,
                     f"{len(bad)} photo(s) without a 3D fix" + (f" at rows {bad[:10]}" if bad else ""))
    if "hdop" in columns:
        bad = [p.row for p in photos if (_num(p, "hdop") or 0) > MAX_HDOP]
        report.check(f"hdop {MAX_HDOP:g} or lower", not bad,
                     f"{len(bad)} photo(s) above" + (f" at rows {bad[:10]}" if bad else ""))
    if "pos_age_s" in columns:
        bad = [p.row for p in photos if (_num(p, "pos_age_s") or 0) > MAX_POSITION_AGE_S]
        report.check(f"position no older than {MAX_POSITION_AGE_S:g} s when the photo was taken", not bad,
                     f"{len(bad)} photo(s) with an older position" + (f" at rows {bad[:10]}" if bad else "")
                     + ". At 5 m/s, 1 s of age is 5 m, the whole MR-6 allowance")


def read_exif_time(path: str):
    """Return the camera's DateTimeOriginal as a UTC datetime, or None.

    The EXIF time has no zone. This function treats it as UTC, which is true
    only if the Pi clock is set to UTC. Say which in your protocol.
    """
    from datetime import datetime, timezone
    try:
        from PIL import Image
    except ImportError:
        return None
    try:
        with Image.open(path) as img:
            exif = img.getexif()
            text = exif.get_ifd(0x8769).get(0x9003) or exif.get(0x0132)
    except (OSError, ValueError):
        return None
    if not text:
        return None
    try:
        return datetime.strptime(str(text).strip(), "%Y:%m:%d %H:%M:%S").replace(tzinfo=timezone.utc)
    except ValueError:
        return None


def check_clock(photos, photo_dir, report: Report) -> None:
    report.say()
    report.say("7. Camera clock against logger time")
    offsets, missing = [], []
    for p in photos:
        path = os.path.join(photo_dir, p.filename)
        if not os.path.exists(path):
            missing.append(p.filename)
            continue
        cam = read_exif_time(path)
        if cam is not None:
            offsets.append((p.time - cam).total_seconds())
    report.numbers["missing_photos"] = missing
    report.check("every row has its photo file", not missing,
                 f"{len(missing)} missing" + (f", first {missing[:3]}" if missing else ""))
    if not offsets:
        report.say("[SKIP] clock offset: no photo carried an EXIF time (or Pillow is not installed)")
        return
    offsets.sort()
    median = offsets[len(offsets) // 2]
    spread = offsets[-1] - offsets[0]
    report.numbers.update(clock_offset_s=median, clock_spread_s=spread)
    report.check("camera clock agrees with logger time", abs(median) <= CLOCK_TOLERANCE_S,
                 f"median offset {median:+.1f} s (logger minus camera), allowed {CLOCK_TOLERANCE_S:g} s. "
                 f"At 5 m/s each second moves a photo 5 m on the map")
    report.check("offset is the same for every photo", spread <= 2 * CLOCK_TOLERANCE_S,
                 f"spread {spread:.1f} s")


def run_checks(csv_path: str, bbox=None, expected_lines=None, photo_dir=None,
               planned_height: float = sl.MR3_SURVEY_HEIGHT_M) -> Report:
    report = Report()
    report.say(f"Coverage report for {csv_path}")
    extra = [c for c in sl.read_fieldnames(csv_path) if c not in sl.REQUIRED_COLUMNS]
    if extra:
        report.say(f"Extra columns kept and not checked: {', '.join(extra)}")
    report.say()
    photos, problems = sl.read_logger_csv(csv_path)
    # Burst photos (Module 4 detector) are extra shots taken while stopped.
    # They are not part of the transect pattern, so they are set aside here.
    bursts = [p for p in photos if (p.raw.get("burst_event") or "").strip()]
    if bursts:
        photos = [p for p in photos if not (p.raw.get("burst_event") or "").strip()]
        report.say(f"{len(bursts)} burst photo(s) set aside and not counted in coverage "
                   f"(rows {[p.row for p in bursts][:10]})")
        report.say()
    report.numbers["burst_rows"] = len(bursts)
    report.numbers["rows"] = len(photos)
    if len(photos) < 3:
        report.check("enough rows", False, f"{len(photos)} usable row(s)")
        return report
    photos = check_rows(photos, problems, bbox, report)
    sl.to_local(photos)
    check_height(photos, planned_height, report)
    check_overlap(photos, expected_lines, report)
    check_fix_quality(photos, report)
    if photo_dir:
        check_clock(photos, photo_dir, report)
    report.say()
    report.say("RESULT: " + ("all checks passed" if report.passed
                             else "FAILED: " + ", ".join(report.failures)))
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description="Check the payload logger CSV against MR-3 to MR-7.")
    parser.add_argument("csv")
    parser.add_argument("--bbox", nargs=4, type=float,
                        metavar=("LAT_MIN", "LAT_MAX", "LON_MIN", "LON_MAX"),
                        help="site box. Positions outside it fail")
    parser.add_argument("--expected-lines", type=int, help="number of transects in the flight plan")
    parser.add_argument("--photos", help="folder of photos, to compare camera clock with logger time")
    parser.add_argument("--planned-height", type=float, default=sl.MR3_SURVEY_HEIGHT_M)
    args = parser.parse_args()
    report = run_checks(args.csv, args.bbox, args.expected_lines, args.photos, args.planned_height)
    print(report.text())
    return 0 if report.passed else 1


if __name__ == "__main__":
    sys.exit(main())
