"""Checks on what you write in orbitlab/my_work.py. Run with LEARNER=1."""
import math
import os

import pytest

from orbitlab import drag, integrator, my_work, orbits, rocket, transfers
from orbitlab.constants import AU, MARS_ORBIT_AU, MU_EARTH, MU_SUN, R_EARTH

pytestmark = pytest.mark.skipif(os.environ.get("LEARNER") != "1", reason="learner exercises: run with LEARNER=1")


def test_lesson_1_g_function_is_right():
    assert my_work.my_g_from_pendulum(1.0, 20, 40.12) == pytest.approx(9.81, abs=0.01)
    assert my_work.my_g_from_pendulum(0.25, 10, 10.03) == pytest.approx(9.81, abs=0.01)


def test_lesson_1_measurement_is_entered_and_within_2_percent():
    w = my_work
    for value in (w.PENDULUM_LENGTH_M, w.PENDULUM_LENGTH_ERROR_M, w.PENDULUM_SWINGS, w.PENDULUM_TIME_S, w.PENDULUM_TIME_ERROR_S):
        assert value is not None and value > 0
    assert 0.3 <= w.PENDULUM_LENGTH_M <= 2.5
    assert w.PENDULUM_SWINGS >= 10
    g = w.my_g_from_pendulum(w.PENDULUM_LENGTH_M, w.PENDULUM_SWINGS, w.PENDULUM_TIME_S)
    assert 9.61 <= g <= 10.01, "g = %.2f is more than 2 percent from 9.81. Find the cause before you move on" % g


def test_lesson_2_fall_step_settles_at_terminal_speed():
    g, k = 9.81, 1.2 * 0.0307 / (2 * 0.0015)
    v = y = 0.0
    for _ in range(20000):
        v, y = my_work.my_fall_step(v, y, 0.001, g, k)
    assert v == pytest.approx(math.sqrt(g / k), rel=1e-3)
    assert y > 0


def test_lesson_2_fall_step_matches_the_library_over_two_meters():
    g, k = 9.81, 1.2 * 0.0307 / (2 * 0.0015)
    v = y = t = 0.0
    while y < 2.0:
        v, y = my_work.my_fall_step(v, y, 0.001, g, k)
        t += 0.001
    expected, _ = drag.fall_with_drag(0.0015, 0.0307, 2.0)
    assert t == pytest.approx(expected, rel=0.01)


def test_session_a_euler_step_drifts_the_way_euler_does():
    r0 = R_EARTH + 400e3
    rep = integrator.orbit_report(MU_EARTH, r0, 10.0, 10, my_work.my_euler_step)
    assert rep["energy_drift"] == pytest.approx(0.425, abs=0.01)


def test_session_a_better_step_holds_energy_within_a_hundredth_of_a_percent():
    r0 = R_EARTH + 400e3
    rep = integrator.orbit_report(MU_EARTH, r0, 10.0, 10, my_work.my_better_step)
    assert abs(rep["energy_drift"]) < 1e-4
    assert rep["period_s"] == pytest.approx(orbits.period(MU_EARTH, r0), rel=5e-3)


def test_lesson_3_periods_within_1_percent_of_published():
    # published: station about 92 to 93 min, GPS 12 hours, geostationary one sidereal day
    assert my_work.my_period_minutes(420) == pytest.approx(92.97, rel=0.01)
    assert my_work.my_period_minutes(20200) == pytest.approx(12 * 60, rel=0.01)
    assert my_work.my_period_minutes(35786) == pytest.approx(1436.07, rel=0.01)


def test_lesson_3_altitude_from_mean_motion():
    assert my_work.my_altitude_from_mean_motion(15.72125391) == pytest.approx(353, abs=3)
    assert my_work.my_altitude_from_mean_motion(1.00273791) == pytest.approx(35786, abs=20)


def test_lesson_4_hohmann_two_cases():
    dv1, dv2, t = my_work.my_hohmann(MU_EARTH, R_EARTH + 400e3, R_EARTH + 35786e3)
    ref = transfers.hohmann(MU_EARTH, R_EARTH + 400e3, R_EARTH + 35786e3)
    assert dv1 == pytest.approx(ref["dv1"], rel=1e-6) and dv2 == pytest.approx(ref["dv2"], rel=1e-6)
    assert t / 3600 == pytest.approx(5.29, abs=0.01)
    dv1, dv2, t = my_work.my_hohmann(MU_SUN, AU, MARS_ORBIT_AU * AU)
    assert dv1 == pytest.approx(2945, abs=2) and dv2 == pytest.approx(2649, abs=2)
    assert t / 86400 == pytest.approx(259, abs=1)


def test_lesson_4_propellant_fraction():
    assert my_work.my_propellant_fraction(3854, 3000) == pytest.approx(rocket.propellant_fraction(3854, 3000))
    assert my_work.my_propellant_fraction(3000, 3000) == pytest.approx(0.632, abs=1e-3)
    assert my_work.my_propellant_fraction(0, 3000) == 0
