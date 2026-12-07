import json
import os

import pytest

import check_coverage as cc
import count_table as ct
import plant_faults as pf
from conftest import SITE_BBOX


def hunt(folder):
    report = cc.run_checks(os.path.join(folder, "flight.csv"), bbox=SITE_BBOX, expected_lines=8,
                           photo_dir=os.path.join(folder, "photos"))
    counts = ct.build_outputs(os.path.join(folder, "annotations.csv"), os.path.join(folder, "out"))
    return report, counts


def test_source_is_untouched_and_key_written(dataset, tmp_path):
    before = open(os.path.join(dataset, "flight.csv")).read()
    out = tmp_path / "hunt"
    key = pf.plant(dataset, str(out), seed=3)
    assert open(os.path.join(dataset, "flight.csv")).read() == before
    assert {k["fault"] for k in key} == set(pf.FAULTS)
    assert not any("skipped" in k for k in key)
    saved = json.loads((out / pf.ANSWER_KEY).read_text())
    assert len(saved["faults"]) == 5
    assert not (out / "truth.json").exists()


@pytest.mark.parametrize("seed", [1, 2, 3, 4, 5])
def test_every_fault_is_found_by_the_checks(dataset, tmp_path, seed):
    out = tmp_path / "hunt"
    pf.plant(dataset, str(out), seed=seed)
    report, counts = hunt(str(out))
    for name in ("no duplicated rows", "positions inside the site box",
                 "cross-track overlap between every pair of lines",
                 "number of lines matches the flight plan",
                 "camera clock agrees with logger time"):
        assert name in report.failures, (name, report.text())
    assert counts["near_pairs"], counts["summary"]


@pytest.mark.parametrize("fault,failure", [
    ("time_offset", "camera clock agrees with logger time"),
    ("dropped_line", "cross-track overlap between every pair of lines"),
    ("duplicate_rows", "no duplicated rows"),
    ("swap_latlon", "positions inside the site box"),
])
def test_single_fault_trips_only_its_check(dataset, tmp_path, fault, failure):
    out = tmp_path / "hunt"
    pf.plant(dataset, str(out), faults=[fault], seed=11)
    report, counts = hunt(str(out))
    assert failure in report.failures
    assert not counts["near_pairs"]


def test_miscount_changes_the_count(dataset, tmp_path):
    out = tmp_path / "hunt"
    key = pf.plant(dataset, str(out), faults=["miscount"], seed=11)
    report, counts = hunt(str(out))
    assert report.passed
    observer = key[0]["observer"]
    reeds = [p for p in counts["patches"] if p.observer == observer and p.plant == "phragmites"]
    assert len(reeds) == 4                    # the truth is 3
    assert len(counts["near_pairs"]) == 1
    clean = ct.build_outputs(os.path.join(dataset, "annotations.csv"), str(tmp_path / "clean"))
    area = lambda result: sum(p.area_m2 for p in result["patches"]
                              if p.observer == observer and p.plant == "phragmites")
    assert area(counts) > area(clean)         # the extra mark adds reed area that is not there


def test_refuses_a_folder_with_files(dataset, tmp_path):
    (tmp_path / "x.txt").write_text("x")
    with pytest.raises(ValueError):
        pf.plant(dataset, str(tmp_path))
