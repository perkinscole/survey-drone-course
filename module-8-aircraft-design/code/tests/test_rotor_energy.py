import math

import pytest

from sizing import air, energy, propulsion, rotor

import os
DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")


def test_disc_area_four_ten_inch_props():
    assert rotor.disc_area_m2(0.254, 4) == pytest.approx(0.2027, abs=1e-4)


def test_ideal_hover_power_by_hand():
    # 18.11 N on 0.2027 square m: v = sqrt(18.11 / (2 x 1.225 x 0.2027)) = 6.04 m/s, P = 109 W
    thrust = air.weight_n(1.847)
    area = rotor.disc_area_m2(0.254, 4)
    assert rotor.induced_velocity(thrust, area) == pytest.approx(6.04, abs=0.01)
    assert rotor.ideal_hover_power_w(thrust, area) == pytest.approx(109.4, abs=0.5)


def test_bigger_disc_needs_less_power():
    thrust = 18.0
    assert rotor.ideal_hover_power_w(thrust, 0.4) < rotor.ideal_hover_power_w(thrust, 0.2)
    # doubling the area cuts ideal power by root 2
    assert (rotor.ideal_hover_power_w(thrust, 0.2) / rotor.ideal_hover_power_w(thrust, 0.4)
            == pytest.approx(math.sqrt(2)))


def test_hover_power_grows_faster_than_weight():
    area = 0.2
    assert rotor.ideal_hover_power_w(20.0, area) / rotor.ideal_hover_power_w(10.0, area) == pytest.approx(2 ** 1.5)


def test_hover_efficiency_below_one_for_course_numbers():
    thrust = air.weight_n(1.847)
    area = rotor.disc_area_m2(0.254, 4)
    eff = rotor.hover_efficiency(thrust, area, 264.0)
    assert 0.3 < eff < 0.6
    assert rotor.electrical_hover_power_w(thrust, area, eff) == pytest.approx(264.0)


def test_energy_matches_module_3():
    total = energy.battery_wh(14.8, 5.0)
    assert total == pytest.approx(74.0)
    usable = energy.usable_wh(total)
    assert usable == pytest.approx(51.8)
    hover = energy.hover_power_from_g_per_w(1847, 7.0, 10.0)
    assert hover == pytest.approx(273.9, abs=0.1)
    assert energy.endurance_min(usable, hover) == pytest.approx(11.3, abs=0.1)


def test_range_equation_by_hand():
    # 51.8 Wh = 186480 J. x 0.5 x 8 / (1.2 kg x 9.80665) = 63.4 km
    assert energy.range_km(51.8, 0.5, 8.0, 1.2) == pytest.approx(63.4, abs=0.1)


def test_range_equals_endurance_times_speed():
    mass, v, ld, eta = 1.4, 12.0, 8.6, 0.5
    cruise_w = energy.cruise_electrical_w(mass * air.G * v / ld, eta)
    minutes = energy.endurance_min(51.8, cruise_w)
    assert minutes * 60 * v / 1000 == pytest.approx(energy.range_km(51.8, eta, ld, mass))


def test_equivalent_lift_to_drag():
    assert energy.equivalent_lift_to_drag(1.847, 5.0, 274.0) == pytest.approx(0.33, abs=0.01)


def test_energy_bad_inputs():
    with pytest.raises(ValueError):
        energy.usable_wh(74, 1.0)
    with pytest.raises(ValueError):
        energy.endurance_min(50, 0)
    with pytest.raises(ValueError):
        energy.cruise_electrical_w(20, 0)


def test_thrust_table():
    table = propulsion.read_thrust_table(os.path.join(DATA, "thrust_table_SYNTHETIC.csv"))
    assert propulsion.max_thrust_g(table) == 1095
    assert propulsion.watts_at_thrust(table, 285) == pytest.approx(33.5)
    # halfway between 406 g and 544 g
    assert propulsion.watts_at_thrust(table, 475) == pytest.approx((51.3 + 74.8) / 2)
    with pytest.raises(ValueError):
        propulsion.watts_at_thrust(table, 2000)


def test_hover_point():
    table = propulsion.read_thrust_table(os.path.join(DATA, "thrust_table_SYNTHETIC.csv"))
    h = propulsion.hover_point(table, 1847, 4, other_w=10)
    assert h["thrust_per_motor_g"] == pytest.approx(461.75)
    assert h["thrust_to_weight"] == pytest.approx(4 * 1095 / 1847)
    assert h["hover_w"] == pytest.approx(4 * h["watts_per_motor"] + 10)
    assert propulsion.thrust_to_weight_one_out(table, 1847, 6) == pytest.approx(5 * 1095 / 1847)
