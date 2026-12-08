import math

import pytest

from commslab import linkbudget as lb


def test_wavelength_915_is_about_a_third_of_a_meter():
    assert lb.wavelength_m(915) == pytest.approx(0.3276, abs=0.0005)
    assert lb.wavelength_m(2400) == pytest.approx(0.125, abs=0.001)


def test_dbm_and_milliwatts():
    assert lb.dbm_to_mw(0) == pytest.approx(1.0)
    assert lb.dbm_to_mw(20) == pytest.approx(100.0)
    assert lb.dbm_to_mw(30) == pytest.approx(1000.0)
    assert lb.mw_to_dbm(100) == pytest.approx(20.0)
    assert lb.dbm_to_mw(3) == pytest.approx(2.0, rel=0.01)
    with pytest.raises(ValueError):
        lb.mw_to_dbm(0)


def test_free_space_loss_known_values():
    assert lb.fspl_db(1000, 915) == pytest.approx(91.67, abs=0.05)
    assert lb.fspl_db(1, 915) == pytest.approx(31.67, abs=0.05)


def test_free_space_costs_6_db_per_doubling():
    assert lb.fspl_db(200, 915) - lb.fspl_db(100, 915) == pytest.approx(6.02, abs=0.01)


def test_flat_ground_costs_12_db_per_doubling_and_gains_6_per_height_doubling():
    assert lb.flat_ground_loss_db(800, 1.5, 1.5) - lb.flat_ground_loss_db(400, 1.5, 1.5) == pytest.approx(12.04, abs=0.01)
    assert lb.flat_ground_loss_db(400, 1.5, 1.5) - lb.flat_ground_loss_db(400, 3.0, 1.5) == pytest.approx(6.02, abs=0.01)


def test_models_meet_at_the_break_distance():
    d = lb.break_distance_m(1.5, 1.5, 915)
    assert d == pytest.approx(86.3, abs=0.5)
    assert lb.fspl_db(d, 915) == pytest.approx(lb.flat_ground_loss_db(d, 1.5, 1.5), abs=0.001)


def test_path_loss_picks_the_right_model():
    assert lb.path_loss_db(20, 915, 1.5, 1.5) == lb.fspl_db(20, 915)
    assert lb.path_loss_db(500, 915, 1.5, 1.5) == lb.flat_ground_loss_db(500, 1.5, 1.5)
    assert lb.path_loss_db(500, 915) == lb.fspl_db(500, 915)
    # an antenna at 30 m is still inside its break distance at 500 m
    assert lb.path_loss_db(500, 915, 30, 1.5) == lb.fspl_db(500, 915)


def test_height_is_worth_about_15_db_at_500_m():
    low = lb.path_loss_db(500, 915, 1.5, 1.5)
    high = lb.path_loss_db(500, 915, 30, 1.5)
    assert low - high == pytest.approx(15.3, abs=0.2)


def test_link_budget_line():
    rx = lb.received_dbm(22, 0, 0, lb.fspl_db(1000, 915))
    assert rx == pytest.approx(-69.7, abs=0.1)
    assert lb.margin_db(rx, -131) == pytest.approx(61.3, abs=0.1)
    assert lb.received_dbm(22, 2, 2, 90, other_losses_db=6) == pytest.approx(-70.0)


def test_max_range_inverts_path_loss():
    for heights in ((None, None), (1.5, 1.5), (30, 1.5)):
        d = lb.max_range_m(120.0, 915, *heights)
        assert lb.path_loss_db(d, 915, *heights) == pytest.approx(120.0, abs=0.01)
    assert lb.max_range_m(-10, 915) == 0.0


def test_fresnel_radius():
    assert lb.fresnel_radius_m(500, 500, 915) == pytest.approx(9.05, abs=0.02)
    assert lb.fresnel_clearance_m(1000, 915) == pytest.approx(5.43, abs=0.02)
    # widest in the middle
    assert lb.fresnel_radius_m(100, 900, 915) < lb.fresnel_radius_m(500, 500, 915)


def test_noise_floor_and_snr():
    # -174 dBm in 1 Hz. 1 MHz is 60 dB more. A 6 dB noise figure adds 6.
    assert lb.noise_floor_dbm(1.0) == pytest.approx(-174.0)
    assert lb.noise_floor_dbm(1e6, 6.0) == pytest.approx(-108.0)
    assert lb.snr_db(-100.0, 1e6, 6.0) == pytest.approx(8.0)
    with pytest.raises(ValueError):
        lb.noise_floor_dbm(0)


def test_fit_recovers_exponent():
    ds = [10, 20, 50, 100, 400]
    levels = [-30 - 10 * 3.2 * math.log10(d) for d in ds]
    n, at_1m = lb.fit_exponent(ds, levels)
    assert n == pytest.approx(3.2)
    assert at_1m == pytest.approx(-30.0)
    assert lb.predict_dbm(1000, at_1m, n) == pytest.approx(-126.0)


@pytest.mark.parametrize("call", [
    lambda: lb.fspl_db(0, 915), lambda: lb.wavelength_m(0), lambda: lb.flat_ground_loss_db(10, 0, 1),
    lambda: lb.fit_exponent([10], [-50]), lambda: lb.fit_exponent([10, 10], [-50, -51]), lambda: lb.fresnel_radius_m(0, 5, 915),
])
def test_bad_input_raises(call):
    with pytest.raises(ValueError):
        call()
