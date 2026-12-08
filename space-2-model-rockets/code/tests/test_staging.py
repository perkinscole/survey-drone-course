import math
import os

import pytest

from conftest import DATA
from rocketlab import G0, cluster, motors, sim, staging
from test_sim import box_motor

STACKS = os.path.join(DATA, "stacks")
T2 = os.path.join(STACKS, "example-two-stage.json")


def one_stage(motor_file="Estes_B6.eng", code="B6-4"):
    """The module's example rocket written as a one stage stack."""
    d = staging.load(T2)
    upper = d["stages"][1]
    upper["motors"]["file"], upper["motors"]["codes"] = motor_file, [code]
    upper["recovery"]["diameter_mm"] = 300
    d["stages"] = [upper]
    return d


def test_one_stage_stack_matches_the_single_stage_simulator_and_design_sheet():
    d = one_stage()
    r = staging.simulate_stack(d)
    ref = sim.simulate(motors.load("B6"), 0.040, 25, 0.6, delay_s=4)
    assert r["apogee_m"] == pytest.approx(ref["apogee_m"], rel=0.002)
    assert r["apogee_m"] == pytest.approx(170, abs=1)
    assert r["rod_exit_speed_ms"] == pytest.approx(ref["rod_exit_speed_ms"], rel=0.01)
    assert r["ejection_speed_ms"] == pytest.approx(ref["ejection_speed_ms"], abs=0.3)
    cfg = staging.configurations(d)[0]
    assert cfg["cg_ignition_mm"] == pytest.approx(198.2, abs=0.1)     # the same numbers as Lesson 3
    assert cfg["cp_mm"] == pytest.approx(244.3, abs=0.1)
    assert cfg["margin_ignition_cal"] == pytest.approx(1.84, abs=0.01)


def test_two_stage_example_numbers_quoted_in_capstone_1():
    d = staging.load(T2)
    full, upper = staging.configurations(d)
    assert full["mass_ignition_g"] == pytest.approx(85.0, abs=0.1)
    assert full["cg_ignition_mm"] == pytest.approx(247.1, abs=0.2) and full["cp_mm"] == pytest.approx(294.5, abs=0.2)
    assert full["margin_ignition_cal"] == pytest.approx(1.89, abs=0.02)
    assert upper["cg_ignition_mm"] == pytest.approx(199.2, abs=0.2) and upper["cp_mm"] == pytest.approx(244.3, abs=0.2)
    assert upper["margin_ignition_cal"] == pytest.approx(1.80, abs=0.02)
    # Separation moves both points forward by about 50 mm.
    assert full["cp_mm"] - upper["cp_mm"] == pytest.approx(50, abs=1)
    r = staging.simulate_stack(d)
    b, u = r["stages"]
    assert b["burnout_speed_ms"] == pytest.approx(43, abs=1) and b["burnout_height_m"] == pytest.approx(21, abs=1)
    assert u["ignition_time_s"] == pytest.approx(0.86, abs=0.01)
    assert r["apogee_m"] == pytest.approx(208, abs=2)
    assert r["coast_time_s"] == pytest.approx(5.0, abs=0.1)
    assert abs(r["ejection_speed_ms"]) < 2
    assert b["dropped"]["recovery"] == "tumble" and b["dropped"]["mass_g"] == pytest.approx(23, abs=0.5)
    assert b["dropped"]["impact_speed_ms"] == pytest.approx(8.3, abs=0.2)
    assert b["dropped"]["impact_energy_j"] == pytest.approx(0.8, abs=0.05)
    assert r["descent_rate_ms"] == pytest.approx(4.7, abs=0.1)


def test_rocket_equation_stage_by_stage():
    d = staging.load(T2)
    rows = staging.stage_table(d)
    assert [round(r["mass_ratio"], 3) for r in rows] == [1.071, 1.062]
    assert rows[0]["delta_v_ms"] == pytest.approx(53, abs=1) and rows[1]["delta_v_ms"] == pytest.approx(42, abs=1)
    total = sum(r["delta_v_ms"] for r in rows)
    single = staging.single_stage_delta_v(d)
    assert total == pytest.approx(95, abs=1) and single == pytest.approx(83, abs=1)
    assert total > single                                    # dropping the dead booster always helps the ideal sum
    assert staging.delta_v(80, 100, 100) == 0
    assert staging.delta_v(80, 200, 100) == pytest.approx(80 * G0 * math.log(2))
    with pytest.raises(ValueError):
        staging.delta_v(80, 90, 100)


def test_staged_flight_against_hand_formulas_with_no_drag():
    b1, b2 = box_motor(thrust=10.0, burn=1.0, total=0.02), box_motor(thrust=4.0, burn=1.0, total=0.02)
    phases = [{"motor": b1, "carried_kg": 0.18, "diameter_mm": 25, "cd": 0.0},
              {"motor": b2, "carried_kg": 0.08, "diameter_mm": 25, "cd": 0.0}]
    a1, a2 = 10.0 / 0.2 - G0, 4.0 / 0.1 - G0
    v1, h1 = a1, 0.5 * a1
    v2, h2 = v1 + a2, h1 + v1 + 0.5 * a2
    r = staging.fly_phases(phases, dt=0.0005)
    assert r["burnout_speeds_ms"][0] == pytest.approx(v1, rel=0.003)
    assert r["burnout_speeds_ms"][1] == pytest.approx(v2, rel=0.003)
    assert r["apogee_m"] == pytest.approx(h2 + v2 ** 2 / (2 * G0), rel=0.005)


def test_fly_phases_agrees_with_simulate_stack():
    d = staging.load(T2)
    b, u = (staging.stage_cluster(s) for s in d["stages"])
    dry_b, dry_u = (staging.stage_dry_g(s) / 1000 for s in d["stages"])
    phases = [{"motor": b, "carried_kg": dry_b + dry_u + u.mass_kg(0), "diameter_mm": 25, "cd": 0.7},
              {"motor": u, "carried_kg": dry_u, "diameter_mm": 25, "cd": 0.6}]
    assert staging.fly_phases(phases)["apogee_m"] == pytest.approx(staging.simulate_stack(d)["apogee_m"], rel=0.003)


def test_an_upper_stage_that_does_not_light_comes_down_with_no_recovery():
    d = staging.load(T2)
    r = staging.simulate_stack(d, fails_to_light=1)
    b = r["ballistic"]
    assert b["from_stage"] == "upper stage" and b["mass_g"] == pytest.approx(56.4, abs=0.2)
    assert b["impact_speed_ms"] == pytest.approx(37, abs=1) and b["impact_energy_j"] == pytest.approx(39, abs=2)
    assert b["peak_m"] < staging.simulate_stack(d)["apogee_m"]
    with pytest.raises(ValueError):
        staging.simulate_stack(d, fails_to_light=0)


def test_motor_out_on_the_pad_lowers_everything():
    d = staging.load(os.path.join(STACKS, "example-cluster-3.json"))
    good, bad = staging.simulate_stack(d), staging.simulate_stack(d, out={0: [0]})
    assert good["apogee_m"] == pytest.approx(139, abs=1) and bad["apogee_m"] == pytest.approx(83, abs=1)
    assert bad["rod_exit_speed_ms"] < good["rod_exit_speed_ms"]
    assert bad["stages"][0]["motors_lit"] == 2
    dead = staging.simulate_stack(d, out={0: [0, 1, 2]})
    assert dead["never_left_pad"]


def test_transition_term():
    cn, x = staging.transition_term(400, 30, 42, 66, 42)
    assert cn == pytest.approx(2 * ((66 / 42) ** 2 - 1)) and 410 < x < 420
    assert staging.transition_term(400, 30, 66, 42, 66)[0] < 0          # a step down takes force away
    assert staging.transition_term(400, 30, 42, 42, 42)[0] == 0
    with pytest.raises(ValueError):
        staging.transition_term(400, 0, 42, 66, 42)


def test_fin_term_scales_with_the_reference_diameter():
    fins = {"count": 3, "root_mm": 80, "tip_mm": 40, "span_mm": 65, "sweep_mm": 45, "le_from_nose_mm": 440}
    same, _ = staging.fin_term_ref(fins, 42, 42)
    wide, _ = staging.fin_term_ref(fins, 66, 42)
    assert wide > same * 0.5 and staging.fin_term_ref(fins, 66, 66)[0] < wide


def test_every_example_stack_loads_and_flies():
    for name in sorted(os.listdir(STACKS)):
        d = staging.load(os.path.join(STACKS, name))
        assert "not a design to build" in d["note"]
        r = staging.simulate_stack(d, dt=0.002)
        assert r["apogee_m"] > 100 and r["ejection_before_impact"], name
        assert len(staging.configurations(d)) == len(d["stages"])
        assert r["propellant_g"] <= 125 and r["installed_impulse_ns"] <= 320 and r["liftoff_mass_g"] <= 1500


def test_dropped_stage_fall_reaches_the_steady_rate():
    f = staging.fall(200.0, 0.0, 0.0, 0.1, 0.001, 0.8 * 0.0707, 0.0)
    assert f["impact_speed_ms"] == pytest.approx(staging.descent_rate_ms(0.1, 0.001 + 0.8 * 0.0707), rel=0.01)
    late = staging.fall(200.0, 0.0, 0.0, 0.1, 0.001, 0.8 * 0.0707, 3.0)
    assert late["deploy_speed_ms"] < -20 and late["impact_time_s"] < f["impact_time_s"]
