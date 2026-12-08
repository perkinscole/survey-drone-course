import math

import pytest

from orbitlab import drag, energy, kinematics


def test_energy_gives_the_same_speed_as_tracking_the_fall():
    v_energy = energy.speed_from_drop(2.0, 9.81)
    v_motion = kinematics.velocity(0, 9.81, kinematics.fall_time(2.0, 9.81))
    assert v_energy == pytest.approx(v_motion)
    assert v_energy == pytest.approx(6.26, abs=0.01)


def test_kinetic_energy_goes_as_speed_squared():
    assert energy.kinetic_energy(2, 3) == pytest.approx(9.0)
    assert energy.kinetic_energy(2, 6) == pytest.approx(4 * energy.kinetic_energy(2, 3))


def test_potential_becomes_kinetic():
    m, h = 0.058, 1.0
    assert energy.kinetic_energy(m, energy.speed_from_drop(h, 9.81)) == pytest.approx(energy.potential_energy(m, 9.81, h))


def test_height_from_speed_undoes_speed_from_drop():
    assert energy.height_from_speed(energy.speed_from_drop(3.3, 9.81), 9.81) == pytest.approx(3.3)


def test_work_power_momentum_impulse():
    assert energy.work(10, 2) == 20
    assert energy.power(20, 4) == 5
    assert energy.momentum(2, -3) == -6
    assert energy.impulse(5, 0.8) == pytest.approx(4.0)


def test_bounce_numbers_in_lesson_2():
    b = energy.bounce(1.00, 0.55, 0.058)
    assert b["energy_kept"] == pytest.approx(0.55)
    assert b["speed_in"] == pytest.approx(4.43, abs=0.01)
    assert b["speed_out"] == pytest.approx(3.28, abs=0.01)
    assert b["restitution"] == pytest.approx(math.sqrt(0.55))
    assert b["impulse"] == pytest.approx(0.447, abs=1e-3)
    assert b["energy_lost_j"] == pytest.approx(0.256, abs=1e-3)


def test_terminal_speed_is_where_drag_equals_weight():
    m, cda = 0.0015, 0.03
    v = drag.terminal_speed(m, cda)
    assert drag.drag_force(v, cda) == pytest.approx(m * 9.81)
    assert drag.cd_area_from_terminal_speed(m, v) == pytest.approx(cda)


def test_four_times_the_mass_doubles_terminal_speed():
    assert drag.terminal_speed(0.006, 0.03) == pytest.approx(2 * drag.terminal_speed(0.0015, 0.03))


def test_stepped_fall_without_air_matches_the_formula():
    t, v = drag.fall_with_drag(1.0, 1e-12, 2.0, dt=0.0001)
    assert t == pytest.approx(kinematics.fall_time(2.0, 9.81), abs=2e-4)
    assert v == pytest.approx(6.26, abs=0.01)


def test_stepped_fall_settles_as_the_step_shrinks():
    coarse, _ = drag.fall_with_drag(0.0015, 0.0307, 2.0, dt=0.01)
    fine, _ = drag.fall_with_drag(0.0015, 0.0307, 2.0, dt=0.001)
    finer, _ = drag.fall_with_drag(0.0015, 0.0307, 2.0, dt=0.0001)
    assert abs(fine - finer) < abs(coarse - finer)
    assert fine == pytest.approx(finer, rel=1e-3)


def test_light_object_reaches_terminal_speed_within_two_meters():
    _, v = drag.fall_with_drag(0.0015, 0.0307, 2.0)
    assert v == pytest.approx(drag.terminal_speed(0.0015, 0.0307), rel=1e-3)


def test_fit_recovers_the_drag_it_was_given():
    t, _ = drag.fall_with_drag(0.0015, 0.0307, 2.0)
    assert drag.fit_cd_area(0.0015, 2.0, t) == pytest.approx(0.0307, rel=1e-3)


def test_fit_rejects_a_time_faster_than_no_air():
    with pytest.raises(ValueError):
        drag.fit_cd_area(0.0015, 2.0, 0.5)


def test_four_filters_fall_less_than_twice_as_fast_over_two_meters():
    # the lesson's prediction: the stack needs distance to reach its higher terminal speed
    t1, _ = drag.fall_with_drag(0.0015, 0.0307, 2.0)
    t4, _ = drag.fall_with_drag(0.0060, 0.0307, 2.0)
    assert 1.6 < t1 / t4 < 2.0


def test_air_barely_changes_a_tennis_ball_over_two_meters():
    t, _ = drag.fall_with_drag(0.058, 0.0018, 2.0)
    assert (t / kinematics.fall_time(2.0, 9.81) - 1) < 0.01
