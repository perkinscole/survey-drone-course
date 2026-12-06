import csv
import json
import os

import count_table as ct
import surveylib as sl


def write_marks(path, rows):
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["feature_type", "lat", "lon", "in_use", "sign",
                                          "observer", "source", "notes"])
        w.writeheader()
        for r in rows:
            w.writerow({"source": "", "notes": "SYNTHETIC", **r})


def mark(kind, east, north, use="yes", sign="none", observer="a"):
    lat, lon = sl.latlon_from_offset(42.5, -72.5, east, north)
    return {"feature_type": kind, "lat": f"{lat:.7f}", "lon": f"{lon:.7f}",
            "in_use": use, "sign": sign, "observer": observer}


def test_marks_within_merge_distance_become_one(tmp_path):
    path = tmp_path / "a.csv"
    write_marks(path, [mark("lodge", 0, 0), mark("lodge", 6, 0), mark("lodge", 40, 0)])
    marks, problems = ct.read_annotations(str(path))
    features = ct.merge_marks(marks, 10.0)
    assert not problems
    assert len(features) == 2
    assert sorted(len(f.marks) for f in features) == [1, 2]


def test_lodge_and_dam_never_merge(tmp_path):
    path = tmp_path / "a.csv"
    write_marks(path, [mark("lodge", 0, 0), mark("dam", 3, 0)])
    marks, _ = ct.read_annotations(str(path))
    assert len(ct.merge_marks(marks, 10.0)) == 2


def test_disagreeing_marks_are_disputed():
    assert ct.classify_use(["yes", "no"], []) == "disputed"
    assert ct.classify_use(["yes", "unknown"], []) == "yes"
    assert ct.classify_use(["unknown"], []) == "unknown"


def test_close_pair_is_flagged(tmp_path):
    path = tmp_path / "a.csv"
    write_marks(path, [mark("lodge", 0, 0), mark("lodge", 16, 0), mark("lodge", 200, 0)])
    marks, _ = ct.read_annotations(str(path))
    features = ct.merge_marks(marks, 10.0)
    pairs = ct.near_pairs(features, 10.0)
    assert len(features) == 3 and len(pairs) == 1
    assert 15 < pairs[0][3] < 17


def test_bad_rows_are_listed_not_counted(tmp_path):
    path = tmp_path / "a.csv"
    write_marks(path, [mark("lodge", 0, 0), mark("otter", 5, 5),
                       {**mark("dam", 9, 9), "lat": "north"}])
    marks, problems = ct.read_annotations(str(path))
    assert len(marks) == 1 and len(problems) == 2


def test_synthetic_dataset_outputs(dataset, tmp_path):
    out = tmp_path / "out"
    result = ct.build_outputs(os.path.join(dataset, "annotations.csv"), str(out))
    comp = result["comparison"]
    assert comp["counts"]["lodge"] == {"observer_a": 3, "observer_b": 3, "both": 3}
    assert comp["counts"]["dam"] == {"observer_a": 2, "observer_b": 1, "both": 1}
    assert len(comp["only_a"]) == 1 and not comp["only_b"]
    assert "1 to 2" in result["summary"]
    geo = json.loads((out / "features.geojson").read_text())
    assert geo["type"] == "FeatureCollection" and len(geo["features"]) == 9
    lon, lat = geo["features"][0]["geometry"]["coordinates"]
    assert -73 < lon < -72 and 42 < lat < 43          # GeoJSON order is longitude, latitude
    with open(out / "features.csv", newline="") as f:
        assert len(list(csv.DictReader(f))) == 9
    if result["png"]:
        assert (out / "features.png").stat().st_size > 1000


def test_public_output_rounds_coordinates(dataset, tmp_path):
    out = tmp_path / "pub"
    ct.build_outputs(os.path.join(dataset, "annotations.csv"), str(out), public=True)
    with open(out / "features_public.csv", newline="") as f:
        for row in csv.DictReader(f):
            assert len(row["lat"].split(".")[1]) == 2
            assert len(row["lon"].split(".")[1]) == 2
    text = (out / "features_public.geojson").read_text() + (out / "count_summary_public.md").read_text()
    assert "42.500" not in text
