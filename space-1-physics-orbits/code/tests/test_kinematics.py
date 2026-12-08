import pytest

from orbitlab import kinematics as k


def test_velocity_and_position():
    assert k.velocity(0, 9.81, 2) == pytest.approx(19.62)
    assert k.position(0, 0, 9.81, 2) == pytest.approx(19.62)
    assert k.position(1, 3, -2, 2) == pytest.approx(3.0)


def test_two_meter_drop_takes_0_64_s():
    assert k.fall_time(2.0, 9.81) == pytest.approx(0.6386, abs=1e-4)
    assert k.g_from_drop(2.0, k.fall_time(2.0, 9.81)) == pytest.approx(9.81)


def test_one_meter_pendulum_is_close_to_two_seconds():
    assert k.pendulum_period(1.0, 9.81) == pytest.approx(2.006, abs=1e-3)
    assert k.g_from_pendulum(1.0, 2.006) == pytest.approx(9.81, abs=0.01)


def test_four_times_the_length_doubles_the_period():
    assert k.pendulum_period(4.0, 9.81) == pytest.approx(2 * k.pendulum_period(1.0, 9.81))


def test_weight_of_one_kilogram():
    assert k.weight(1.0, 9.81) == pytest.approx(9.81)


def test_local_gravity():
    assert k.local_gravity(0) == pytest.approx(9.780, abs=1e-3)
    assert k.local_gravity(90) == pytest.approx(9.832, abs=1e-3)
    assert k.local_gravity(42.3) == pytest.approx(9.804, abs=1e-3)


def test_pendulum_budget_counts_time_twice():
    b = k.pendulum_error_budget(1.0, 0.005, 40.1, 0.2, 20)
    assert b["from_length"] == pytest.approx(0.005)
    assert b["from_time"] == pytest.approx(2 * 0.2 / 40.1)
    assert b["worst_case"] == pytest.approx(0.015, abs=1e-4)
    assert b["g_low"] < 9.81 < b["g_high"]
    assert b["rss"] < b["worst_case"]


def test_more_swings_shrink_the_time_error():
    few = k.pendulum_error_budget(1.0, 0.005, 10.03, 0.2, 5)
    many = k.pendulum_error_budget(1.0, 0.005, 40.1, 0.2, 20)
    assert few["from_time"] == pytest.approx(4 * many["from_time"], rel=0.01)


def test_drop_budget_at_60_and_240_frames_per_second():
    slow = k.drop_error_budget(2.0, 0.01, 38, 2, 60)
    fast = k.drop_error_budget(2.0, 0.01, 153, 2, 240)
    assert slow["worst_case"] == pytest.approx(0.110, abs=1e-3)
    assert fast["worst_case"] == pytest.approx(0.031, abs=1e-3)
