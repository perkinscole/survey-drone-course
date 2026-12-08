import math

import pytest

from orbitlab import integrator as ig
from orbitlab import orbits
from orbitlab.constants import MU_EARTH, R_EARTH

R0 = R_EARTH + 400e3


def test_projectile_without_air_matches_the_range_formula():
    rng, t, top = ig.projectile_range(12, 40, 0.0, 0.001)
    assert rng == pytest.approx(12 ** 2 * math.sin(math.radians(80)) / 9.81, abs=0.01)
    assert top == pytest.approx((12 * math.sin(math.radians(40))) ** 2 / (2 * 9.81), abs=0.01)
    assert t == pytest.approx(2 * 12 * math.sin(math.radians(40)) / 9.81, abs=0.005)


def test_air_shortens_the_throw():
    k = 1.2 * 0.0018 / (2 * 0.058)
    with_air, _, _ = ig.projectile_range(12, 40, k)
    without, _, _ = ig.projectile_range(12, 40, 0.0)
    assert with_air == pytest.approx(12.10, abs=0.05)
    assert with_air < without


def test_euler_gains_energy_on_an_orbit():
    rep = ig.orbit_report(MU_EARTH, R0, 10.0, 10, ig.euler_step)
    assert rep["energy_drift"] > 0.3
    assert rep["r_max"] > 1.5 * R0


def test_euler_gets_better_with_a_smaller_step_but_still_drifts():
    big = ig.orbit_report(MU_EARTH, R0, 10.0, 10, ig.euler_step)["energy_drift"]
    small = ig.orbit_report(MU_EARTH, R0, 1.0, 10, ig.euler_step)["energy_drift"]
    assert 0.05 < small < big


def test_symplectic_euler_keeps_energy_bounded():
    rep = ig.orbit_report(MU_EARTH, R0, 10.0, 10, ig.symplectic_euler_step)
    assert abs(rep["worst_energy_error"]) < 5e-4
    assert rep["r_max"] - rep["r_min"] < 100e3


def test_leapfrog_holds_a_circle_and_its_period():
    rep = ig.orbit_report(MU_EARTH, R0, 10.0, 10, ig.leapfrog_step)
    assert abs(rep["worst_energy_error"]) < 1e-6
    assert rep["r_max"] - rep["r_min"] < 1e3
    assert rep["period_s"] == pytest.approx(orbits.period(MU_EARTH, R0), rel=1e-3)


def test_leapfrog_error_falls_four_times_when_the_step_halves():
    a = abs(ig.orbit_report(MU_EARTH, R0, 20.0, 3, ig.leapfrog_step, 1.1)["worst_energy_error"])
    b = abs(ig.orbit_report(MU_EARTH, R0, 10.0, 3, ig.leapfrog_step, 1.1)["worst_energy_error"])
    assert a / b == pytest.approx(4.0, rel=0.15)


def test_ten_percent_more_speed_gives_the_ellipse_vis_viva_predicts():
    rep = ig.orbit_report(MU_EARTH, R0, 10.0, 1, ig.leapfrog_step, 1.1)
    a = orbits.semi_major_axis_from_state(MU_EARTH, R0, 1.1 * orbits.circular_speed(MU_EARTH, R0))
    assert rep["r_max"] == pytest.approx(2 * a - R0, rel=1e-3)
    assert rep["r_max"] / 1000 == pytest.approx(10382, abs=5)
    assert rep["period_s"] == pytest.approx(orbits.period(MU_EARTH, a), rel=1e-3)


def test_simulate_keeps_every_nth_state():
    out = ig.simulate(ig.circular_start(MU_EARTH, R0), ig.gravity_accel(MU_EARTH), 10.0, 100, every=10)
    assert len(out) == 11 and out[-1][0] == 1000.0


def test_angular_momentum_is_kept_by_leapfrog():
    # Kepler's second law: r cross v stays the same, so equal areas in equal times
    start = ig.circular_start(MU_EARTH, R0, 1.2)
    end = ig.simulate(start, ig.gravity_accel(MU_EARTH), 10.0, 2000)[-1][1]
    h0 = start[0] * start[3] - start[1] * start[2]
    h1 = end[0] * end[3] - end[1] * end[2]
    assert h1 == pytest.approx(h0, rel=1e-9)
