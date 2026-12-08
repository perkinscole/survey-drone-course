import copy
import os

import pytest

from conftest import DATA
from rocketlab import progression, stackdesign, staging

STACKS = os.path.join(DATA, "stacks")


def load(name):
    return staging.load(os.path.join(STACKS, name))


def filled(d, per_motor_max_g=10000.0, propellant_g=None):
    """Fill in the blanks the example files leave for the learner, with stand-in numbers.

    The stand-ins are not maker's data. The real numbers come off the package.
    """
    d = copy.deepcopy(d)
    for s in d["stages"]:
        s["motors"]["maker_max_liftoff_g"] = per_motor_max_g
        s["motors"]["propellant_g_from_package"] = 1.0 if propellant_g is None else propellant_g
    return d


def ids(d):
    return [c for c, _ in stackdesign.findings(stackdesign.evaluate(d))]


def test_examples_fail_only_the_blanks_they_leave_for_the_learner():
    for name in ("example-two-stage.json", "example-cluster-3.json", "example-pathfinder.json", "ten-a-7-3.json"):
        found = set(ids(load(name)))
        assert found == {"propellant-unread", "max-liftoff-missing"}, name
        assert ids(filled(load(name))) == [], name


def test_the_four_candidates_fail_for_the_reasons_capstone_3_gives():
    assert ids(filled(load("ten-a-7-3.json"))) == []
    assert ids(filled(load("ten-b-8-1-1.json"))) == ["dropped-hard", "descent-fast", "drift"]
    assert ids(filled(load("ten-c-5-3-1.json"))) == ["drift"]
    assert ids(filled(load("ten-d-6-3-1.json"))) == ["staging-plan", "drift"]
    # With a stand-in maximum liftoff weight of 113 g a motor, the single motor stages of B, C and D are overloaded.
    for name, n in (("ten-a-7-3.json", 0), ("ten-b-8-1-1.json", 2), ("ten-c-5-3-1.json", 1), ("ten-d-6-3-1.json", 1)):
        assert ids(filled(load(name), per_motor_max_g=113.0)).count("too-heavy-for-motors") == n, name


def test_candidate_a_sheet_numbers_quoted_in_capstone_3():
    r = stackdesign.evaluate(load("ten-a-7-3.json"))
    f = r["flight"]
    assert r["counts"] == [7, 3] and f["liftoff_mass_g"] == pytest.approx(488.5, abs=0.5)
    assert r["propellant_file_g"] == pytest.approx(92.4) and r["installed_impulse_ns"] == pytest.approx(74.7, abs=0.1)
    assert r["site"][1] == 1000
    full, upper = r["configurations"]
    assert full["margin_ignition_cal"] == pytest.approx(1.19, abs=0.02) and upper["margin_ignition_cal"] == pytest.approx(1.88, abs=0.02)
    assert r["total_delta_v_ms"] == pytest.approx(195, abs=2) and r["single_stage_delta_v_ms"] == pytest.approx(170, abs=2)
    assert f["apogee_m"] == pytest.approx(315, abs=3) and f["rod_exit_speed_ms"] == pytest.approx(22.3, abs=0.3)
    assert f["stages"][0]["peak_accel_g"] == pytest.approx(19.9, abs=0.5)
    assert f["stages"][0]["joint_load_n"] == pytest.approx(49, abs=3)
    assert f["stages"][0]["peak_thrust_n"] == pytest.approx(7 * 14.09)
    assert abs(r["one_out"]["tilt_at_burnout_deg"]) == pytest.approx(8, abs=1.5)
    assert r["ballistic"][0]["impact_energy_j"] == pytest.approx(164, abs=5)
    assert r["drift_m"] == pytest.approx(267, abs=5)


def test_staging_plan_motor_by_motor():
    d = load("ten-a-7-3.json")
    plan = stackdesign.staging_plan(d["stages"][0], d["stages"][1])
    assert sorted(plan["lit_by"]) == [0, 1, 4] and plan["wrong_type"] == [] and plan["open_boosters"] == []
    assert plan["recovery"] == [2, 3, 5, 6]
    d["stages"][0]["motors"]["codes"][1] = "C6-3"          # a delay motor under an upper stage motor
    assert "staging-plan" in ids(filled(d))
    d = load("ten-a-7-3.json")
    d["stages"][0]["motors"]["codes"][2] = "C6-0"          # a booster motor with nothing above it
    assert "open-booster" in ids(filled(d))
    d = load("ten-d-6-3-1.json")
    d["stages"][2]["staging_approved_by"] = "a named mentor"
    assert "staging-plan" not in ids(filled(d))


def test_checks_trip_when_the_design_is_broken():
    d = filled(load("example-pathfinder.json"))
    e = copy.deepcopy(d)
    e["stages"][0]["fins"]["span_mm"] = 40
    assert "stability" in ids(e)
    e = copy.deepcopy(d)
    e["stages"][0]["motors"]["codes"] = ["C6-0", "C6-0", "C6-0"]
    found = ids(e)
    assert "booster-no-deploy" in found and "open-booster" in found
    e = copy.deepcopy(d)
    e["stages"][1]["motors"]["codes"] = ["C6-0"]
    assert "no-ejection" in ids(e)
    e = copy.deepcopy(d)
    e["stages"][1]["motors"]["codes"] = ["C6-3"]
    assert "ejection-speed" in ids(e)
    e = copy.deepcopy(d)
    e["rod_length_m"] = 0.3
    assert "slow-off-rod" in ids(e)
    e = copy.deepcopy(d)
    e["field_shortest_side_m"] = 200
    assert {"site-too-small", "drift"} <= set(ids(e))
    e = copy.deepcopy(d)
    e["stages"][1]["masses"].append({"item": "lead", "mass_g": 1400, "cg_from_nose_mm": 50})
    assert "not-a-model-rocket" in ids(e)
    e = filled(load("example-pathfinder.json"), per_motor_max_g=50)
    assert ids(e).count("too-heavy-for-motors") == 2


def test_propellant_from_the_package_is_what_counts():
    d = load("ten-b-8-1-1.json")
    r = stackdesign.evaluate(filled(d, propellant_g=12.48))
    assert r["propellant_file_g"] == pytest.approx(108.0) and r["propellant_counted_g"] == pytest.approx(124.8)
    assert r["is_model_rocket"]
    r = stackdesign.evaluate(filled(d, propellant_g=12.6))
    assert not r["is_model_rocket"] and "125 g" in r["over_limits"][0]


def test_short_rod_makes_the_motor_out_case_worse():
    d = filled(load("example-pathfinder.json"))
    long = stackdesign.evaluate(d)["one_out"]
    d["rod_length_m"] = 0.9
    short = stackdesign.evaluate(d)
    assert abs(short["one_out"]["tilt_at_burnout_deg"]) > abs(long["tilt_at_burnout_deg"])
    assert "motor-out-tilt" in [c for c, _ in stackdesign.findings(short)]


def test_sheet_is_text_with_no_long_dashes():
    for name in os.listdir(STACKS):
        text = "\n".join(stackdesign.sheet(stackdesign.evaluate(load(name))))
        assert "peak altitude" in text and "\u2014" not in text and "\u2013" not in text


def test_progression_gates_open_in_order():
    good = {"rso_approved": True, "all_pieces_recovered": True, "predicted_m": 200, "measured_m": 180,
            "pad_motors": 1, "lit_first_press": 1, "staged_motors": 1, "staged_lit": 1}
    empty = {n: [] for n in progression.GATES}
    assert [r[4] for r in progression.status(empty)] == ["open", "locked", "locked", "locked", "locked"]
    fl = dict(empty)
    fl.update({1: [good], 2: [good]})
    assert [r[4] for r in progression.status(fl)] == ["closed", "open", "locked", "locked", "locked"]
    fl[2] = [good, dict(good, staged_lit=0)]                       # a staging failure does not close a gate
    assert progression.status(fl)[1][4] == "open"
    fl[2].append(good)
    fl[3] = [dict(good, pad_motors=3, lit_first_press=3, staged_motors=0, staged_lit=0)] * 2
    assert [r[4] for r in progression.status(fl)] == ["closed", "closed", "closed", "open", "locked"]
    fl[1] = []                                                      # nothing later counts if an earlier gate is open
    assert [r[4] for r in progression.status(fl)][1:] == ["locked"] * 4
    fl[1] = [good]
    pad, pad_fail, stg, stg_fail = progression.ignition_record(fl)
    assert (pad, pad_fail, stg, stg_fail) == (10, 0, 4, 1)
    assert progression.planning_reliability(10, 0) == pytest.approx(0.741, abs=0.001)
    assert progression.planning_reliability(0, 0) is None
