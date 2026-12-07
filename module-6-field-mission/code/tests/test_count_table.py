import csv
import json
import os

import count_table as ct
import surveylib as sl


def write_marks(path, rows):
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["plant", "lat", "lon", "length_m", "width_m", "confidence",
                                          "observer", "ground_check", "source", "notes"])
        w.writeheader()
        for r in rows:
            w.writerow({"ground_check": "", "source": "", "notes": "SYNTHETIC", **r})


def mark(plant, east, north, length=10.0, width=5.0, confidence="sure", observer="a", ground=""):
    lat, lon = sl.latlon_from_offset(42.5, -72.5, east, north)
    return {"plant": plant, "lat": f"{lat:.7f}", "lon": f"{lon:.7f}",
            "length_m": str(length), "width_m": str(width),
            "confidence": confidence, "observer": observer, "ground_check": ground}


def test_marks_within_merge_distance_become_one(tmp_path):
    path = tmp_path / "a.csv"
    write_marks(path, [mark("phragmites", 0, 0), mark("phragmites", 6, 0), mark("phragmites", 40, 0)])
    marks, problems = ct.read_annotations(str(path))
    patches = ct.merge_marks(marks, 10.0)
    assert not problems
    assert len(patches) == 2
    assert sorted(len(p.marks) for p in patches) == [1, 2]


def test_different_plants_never_merge(tmp_path):
    path = tmp_path / "a.csv"
    write_marks(path, [mark("phragmites", 0, 0), mark("water_chestnut", 3, 0)])
    marks, _ = ct.read_annotations(str(path))
    assert len(ct.merge_marks(marks, 10.0)) == 2


def test_area_is_length_times_width(tmp_path):
    path = tmp_path / "a.csv"
    write_marks(path, [mark("phragmites", 0, 0, length=2.0, width=2.0)])      # the tarp
    marks, _ = ct.read_annotations(str(path))
    patch = ct.merge_marks(marks, 10.0)[0]
    assert patch.area_m2 == 4.0
    assert ct.table_rows([patch])[0]["area_m2"] == "4"


def test_a_stand_marked_twice_keeps_one_area_not_the_sum(tmp_path):
    path = tmp_path / "a.csv"
    write_marks(path, [mark("phragmites", 0, 0, length=10, width=5),
                       mark("phragmites", 4, 0, length=12, width=5)])
    marks, _ = ct.read_annotations(str(path))
    patches = ct.merge_marks(marks, 10.0)
    assert len(patches) == 1
    assert patches[0].area_m2 == 55.0          # mean of 50 and 60, not 110


def test_length_and_width_in_the_wrong_order_are_swapped(tmp_path):
    path = tmp_path / "a.csv"
    write_marks(path, [mark("phragmites", 0, 0, length=3, width=8)])
    marks, problems = ct.read_annotations(str(path))
    assert not problems
    assert (marks[0].length_m, marks[0].width_m) == (8.0, 3.0)


def test_mixed_calls_are_unsure():
    assert ct.classify_confidence(["sure", "sure"], 10, 5) == "sure"
    assert ct.classify_confidence(["sure", "unsure"], 10, 5) == "unsure"
    assert ct.classify_confidence(["unsure"], 10, 5) == "unsure"


def test_close_pair_is_flagged(tmp_path):
    path = tmp_path / "a.csv"
    write_marks(path, [mark("phragmites", 0, 0), mark("phragmites", 16, 0), mark("phragmites", 200, 0)])
    marks, _ = ct.read_annotations(str(path))
    patches = ct.merge_marks(marks, 10.0)
    pairs = ct.near_pairs(patches, 10.0)
    assert len(patches) == 3 and len(pairs) == 1
    assert 15 < pairs[0][3] < 17


def test_bad_rows_are_listed_not_counted(tmp_path):
    path = tmp_path / "a.csv"
    write_marks(path, [mark("phragmites", 0, 0), mark("cattail", 5, 5),
                       {**mark("water_chestnut", 9, 9), "lat": "north"},
                       {**mark("phragmites", 20, 20), "width_m": "0"},
                       {**mark("phragmites", 30, 30), "length_m": "wide"},
                       mark("phragmites", 60, 60, ground="maybe")])
    marks, problems = ct.read_annotations(str(path))
    assert len(marks) == 1 and len(problems) == 5


def test_ground_check_counts(tmp_path):
    path = tmp_path / "a.csv"
    write_marks(path, [mark("phragmites", 0, 0, ground="confirmed"),
                       mark("phragmites", 5, 0),                      # same stand, second mark
                       mark("phragmites", 100, 0, ground="not_confirmed"),
                       mark("phragmites", 200, 0)])
    marks, _ = ct.read_annotations(str(path))
    patches = ct.merge_marks(marks, 10.0)
    assert ct.ground_check_counts(patches) == {
        "patches": 3, "visited": 2, "confirmed": 1, "not_confirmed": 1, "disputed": 0}
    assert sorted(p.ground_checked for p in patches) == ["no", "yes", "yes"]


def test_synthetic_dataset_outputs(dataset, tmp_path):
    out = tmp_path / "out"
    result = ct.build_outputs(os.path.join(dataset, "annotations.csv"), str(out))
    comp = result["comparison"]
    assert comp["counts"]["phragmites"] == {"observer_a": 3, "observer_b": 3, "both": 3}
    assert comp["counts"]["water_chestnut"] == {"observer_a": 2, "observer_b": 1, "both": 1}
    assert len(comp["only_a"]) == 1 and not comp["only_b"]
    assert "1 to 2 patch(es)" in result["summary"]
    # Truth areas: reed 4 + 162 + 72 = 238 m2, water chestnut 120 + 15 = 135 m2.
    # Each observer's length and width are within 10% of the truth.
    for observer in ("observer_a", "observer_b"):
        assert 0.8 * 238 < comp["areas"]["phragmites"][observer] < 1.25 * 238
    assert 0.8 * 135 < comp["areas"]["water_chestnut"]["observer_a"] < 1.25 * 135
    assert result["ground"]["observer_a"] == {
        "patches": 5, "visited": 3, "confirmed": 2, "not_confirmed": 1, "disputed": 0}
    assert "2 of 3 were the mapped plant" in result["summary"]
    geo = json.loads((out / "patches.geojson").read_text())
    assert geo["type"] == "FeatureCollection" and len(geo["features"]) == 9
    lon, lat = geo["features"][0]["geometry"]["coordinates"]
    assert -73 < lon < -72 and 42 < lat < 43          # GeoJSON order is longitude, latitude
    assert geo["features"][0]["properties"]["area_m2"] > 0
    with open(out / "patches.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 9
    for column in ("id", "plant", "lat", "lon", "area_m2", "confidence", "ground_checked", "notes"):
        assert column in rows[0]                       # the MR-12 columns in MISSION.md
    assert (out / "patch_summary.md").exists()
    if result["png"]:
        assert (out / "patches.png").stat().st_size > 1000


def test_public_output_rounds_coordinates(dataset, tmp_path):
    out = tmp_path / "pub"
    ct.build_outputs(os.path.join(dataset, "annotations.csv"), str(out), public=True)
    with open(out / "patches_public.csv", newline="") as f:
        for row in csv.DictReader(f):
            assert len(row["lat"].split(".")[1]) == 2
            assert len(row["lon"].split(".")[1]) == 2
    text = (out / "patches_public.geojson").read_text() + (out / "patch_summary_public.md").read_text()
    assert "42.500" not in text
