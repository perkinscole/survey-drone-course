"""Lesson 3 and 4 numbers. Published values are quoted in the lessons with their sources."""
import math

import pytest

from orbitlab import gravity, orbits, rocket, transfers
from orbitlab import constants as c

MU, RE = c.MU_EARTH, c.R_EARTH


def test_gravity_force_on_one_kilogram_at_the_surface():
    assert gravity.force(c.M_EARTH, 1.0, RE) == pytest.approx(9.80, abs=0.01)


def test_gravity_at_station_height_is_most_of_surface_gravity():
    assert gravity.g_at_altitude(400e3) == pytest.approx(8.68, abs=0.01)
    assert gravity.g_at_altitude(400e3) / gravity.g_at_altitude(0) == pytest.approx(0.885, abs=0.002)


def test_double_the_distance_quarter_the_pull():
    assert gravity.acceleration(MU, 2 * RE) == pytest.approx(gravity.acceleration(MU, RE) / 4)


def test_station_speed_and_period_match_nasa_round_figures():
    # NASA: 370 to 460 km, "about every 90 minutes", "16 orbits" in 24 hours, "five miles per second"
    for alt in (370, 460):
        T = orbits.period_from_altitude_minutes(alt)
        assert 91.9 < T < 93.9
        assert 24 * 60 / T == pytest.approx(15.5, abs=0.2)
    assert orbits.circular_speed(MU, RE + 400e3) / 1609.344 == pytest.approx(4.77, abs=0.01)


def test_nasa_orbital_velocity_at_242_km():
    # NASA: at 150 miles (242 km) orbital velocity is about 17,000 miles per hour
    mph = orbits.circular_speed(MU, RE + 242e3) * 3600 / 1609.344
    assert mph == pytest.approx(17000, rel=0.03)


def test_gps_period_is_half_a_sidereal_day():
    T = orbits.period(MU, RE + 20200e3)
    assert T / 3600 == pytest.approx(11.98, abs=0.01)
    assert T == pytest.approx(c.SIDEREAL_DAY / 2, rel=0.002)


def test_geostationary_altitude_from_the_sidereal_day():
    r = orbits.semi_major_axis_from_period(MU, c.SIDEREAL_DAY)
    assert (r - RE) / 1000 == pytest.approx(35786, abs=1)
    assert orbits.circular_speed(MU, r) == pytest.approx(3075, abs=1)


def test_37015_km_would_take_25_hours():
    assert orbits.period(MU, RE + 37015e3) / 3600 == pytest.approx(24.99, abs=0.01)


def test_kepler_third_law_same_ratio_for_every_earth_orbit():
    ratios = [orbits.kepler_ratio(RE + alt * 1e3, orbits.period(MU, RE + alt * 1e3)) for alt in (400, 20200, 35786)]
    assert ratios[0] == pytest.approx(ratios[1]) == pytest.approx(ratios[2])
    assert ratios[0] == pytest.approx(4 * math.pi ** 2 / MU)


def test_escape_speed_is_root_two_times_circular():
    assert orbits.escape_speed(MU, RE) / orbits.circular_speed(MU, RE) == pytest.approx(math.sqrt(2))
    assert orbits.escape_speed(MU, RE) == pytest.approx(11180, abs=10)


def test_vis_viva_on_a_circle_is_circular_speed():
    r = RE + 400e3
    assert orbits.vis_viva(MU, r, r) == pytest.approx(orbits.circular_speed(MU, r))


def test_vis_viva_keeps_energy_and_angular_momentum():
    rp, ra = RE + 400e3, RE + 35786e3
    a = orbits.semi_major_axis(rp, ra)
    vp, va = orbits.vis_viva(MU, rp, a), orbits.vis_viva(MU, ra, a)
    assert vp * rp == pytest.approx(va * ra)
    assert 0.5 * vp ** 2 - MU / rp == pytest.approx(orbits.specific_energy(MU, a))
    assert orbits.semi_major_axis_from_state(MU, rp, vp) == pytest.approx(a)


def test_eccentricity_and_apsides():
    rp, ra = RE + 400e3, RE + 35786e3
    e = orbits.eccentricity(rp, ra)
    assert e == pytest.approx(0.723, abs=1e-3)
    lo, hi = orbits.apsides(orbits.semi_major_axis(rp, ra), e)
    assert lo == pytest.approx(rp) and hi == pytest.approx(ra)
    assert orbits.altitude_from_radius(orbits.radius_from_altitude(123.0)) == pytest.approx(123.0)


def test_hohmann_to_geostationary():
    h = transfers.hohmann(MU, RE + 400e3, RE + 35786e3)
    assert h["dv1"] == pytest.approx(2397, abs=1)
    assert h["dv2"] == pytest.approx(1456, abs=1)
    assert h["dv_total"] == pytest.approx(3854, abs=1)
    assert h["time"] / 3600 == pytest.approx(5.29, abs=0.01)


def test_hohmann_downward_has_negative_burns_of_the_same_size():
    up = transfers.hohmann(MU, RE + 400e3, RE + 35786e3)
    down = transfers.hohmann(MU, RE + 35786e3, RE + 400e3)
    assert down["dv1"] == pytest.approx(-up["dv2"]) and down["dv2"] == pytest.approx(-up["dv1"])
    assert down["dv_total"] == pytest.approx(up["dv_total"])


def test_hohmann_earth_to_mars():
    h = transfers.hohmann(c.MU_SUN, c.AU, c.MARS_ORBIT_AU * c.AU)
    assert h["dv1"] == pytest.approx(2945, abs=2)
    assert h["dv2"] == pytest.approx(2649, abs=2)
    days = h["time"] / c.DAY
    assert days == pytest.approx(259, abs=1)
    # NASA: "To get to Mars takes seven to ten months"
    assert 7 <= days / 30.44 <= 10
    assert transfers.phase_angle_at_departure(days, c.MARS_YEAR_DAYS) == pytest.approx(44.3, abs=0.2)
    assert transfers.burn_from_parking_orbit(MU, RE + 400e3, h["dv1"]) == pytest.approx(3570, abs=10)


def test_mars_window_repeats_every_780_days():
    assert transfers.synodic_period(c.EARTH_YEAR_DAYS, c.MARS_YEAR_DAYS) == pytest.approx(779.9, abs=0.2)


def test_rocket_equation_and_its_inverses_agree():
    ve = 3000.0
    dv = rocket.delta_v(ve, 5420.0, 1500.0)
    assert rocket.mass_ratio(dv, ve) == pytest.approx(5420.0 / 1500.0)
    assert rocket.propellant_fraction(dv, ve) == pytest.approx(1 - 1500.0 / 5420.0)
    assert rocket.propellant_mass(dv, ve, 1500.0) == pytest.approx(3920.0)


def test_dv_equal_to_exhaust_velocity_needs_63_percent_propellant():
    assert rocket.mass_ratio(3000, 3000) == pytest.approx(math.e)
    assert rocket.propellant_fraction(3000, 3000) == pytest.approx(0.632, abs=1e-3)


def test_lesson_4_worked_numbers():
    assert rocket.propellant_fraction(3854, 3000) == pytest.approx(0.723, abs=1e-3)
    assert rocket.propellant_fraction(7669, 3000) == pytest.approx(0.922, abs=1e-3)
    assert rocket.mass_ratio(7669, 3000) == pytest.approx(12.89, abs=0.01)


def test_specific_impulse_conversion():
    assert rocket.exhaust_velocity(300) == pytest.approx(2942, abs=1)
    assert rocket.specific_impulse(rocket.exhaust_velocity(300)) == pytest.approx(300)


def test_rocket_equation_rejects_an_inverted_ratio():
    with pytest.raises(ValueError):
        rocket.delta_v(3000, 1500, 5420)


def test_staging_beats_one_stage_of_the_same_total_mass():
    # each tank weighs one tenth of the propellant it holds. Payload 1 t, 90 t of propellant
    one = rocket.staged_delta_v([(3000, 90000, 9000)], 1000)
    two = rocket.staged_delta_v([(3000, 75000, 7500), (3000, 15000, 1500)], 1000)
    assert one == pytest.approx(6908, abs=1)
    assert two == pytest.approx(9997, abs=1)
