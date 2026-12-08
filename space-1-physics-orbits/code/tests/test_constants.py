"""The constants agree with each other and with published round figures."""
import math

import pytest

from orbitlab import constants as c
from orbitlab import orbits


def test_earth_mass_from_mu():
    assert c.M_EARTH == pytest.approx(5.972e24, rel=1e-3)


def test_surface_gravity_from_mu_and_radius():
    assert c.MU_EARTH / c.R_EARTH ** 2 == pytest.approx(9.80, abs=0.01)


def test_year_from_sun_mu_and_au():
    assert orbits.period(c.MU_SUN, c.AU) / c.DAY == pytest.approx(c.EARTH_YEAR_DAYS, abs=0.01)


def test_mars_year_from_its_distance():
    assert orbits.period(c.MU_SUN, c.MARS_ORBIT_AU * c.AU) / c.DAY == pytest.approx(c.MARS_YEAR_DAYS, abs=0.1)


def test_month_needs_the_moons_mass():
    alone = orbits.period(c.MU_EARTH, c.MOON_DISTANCE) / c.DAY
    both = orbits.period(c.MU_EARTH * (1 + c.MOON_MASS_RATIO), c.MOON_DISTANCE) / c.DAY
    assert alone == pytest.approx(27.45, abs=0.01)
    assert both == pytest.approx(c.SIDEREAL_MONTH_DAYS, rel=0.002)
    assert abs(both - c.SIDEREAL_MONTH_DAYS) < abs(alone - c.SIDEREAL_MONTH_DAYS)


def test_sidereal_day_is_one_turn_less_per_year():
    # in a year the Earth turns once more against the stars than against the Sun
    assert c.DAY * c.EARTH_YEAR_DAYS / (c.EARTH_YEAR_DAYS + 1) == pytest.approx(c.SIDEREAL_DAY, abs=0.1)


def test_two_pi():
    assert c.TWO_PI == 2 * math.pi
