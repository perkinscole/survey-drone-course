import csv
import os

import check_coverage as cc
import surveylib as sl
from conftest import SITE_BBOX


def rewrite(dataset, tmp_path, change):
    """Copy flight.csv through change(rows) and return the new path."""
    with open(os.path.join(dataset, "flight.csv"), newline="") as f:
        reader = csv.DictReader(f)
        fields, rows = reader.fieldnames, list(reader)
    rows = change(rows) or rows
    path = tmp_path / "flight.csv"
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    return str(path)


def test_footprint_matches_aircraft_md():
    along, cross = sl.footprint_m(60.0)
    assert round(cross) in (81, 82) and round(along) == 46
    assert abs(sl.gsd_m(60.0) * 100 - 1.8) < 0.05


def test_clean_flight_passes(dataset):
    report = cc.run_checks(os.path.join(dataset, "flight.csv"), bbox=SITE_BBOX,
                           expected_lines=8, photo_dir=os.path.join(dataset, "photos"))
    assert report.passed, report.text()
    assert report.numbers["transects"] == 8
    assert report.numbers["along_mean_min"] >= 0.75
    assert min(report.numbers["cross_overlaps"]) >= 0.65
    assert abs(report.numbers["clock_offset_s"]) <= 1.0


def test_dropped_line_fails_cross_overlap(dataset, tmp_path):
    def drop(rows):
        return rows[:56] + rows[84:]      # third line of 28 photos
    report = cc.run_checks(rewrite(dataset, tmp_path, drop), bbox=SITE_BBOX, expected_lines=8)
    assert "cross-track overlap between every pair of lines" in report.failures
    assert "number of lines matches the flight plan" in report.failures


def test_missed_photos_make_a_gap(dataset, tmp_path):
    def miss(rows):
        return rows[:10] + rows[12:]
    report = cc.run_checks(rewrite(dataset, tmp_path, miss))
    assert "no along-track gaps" in report.failures
    assert len(report.numbers["along_gaps"]) == 1


def test_duplicates_are_reported_and_removed(dataset, tmp_path):
    def dup(rows):
        return rows[:20] + rows[17:20] + rows[20:]
    report = cc.run_checks(rewrite(dataset, tmp_path, dup))
    assert report.numbers["duplicate_rows"] == [21, 22, 23]
    assert report.failures == ["no duplicated rows"]


def test_swapped_latlon_passes_range_but_fails_box(dataset, tmp_path):
    def swap(rows):
        for r in rows[40:45]:
            r["lat"], r["lon"] = r["lon"], r["lat"]
    path = rewrite(dataset, tmp_path, swap)
    report = cc.run_checks(path, bbox=SITE_BBOX)
    assert "latitude and longitude in range" not in report.failures
    assert "positions inside the site box" in report.failures
    assert report.numbers["looks_swapped"] == [41, 42, 43, 44, 45]
    assert any(name.startswith("no jump faster") for name in report.failures)


def test_low_height_fails_floor(dataset, tmp_path):
    def sink(rows):
        for r in rows[100:104]:
            r["alt_m"] = "44.0"
    report = cc.run_checks(rewrite(dataset, tmp_path, sink))
    assert "never below 50 m" in report.failures
    assert report.numbers["below_floor"] == [101, 102, 103, 104]


def test_clock_offset_is_measured(dataset, tmp_path):
    from datetime import timedelta

    def shift(rows):
        for r in rows:
            r["time_utc"] = sl.format_time(sl.parse_time(r["time_utc"]) + timedelta(seconds=6))
    report = cc.run_checks(rewrite(dataset, tmp_path, shift),
                           photo_dir=os.path.join(dataset, "photos"))
    assert "camera clock agrees with logger time" in report.failures
    assert 5.0 <= report.numbers["clock_offset_s"] <= 7.0


def test_missing_column_is_an_error(tmp_path):
    path = tmp_path / "bad.csv"
    path.write_text("time_utc,lat,lon\n2027-03-06T14:00:00Z,42.5,-72.5\n")
    try:
        cc.run_checks(str(path))
    except ValueError as exc:
        assert "alt_m" in str(exc)
    else:
        raise AssertionError("expected ValueError")


def test_optional_logger_columns_are_checked(dataset, tmp_path):
    with open(os.path.join(dataset, "flight.csv"), newline="") as f:
        rows = list(csv.DictReader(f))
    for i, r in enumerate(rows):
        r.update(fix_type="3", hdop="0.9", pos_age_s="0.120", alt_msl_m="150.00")
    rows[30]["fix_type"] = "2"
    rows[31]["pos_age_s"] = "1.400"
    path = tmp_path / "flight.csv"
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    report = cc.run_checks(str(path))
    assert "3D GPS fix on every photo" in report.failures
    assert "hdop 2 or lower" not in report.failures
    assert any(n.startswith("position no older") for n in report.failures)

    import geotag
    photos, _ = sl.read_logger_csv(str(path))
    assert geotag.geo_txt_lines(photos[:1])[1].endswith(" 150.00")


def test_burst_photos_are_set_aside(dataset, tmp_path):
    """Burst rows from the Module 4 detector must not split a transect."""
    from datetime import timedelta
    with open(os.path.join(dataset, "flight.csv"), newline="") as f:
        reader = csv.DictReader(f)
        fields, rows = list(reader.fieldnames) + ["burst_event"], list(reader)
    out = []
    for i, r in enumerate(rows):
        out.append(dict(r, burst_event=""))
        if i == 20:
            t = sl.parse_time(r["time_utc"])
            for k in range(5):
                stamp = (t + timedelta(milliseconds=300 * (k + 1))).isoformat(timespec="milliseconds")
                out.append(dict(r, burst_event="1", filename=f"IMG_BURST_{k}.jpg",
                                time_utc=stamp.replace("+00:00", "Z")))
    path = tmp_path / "flight.csv"
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(out)
    report = cc.run_checks(str(path), bbox=SITE_BBOX, expected_lines=8)
    assert report.passed, report.text()
    assert report.numbers["burst_rows"] == 5
    assert report.numbers["transects"] == 8
    assert "burst photo(s) set aside" in report.text()
