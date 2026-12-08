"""Checks on your capstone code in exercises/ and your record in rocketlab/my_capstone.py. Run with LEARNER=1."""
import os

import pytest

from conftest import DATA
from rocketlab import cluster, motor_out, motors, my_capstone, progression, stackdesign, staging

pytestmark = pytest.mark.skipif(os.environ.get("LEARNER") != "1", reason="learner exercises: run with LEARNER=1")


def test_capstone_1_staging_rocket_equation_matches_the_reference():
    from exercises import my_staging
    assert my_staging.delta_v(83.3, 85.0, 79.4) == pytest.approx(staging.delta_v(83.3, 85.0, 79.4), rel=1e-6)
    rows = [(78.8, 85.0, 79.4), (71.7, 56.4, 53.1)]
    assert my_staging.stack_delta_v(rows) == pytest.approx(sum(staging.delta_v(*r) for r in rows), rel=1e-6)


def test_capstone_1_staging_simulator_matches_the_reference():
    from exercises import my_staging
    b6, a8, c6 = motors.load("B6"), motors.load("A8"), motors.load("C6")
    cases = [
        [{"motor": b6, "carried_kg": 0.013 + 0.040 + a8.total_kg, "diameter_mm": 25, "cd": 0.7},
         {"motor": a8, "carried_kg": 0.040, "diameter_mm": 25, "cd": 0.6}],
        [{"motor": cluster.Cluster([c6] * 3), "carried_kg": 0.064 + 0.097 + c6.total_kg, "diameter_mm": 66, "cd": 0.8},
         {"motor": c6, "carried_kg": 0.097, "diameter_mm": 42, "cd": 0.65}],
        [{"motor": b6, "carried_kg": 0.010 + 0.010 + 0.035 + 2 * b6.total_kg, "diameter_mm": 25, "cd": 0.0},
         {"motor": b6, "carried_kg": 0.010 + 0.035 + b6.total_kg, "diameter_mm": 25, "cd": 0.0},
         {"motor": b6, "carried_kg": 0.035, "diameter_mm": 25, "cd": 0.0}],
    ]
    for phases in cases:
        ref = staging.fly_phases(phases)
        mine = my_staging.fly_stack(phases)
        assert mine["apogee_m"] == pytest.approx(ref["apogee_m"], rel=0.01)
        assert len(mine["burnout_speeds_ms"]) == len(phases)
        for a, b in zip(mine["burnout_speeds_ms"], ref["burnout_speeds_ms"]):
            assert a == pytest.approx(b, rel=0.01)


def test_capstone_2_ignition_odds_match_the_reference():
    from exercises import my_ignition
    for p, n in ((0.98, 3), (0.95, 7), (0.999, 10), (1.0, 4)):
        assert my_ignition.all_light(p, n) == pytest.approx(cluster.p_all_light(p, n), rel=1e-9)
        assert my_ignition.exactly_one_fails(p, n) == pytest.approx(cluster.p_exactly_k_fail(p, n, 1), rel=1e-9, abs=1e-12)
    assert my_ignition.p_needed(0.95, 7) == pytest.approx(cluster.p_needed_per_motor(0.95, 7), rel=1e-9)


def test_capstone_2_cluster_sums_and_moment_match_the_reference():
    from exercises import my_cluster
    c6, b6 = motors.load("C6"), motors.load("B6")
    ml, lit = [c6, c6, b6], [True, False, True]
    ref = cluster.Cluster(ml, lit)
    for t in (0.1, 0.5, 1.5):
        assert my_cluster.summed_thrust_n(ml, lit, t) == pytest.approx(ref.thrust_n(t), rel=1e-9)
    assert my_cluster.summed_impulse_ns(ml, lit) == pytest.approx(ref.total_impulse_ns, rel=1e-6)
    assert my_cluster.moment_nm(5.05, 12.1) == pytest.approx(cluster.offset_moment_nm(5.05, 12.1), rel=1e-9)
    for args in ((5.05, 12.1, 15, 16.61, 50, 93.7), (4.74, 21.0, 22.0, 30.0, 66, 80.0)):
        assert my_cluster.trim_angle_deg(*args) == pytest.approx(motor_out.trim_angle_deg(*args), rel=1e-6)


def test_capstone_3_trade_study_is_written_and_the_chosen_design_passes():
    assert my_capstone.MENTOR_NAME, "name the club member who agreed to mentor the capstone"
    assert my_capstone.TRADE_STUDY_FILE and os.path.isfile(my_capstone.TRADE_STUDY_FILE)
    d = staging.load(my_capstone.CHOSEN_STACK_FILE)
    r = stackdesign.evaluate(d)
    assert stackdesign.findings(r) == [], "run tools/stack_sheet.py on your chosen design"
    assert 8 <= sum(r["counts"]) <= 11 and len(r["counts"]) in (2, 3)


def test_capstone_4_every_gate_is_closed_in_order():
    rows = progression.status(my_capstone.FLIGHTS)
    assert [r[4] for r in rows] == ["closed"] * 5, "python3 tools/progression.py shows which gate is open"
