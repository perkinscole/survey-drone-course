import copy
import os

import pytest

from conftest import DATA
from rocketlab import design, faults

EXAMPLE = os.path.join(DATA, "example_rocket.json")


def test_example_sheet_values_quoted_in_the_lessons():
    r = design.evaluate(design.load(EXAMPLE))
    assert r["dry_mass_g"] == 40 and r["liftoff_mass_g"] == pytest.approx(55.6)
    assert r["cg_loaded_mm"] == pytest.approx(198.2, abs=0.1)
    assert r["cp_mm"] == pytest.approx(244.3, abs=0.1)
    assert r["margin_loaded_cal"] == pytest.approx(1.84, abs=0.01)
    assert r["margin_burnout_cal"] > r["margin_loaded_cal"]  # propellant leaves the tail
    assert r["apogee_m"] == pytest.approx(170, abs=1)
    assert r["descent_rate_ms"] == pytest.approx(3.8, abs=0.1)
    assert r["drift_m"] == pytest.approx(177, abs=3)
    assert r["best_delay_s"] == 4


def test_example_fails_only_the_blank_it_leaves_for_the_learner():
    r = design.evaluate(design.load(EXAMPLE))
    assert [c for c, _ in design.findings(r)] == ["max-liftoff-missing"]


def test_filled_in_maximum_liftoff_weight_is_checked():
    d = design.load(EXAMPLE)
    d["motor"]["maker_max_liftoff_g"] = 500
    assert design.findings(design.evaluate(d)) == []
    d["motor"]["maker_max_liftoff_g"] = 50
    assert [c for c, _ in design.findings(design.evaluate(d))] == ["too-heavy-for-motor"]


def test_weighed_motor_mass_replaces_the_file_value():
    d = design.load(EXAMPLE)
    d["motor"]["weighed_mass_g"] = 18.5
    r = design.evaluate(d)
    assert r["liftoff_mass_g"] == pytest.approx(58.5)
    assert r["cg_loaded_mm"] > 198.2


def test_small_field_trips_the_drift_check():
    d = design.load(EXAMPLE)
    d["field_shortest_side_m"] = 150
    assert "drift" in [c for c, _ in design.findings(design.evaluate(d))]


def test_class_1_limit():
    d = design.load(EXAMPLE)
    d["masses"].append({"item": "lead", "mass_g": 1600, "cg_from_nose_mm": 50})
    assert "class-1" in [c for c, _ in design.findings(design.evaluate(d))]


@pytest.mark.parametrize("n", sorted(faults.KEY))
def test_each_review_design_trips_its_planted_fault(n):
    r = design.evaluate(design.load(os.path.join(DATA, "faulty", "design-%d.json" % n)))
    found = [c for c, _ in design.findings(r) if c != "max-liftoff-missing"]
    planted = faults.KEY[n][0]
    if planted is None:
        assert found == []
    else:
        assert planted in found


def test_single_fault_designs_trip_nothing_else():
    for n in (1, 3, 4):
        r = design.evaluate(design.load(os.path.join(DATA, "faulty", "design-%d.json" % n)))
        found = [c for c, _ in design.findings(r) if c != "max-liftoff-missing"]
        assert found == [faults.KEY[n][0]]


def test_sheet_is_text_with_no_long_dashes():
    text = "\n".join(design.sheet(design.evaluate(design.load(EXAMPLE))))
    assert "peak altitude" in text and "\u2014" not in text and "\u2013" not in text
