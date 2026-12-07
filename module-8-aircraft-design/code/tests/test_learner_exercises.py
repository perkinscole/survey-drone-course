"""Tests for your own work. Skipped until you run with LEARNER=1.

    LEARNER=1 python3 -m pytest -q tests/test_learner_exercises.py
"""

import json
import os

import pytest

from sizing import sheet, survey

import learner_exercises as mine

CODE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pytestmark = pytest.mark.skipif(os.environ.get("LEARNER") != "1",
                                reason="learner exercise: run with LEARNER=1 when you have done it")


def my_sheet(name):
    path = os.path.join(CODE, "designs", name)
    assert os.path.exists(path), "copy the template from designs/templates/ to designs/%s first" % name
    return sheet.load(path)


def test_lesson_1_my_numbers_are_measured():
    path = os.path.join(CODE, "my_numbers.json")
    assert os.path.exists(path), "copy data/numbers_course_guesses.json to my_numbers.json first"
    with open(path) as handle:
        raw = json.load(handle)
    still_guesses = [key for key, entry in raw.items() if not entry.get("measured")]
    assert not still_guesses, "still course guesses: %s" % still_guesses


def test_lesson_1_crossover():
    def flights(site_ha):
        return survey.flights_needed(site_ha, 5.0, 28.6, 8.0, 11.3, 120.0)

    size = mine.crossover_site_ha(flights, packs=2)
    assert isinstance(size, int)
    assert flights(size) > 2
    assert flights(size - 1) <= 2
    assert mine.crossover_site_ha(lambda site_ha: 1, packs=2, largest_ha=50) is None


def test_lesson_2_my_fixed_wing_passes_the_wing_checks():
    results = sheet.check(my_sheet("my_fixed_wing.json"))
    by_id = {row[0]: row[1] for row in results}
    for check_id in ("C1", "C2", "C3", "C4", "C5"):
        assert by_id[check_id] == "PASS", sheet.format_results(results)


def test_lesson_3_cg_limits():
    forward, aft = mine.cg_limits_mm(0.466, 0.225)
    assert forward == 60 and aft == 94
    forward, aft = mine.cg_limits_mm(0.444, 0.070, most_margin=0.15, least_margin=0.05)
    assert forward == 21 and aft == 28


def test_lesson_3_cg_from_items():
    # 500 g at 40 mm and 909 g at 100 mm balance at 78.7 mm
    assert mine.cg_from_items([(500, 40), (909, 100)]) == pytest.approx(78.7, abs=0.05)
    # moving the heavy item forward moves the balance point forward
    assert mine.cg_from_items([(500, -20), (909, 100)]) < 78.7
    with pytest.raises(ValueError):
        mine.cg_from_items([])


def test_lesson_3_my_fixed_wing_is_stable():
    results = sheet.check(my_sheet("my_fixed_wing.json"))
    by_id = {row[0]: row[1] for row in results}
    assert by_id["C6"] == "PASS" and by_id["C7"] == "PASS", sheet.format_results(results)


def test_lesson_4_hybrid_energy():
    assert mine.hybrid_energy_wh(286.0, 90.0, 79.0, 764.0) == pytest.approx(23.9, abs=0.1)
    assert mine.hybrid_energy_wh(300.0, 0.0, 100.0, 3600.0) == pytest.approx(100.0)


def test_lesson_4_my_hybrid_passes_review():
    results = sheet.check(my_sheet("my_hybrid.json"))
    assert sheet.passed(results), sheet.format_results(results)
