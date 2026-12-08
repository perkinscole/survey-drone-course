"""Every equation in the module, checked by its units."""
from orbitlab import units as u


def test_force_is_mass_times_acceleration():
    assert u.KG * u.ACCEL == u.NEWTON


def test_kinetic_and_potential_energy_are_both_joules():
    assert u.KG * u.SPEED ** 2 == u.JOULE
    assert u.KG * u.ACCEL * u.M == u.JOULE


def test_impulse_is_a_change_of_momentum():
    assert u.NEWTON * u.S == u.MOMENTUM


def test_power():
    assert u.JOULE / u.S == u.WATT
    assert u.NEWTON * u.SPEED == u.WATT


def test_pendulum_period_is_seconds():
    assert (u.M / u.ACCEL) ** 0.5 == u.S


def test_drop_formula():
    assert u.M / u.S ** 2 == u.ACCEL


def test_gravitation():
    assert u.G_UNIT * u.KG * u.KG / u.M ** 2 == u.NEWTON
    assert u.G_UNIT * u.KG == u.MU


def test_circular_speed_and_period():
    assert (u.MU / u.M) ** 0.5 == u.SPEED
    assert (u.M ** 3 / u.MU) ** 0.5 == u.S


def test_vis_viva_and_orbital_energy():
    assert (u.MU * (u.NONE / u.M)) ** 0.5 == u.SPEED
    assert u.MU / u.M == u.JOULE / u.KG


def test_drag_force_and_terminal_speed():
    rho = u.KG / u.M ** 3
    assert rho * u.SPEED ** 2 * u.M ** 2 == u.NEWTON
    assert (u.KG * u.ACCEL / (rho * u.M ** 2)) ** 0.5 == u.SPEED


def test_a_wrong_equation_is_caught():
    # "period = 2 pi sqrt(g / L)" is upside down: it gives 1/s, not s
    assert not u.same((u.ACCEL / u.M) ** 0.5, u.S)


def test_repr_reads_like_a_unit():
    assert repr(u.ACCEL) == "m s^-2"
    assert repr(u.NONE) == "no unit"
