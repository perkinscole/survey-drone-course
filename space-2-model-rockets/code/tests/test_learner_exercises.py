"""Checks on your own code in exercises/ and your numbers in rocketlab/my_rocket.py. Run with LEARNER=1."""
import os

import pytest

from rocketlab import motors, my_rocket, recovery, sim, stability

pytestmark = pytest.mark.skipif(os.environ.get("LEARNER") != "1", reason="learner exercises: run with LEARNER=1")


def test_lesson_1_impulse_matches_the_reference():
    from exercises import my_impulse
    for name in ("A8", "B6", "C6"):
        m = motors.load(name)
        assert my_impulse.total_impulse_ns(m.points) == pytest.approx(m.total_impulse_ns, abs=0.01)


def test_lesson_1_kit_numbers_are_measured():
    assert my_rocket.KIT_NAME
    assert 10 <= my_rocket.KIT_MASS_NO_MOTOR_G <= 500
    assert 100 <= my_rocket.KIT_LENGTH_MM <= 1500
    assert 10 <= my_rocket.KIT_DIAMETER_MM <= 100
    assert 0 < my_rocket.KIT_CG_NO_MOTOR_MM < my_rocket.KIT_CG_LOADED_MM < my_rocket.KIT_LENGTH_MM
    assert my_rocket.KIT_MOTORS_ALLOWED
    for code in my_rocket.KIT_MOTORS_ALLOWED:
        motors.parse_code(code)
        assert code in my_rocket.MAKER_MAX_LIFTOFF_G, "read the maximum liftoff weight for %s off the maker's chart" % code


def test_lesson_2_barrowman_matches_the_reference():
    from exercises import my_barrowman
    cases = [("ogive", 70, 25, 3, 50, 30, 40, 25, 250), ("cone", 90, 40, 4, 60, 60, 50, 0, 400),
             ("parabola", 60, 18, 3, 40, 0, 35, 40, 200)]
    for nose, nl, dia, n, root, tip, span, sweep, le in cases:
        fins = dict(count=n, root=root, tip=tip, span=span, sweep=sweep, le_from_nose=le)
        cn, x = stability.fin_term(body_diameter=dia, **fins)
        assert my_barrowman.fin_normal_force(n, root, tip, span, sweep, dia) == pytest.approx(cn, rel=1e-6)
        assert my_barrowman.fin_cp_position(root, tip, sweep, le) == pytest.approx(x, rel=1e-6)
        want, _ = stability.barrowman_cp(nose, nl, dia, fins)
        assert my_barrowman.center_of_pressure(nose, nl, dia, n, root, tip, span, sweep, le) == pytest.approx(want, abs=0.5)


def test_lesson_2_kit_is_stable_by_your_own_numbers():
    fins = dict(count=my_rocket.KIT_FIN_COUNT, root=my_rocket.KIT_FIN_ROOT_MM, tip=my_rocket.KIT_FIN_TIP_MM,
                span=my_rocket.KIT_FIN_SPAN_MM, sweep=my_rocket.KIT_FIN_SWEEP_MM,
                le_from_nose=my_rocket.KIT_FIN_LE_FROM_NOSE_MM)
    cp, _ = stability.barrowman_cp(my_rocket.KIT_NOSE_SHAPE, my_rocket.KIT_NOSE_LENGTH_MM, my_rocket.KIT_DIAMETER_MM, fins)
    margin = stability.margin_calibers(my_rocket.KIT_CG_LOADED_MM, cp, my_rocket.KIT_DIAMETER_MM)
    assert margin >= 1.0, "margin %.2f: re-measure before you fly" % margin


def test_session_a_sim_matches_the_reference():
    from exercises import my_sim
    for name, mass, cd in (("A8", 0.040, 0.6), ("B6", 0.040, 0.6), ("C6", 0.060, 0.75), ("B6", 0.050, 0.0)):
        m = motors.load(name)
        ref = sim.simulate(m, mass, 25, cd)
        mine = my_sim.fly(m, mass, 25, cd)
        assert mine["apogee_m"] == pytest.approx(ref["apogee_m"], rel=0.01)
        assert mine["burnout_speed_ms"] == pytest.approx(ref["burnout_speed_ms"], rel=0.01)
        assert mine["apogee_time_s"] == pytest.approx(ref["apogee_time_s"], abs=0.05)


def test_session_a_flights_are_recorded():
    assert my_rocket.ROD_LENGTH_M and 0.5 <= my_rocket.ROD_LENGTH_M <= 2.0
    assert len(my_rocket.FLIGHTS) >= 2
    for f in my_rocket.FLIGHTS:
        assert f["predicted_m"] > 0 and (f.get("altimeter_m") or f.get("tracked_m"))
    assert 0.2 <= my_rocket.KIT_CD_FITTED <= 1.5


def test_lesson_3_recovery_matches_the_reference():
    from exercises import my_recovery
    for mass, dia in ((0.050, 300), (0.090, 450), (0.030, 200)):
        want = recovery.descent_rate_ms(mass, recovery.canopy_area_m2(dia))
        assert my_recovery.descent_rate_ms(mass, dia) == pytest.approx(want, rel=1e-6)
        assert my_recovery.diameter_for_rate_mm(mass, want) == pytest.approx(dia, rel=1e-6)
