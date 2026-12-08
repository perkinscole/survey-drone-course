import math

import pytest

from rocketlab import G0, atmosphere, recovery as rc, tracking as tr


def test_descent_rate_balances_weight_and_drag():
    area = rc.canopy_area_m2(300)
    v = rc.descent_rate_ms(0.050, area, 0.8)
    assert 0.5 * 1.225 * v * v * 0.8 * area == pytest.approx(0.050 * G0)
    assert v == pytest.approx(3.76, abs=0.01)


def test_what_doubling_does():
    area = rc.canopy_area_m2(300)
    v = rc.descent_rate_ms(0.050, area)
    assert rc.descent_rate_ms(0.100, area) == pytest.approx(v * math.sqrt(2))
    assert rc.descent_rate_ms(0.050, 2 * area) == pytest.approx(v / math.sqrt(2))
    assert rc.descent_rate_ms(0.050, rc.canopy_area_m2(600)) == pytest.approx(v / 2)  # double the diameter, half the rate


def test_sizing_is_the_inverse():
    d = rc.diameter_for_rate_mm(0.050, 4.5)
    assert d == pytest.approx(251, abs=1)
    assert rc.descent_rate_ms(0.050, rc.canopy_area_m2(d)) == pytest.approx(4.5)


def test_drop_test_allows_for_the_start_from_rest():
    area = rc.canopy_area_m2(300)
    cd = rc.cd_from_drop(0.030, area, 4.0, 1.5)
    assert cd == pytest.approx(0.70, abs=0.01)
    assert rc.fall_time_s(0.030, area, cd, 4.0) == pytest.approx(1.5, abs=0.002)
    steady = rc.descent_rate_ms(0.030, area, cd)
    assert steady == pytest.approx(3.13, abs=0.02)
    assert steady > 4.0 / 1.5  # height / time understates the steady speed
    with pytest.raises(ValueError):
        rc.cd_from_drop(0.030, area, 4.0, 0.90)  # free fall from 4 m takes 0.903 s


def test_equivalent_height():
    assert rc.equivalent_drop_height_m(4.5) == pytest.approx(1.03, abs=0.01)
    assert rc.equivalent_drop_height_m(9.4) == pytest.approx(4.5, abs=0.05)


def test_drift():
    assert rc.drift_m(170, 3.76, 4) == pytest.approx(181, abs=1)
    assert rc.drift_m(170, 3.76, 0) == 0
    with pytest.raises(ValueError):
        rc.drift_m(100, 0, 4)


def test_density():
    assert atmosphere.density() == pytest.approx(1.225, abs=0.001)
    assert atmosphere.density(1013.25, 30) < atmosphere.density(1013.25, 0)
    with pytest.raises(ValueError):
        atmosphere.density(0, 15)


def test_single_station():
    assert tr.single_station_m(100, 45) == pytest.approx(100)
    assert tr.single_station_m(100, 52, 1.6) == pytest.approx(129.6, abs=0.1)
    assert tr.single_station_error_m(100, 52) == pytest.approx(9.6, abs=0.2)
    assert tr.single_station_error_m(100, 75) > 3 * tr.single_station_error_m(100, 45)
    with pytest.raises(ValueError):
        tr.single_station_m(100, 90)


def test_two_station_cancels_drift_along_the_line():
    # Rocket at 150 m, 30 m toward station B. Stations 100 m each side of the pad.
    h, off = 150.0, 30.0
    a = math.degrees(math.atan(h / (100 + off)))
    b = math.degrees(math.atan(h / (100 - off)))
    assert tr.two_station_inline_m(200, a, b) == pytest.approx(h)
    assert tr.single_station_m(100, b) > h + 50  # the near tracker alone is badly wrong
    assert tr.two_station_inline_m(200, 48, 61, 1.6) == pytest.approx(139, abs=1)
