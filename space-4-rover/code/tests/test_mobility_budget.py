import math

from roverlab import budget, mobility
from roverlab.config import RoverConfig


def test_wheel_speed_is_turns_times_circumference():
    # 185 rpm on a 63 mm wheel: 185/60 turns each second, 0.198 m each turn.
    assert abs(mobility.wheel_speed_m_s(185, 0.063) - 0.610) < 0.001
    assert mobility.wheel_speed_m_s(370, 0.063) == 2 * mobility.wheel_speed_m_s(185, 0.063)


def test_slope_force_is_weight_times_sine():
    assert abs(mobility.slope_force_n(0.75, 30) - 0.75 * 9.81 * 0.5) < 1e-9
    assert mobility.slope_force_n(0.75, 0) == 0
    assert abs(mobility.slope_force_n(1.5, 10) - 2 * mobility.slope_force_n(0.75, 10)) < 1e-9


def test_kgcm_conversion_and_torque_limit():
    assert abs(0.8 * mobility.KGCM_TO_NM - 0.0785) < 0.0001
    stall = 0.6 * mobility.KGCM_TO_NM
    limit = mobility.torque_limited_slope_deg(0.75, 0.063, 4, stall)
    assert 30 < limit < 31
    # At the limit the torque needed per wheel is half of stall.
    assert abs(mobility.torque_per_wheel_nm(0.75, limit, 0.063, 4) - stall / 2) < 1e-6
    # A heavier rover climbs less. Mass does not cancel here.
    assert mobility.torque_limited_slope_deg(1.5, 0.063, 4, stall) < limit / 1.9


def test_grip_limit_ignores_mass_and_tip_limit_uses_geometry():
    assert abs(mobility.grip_limited_slope_deg(1.0) - 45.0) < 1e-9
    assert abs(mobility.grip_limited_slope_deg(0.6) - 30.96) < 0.01
    assert abs(mobility.tip_over_slope_deg(0.075, 0.075) - 45.0) < 1e-9


def test_light_time_for_nasa_distances():
    near = budget.light_time_s(35e6 * budget.KM_PER_MILE)
    far = budget.light_time_s(250e6 * budget.KM_PER_MILE)
    assert abs(near / 60 - 3.13) < 0.01
    assert abs(far / 60 - 22.37) < 0.01
    assert abs(budget.light_time_s(384_400) - 1.28) < 0.01


def test_link_time_and_cycle():
    assert budget.link_seconds(200, 100) == 16.0
    assert budget.link_seconds(200, 200) == 8.0
    total = budget.cycle_seconds(60, 200, 100, 240, 90)
    assert abs(total - (4.8 + 240 + 90 + 16 + 240)) < 1e-9


def test_sol_energy():
    cfg = RoverConfig()
    wh = budget.sol_energy_wh(cfg, drive_s=120, awake_s=1800)
    assert abs(wh - (3.5 * 120 + 1.5 * 1680) / 3600) < 1e-9
    assert 14 < budget.sols_per_charge(cfg, 120, 1800) < 17
    assert math.isclose(budget.energy_wh(2.0, 3600), 2.0)
