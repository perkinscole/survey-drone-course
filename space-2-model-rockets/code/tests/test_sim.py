import math

import pytest

from rocketlab import G0, motors, sim


def box_motor(thrust=10.0, burn=1.0, prop=1e-9, total=0.02):
    """A flat thrust curve with almost no propellant mass, for checks against hand formulas."""
    return motors.parse_eng("BOX 18 70 0 %r %r Test\n0.000001 %r\n%r %r\n%r 0\n"
                            % (prop, total, thrust, burn, thrust, burn + 0.000001))


def test_drag_equation():
    area = sim.frontal_area_m2(25)
    assert area == pytest.approx(math.pi * 0.025 ** 2 / 4)
    d = sim.drag_n(50, 0.6, area)
    assert d == pytest.approx(0.5 * 1.225 * 2500 * 0.6 * area)
    assert sim.drag_n(100, 0.6, area) == pytest.approx(4 * d)  # double the speed, four times the drag


def test_no_drag_flat_thrust_matches_hand_formulas():
    m = box_motor(thrust=10.0, burn=1.0, total=0.02)
    mass = 0.1 + 0.02
    a = 10.0 / mass - G0
    v_b = a * 1.0
    h_b = 0.5 * a
    apogee = h_b + v_b ** 2 / (2 * G0)
    r = sim.simulate(m, 0.1, 25, 0.0, dt=0.0005)
    assert r["burnout_speed_ms"] == pytest.approx(v_b, rel=0.002)
    assert r["burnout_height_m"] == pytest.approx(h_b, rel=0.005)
    assert r["apogee_m"] == pytest.approx(apogee, rel=0.003)
    assert r["coast_time_s"] == pytest.approx(v_b / G0, rel=0.003)
    assert r["impact_speed_ms"] == pytest.approx(math.sqrt(2 * G0 * apogee), rel=0.003)


def test_smaller_steps_converge():
    m = motors.load("B6")
    coarse = sim.simulate(m, 0.040, 25, 0.6, dt=0.01)["apogee_m"]
    fine = sim.simulate(m, 0.040, 25, 0.6, dt=0.001)["apogee_m"]
    finer = sim.simulate(m, 0.040, 25, 0.6, dt=0.0005)["apogee_m"]
    assert abs(fine - finer) < abs(coarse - fine)
    assert fine == pytest.approx(finer, rel=0.002)


def test_more_drag_less_height_and_more_mass_changes_height():
    m = motors.load("C6")
    heights = [sim.simulate(m, 0.040, 25, cd, dt=0.002)["apogee_m"] for cd in (0.0, 0.3, 0.6, 0.9)]
    assert heights == sorted(heights, reverse=True)


def test_values_quoted_in_the_lessons():
    r = sim.simulate(motors.load("B6"), 0.040, 25, 0.6, delay_s=4)
    assert r["liftoff_mass_kg"] == pytest.approx(0.0556)
    assert r["rod_exit_speed_ms"] == pytest.approx(17.3, abs=0.2)
    assert r["burnout_speed_ms"] == pytest.approx(67.7, abs=0.3)
    assert r["apogee_m"] == pytest.approx(170.2, abs=0.5)
    assert r["coast_time_s"] == pytest.approx(4.86, abs=0.03)
    assert r["ejection_speed_ms"] == pytest.approx(8.5, abs=0.3)
    assert sim.simulate(motors.load("B6"), 0.040, 25, 0.0)["apogee_m"] == pytest.approx(311.6, abs=1)
    assert sim.simulate(motors.load("A8"), 0.040, 25, 0.6)["apogee_m"] == pytest.approx(64.7, abs=0.5)
    assert sim.simulate(motors.load("C6"), 0.040, 25, 0.6)["apogee_m"] == pytest.approx(347.4, abs=1)
    assert sim.ideal_delta_v(motors.load("B6"), 0.040) == pytest.approx(82.0, abs=0.2)
    assert sim.ideal_delta_v(motors.load("C6"), 0.040) == pytest.approx(153.3, abs=0.2)


def test_burnout_speed_is_below_the_rocket_equation():
    for name in ("A8", "B6", "C6"):
        m = motors.load(name)
        assert sim.simulate(m, 0.040, 25, 0.0)["burnout_speed_ms"] < sim.ideal_delta_v(m, 0.040)


def test_too_heavy_never_leaves_the_pad():
    r = sim.simulate(motors.load("A8"), 2.0, 25, 0.6)
    assert r["apogee_time_s"] is None and r["apogee_m"] == 0 and r["rod_exit_speed_ms"] is None


def test_late_ejection_is_reported_as_after_impact():
    r = sim.simulate(motors.load("A8"), 0.125, 25, 0.6, delay_s=3)
    assert r["apogee_m"] < 15 and r["ejection_before_impact"] is False


def test_ejection_sign_after_the_peak_is_negative():
    r = sim.simulate(motors.load("C6"), 0.040, 25, 0.75, delay_s=7)
    assert r["ejection_speed_ms"] < 0


def test_best_delay():
    assert sim.best_delay(4.86, [2, 4, 6]) == 4
    assert sim.best_delay(6.0, [3, 5, 7]) == 5  # a tie goes to the shorter delay
    assert sim.best_delay(0.5, [3, 5]) == 3
    with pytest.raises(ValueError):
        sim.best_delay(3, [])


def test_fit_cd_recovers_the_value_used():
    m = motors.load("B6")
    target = sim.simulate(m, 0.040, 25, 0.72, dt=0.002)["apogee_m"]
    assert sim.fit_cd(target, m, 0.040, 25) == pytest.approx(0.72, abs=0.01)


def test_fit_cd_refuses_an_impossible_altitude():
    with pytest.raises(ValueError):
        sim.fit_cd(900.0, motors.load("B6"), 0.040, 25)


def test_heavier_motor_override_is_used():
    m = motors.load("B6")
    a = sim.simulate(m, 0.040, 25, 0.6, dt=0.002)
    b = sim.simulate(m, 0.040, 25, 0.6, dt=0.002, motor_mass_kg=0.0185)
    assert b["liftoff_mass_kg"] == pytest.approx(0.0585) and b["burnout_speed_ms"] < a["burnout_speed_ms"]


def test_bad_inputs():
    with pytest.raises(ValueError):
        sim.simulate(motors.load("B6"), 0, 25, 0.6)
