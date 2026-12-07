import math

import pytest

from sizing import air, drag, wing


def test_weight():
    assert air.weight_n(2.0) == pytest.approx(19.6133)
    with pytest.raises(ValueError):
        air.weight_n(0)


def test_lift_equation_by_hand():
    # 1/2 x 1.225 x 10^2 x 0.5 x 0.8 = 24.5 N
    assert wing.lift_n(10.0, 0.5, 0.8) == pytest.approx(24.5)


def test_lift_goes_with_speed_squared():
    assert wing.lift_n(20.0, 0.3, 0.5) == pytest.approx(4 * wing.lift_n(10.0, 0.3, 0.5))


def test_stall_speed_round_trip():
    weight = air.weight_n(1.2)
    v = wing.stall_speed(weight, 0.30, 1.0)
    assert v == pytest.approx(8.0, abs=0.05)
    assert wing.lift_n(v, 0.30, 1.0) == pytest.approx(weight)
    assert wing.area_for_stall(weight, v, 1.0) == pytest.approx(0.30)


def test_heavier_aircraft_stalls_faster_by_root_of_weight():
    v1 = wing.stall_speed(10.0, 0.3, 1.0)
    v2 = wing.stall_speed(15.0, 0.3, 1.0)
    assert v2 / v1 == pytest.approx(math.sqrt(1.5))


def test_wing_loading_units():
    assert wing.wing_loading(12.0, 0.3) == pytest.approx(40.0)
    # 1200 g on 0.30 square m is 30 square dm: 40 g per square dm
    assert wing.wing_loading_g_dm2(1200, 0.30) == pytest.approx(40.0)


def test_aspect_ratio_and_chord():
    assert wing.aspect_ratio(1.5, 0.3) == pytest.approx(7.5)
    assert wing.mean_chord(1.5, 0.3) == pytest.approx(0.2)
    assert wing.span_for(0.3, 7.5) == pytest.approx(1.5)


def test_reynolds():
    assert wing.reynolds(12.0, 0.2) == pytest.approx(164384, rel=1e-3)
    assert wing.reynolds(4.7, 0.07) < 30000


def test_bad_inputs():
    for call in (lambda: wing.cl_required(10, 0, 0.3), lambda: wing.stall_speed(10, 0, 1),
                 lambda: wing.wing_loading(10, 0), lambda: wing.aspect_ratio(1, 0)):
        with pytest.raises(ValueError):
            call()


def test_polar_and_best_glide():
    k = drag.induced_factor(7.0, 0.8)
    assert k == pytest.approx(1 / (math.pi * 0.8 * 7.0))
    cl, ld = drag.best_glide(0.04, 7.0, 0.8)
    # at best glide the induced part equals CD0
    assert k * cl ** 2 == pytest.approx(0.04)
    assert ld == pytest.approx(drag.lift_to_drag(cl, 0.04, 7.0, 0.8))
    assert drag.lift_to_drag(cl * 0.7, 0.04, 7.0, 0.8) < ld
    assert drag.lift_to_drag(cl * 1.3, 0.04, 7.0, 0.8) < ld


def test_longer_wing_glides_better():
    assert drag.best_glide(0.04, 10.0)[1] > drag.best_glide(0.04, 5.0)[1]


def test_power_required_is_weight_times_speed_over_ld():
    weight, v, s = 13.8, 12.0, 0.36
    cl = wing.cl_required(weight, v, s)
    ld = drag.lift_to_drag(cl, 0.04, 7.1, 0.8)
    assert drag.power_required_w(weight, v, s, 0.04, 7.1, 0.8) == pytest.approx(weight * v / ld)


def test_glide_from_throw():
    r = drag.glide_from_throw(1.5, 9.0, 2.0)
    assert r["glide_ratio"] == pytest.approx(6.0)
    assert r["speed_ms"] == pytest.approx(math.hypot(9.0, 1.5) / 2.0)
    assert r["sink_ms"] == pytest.approx(0.75)
    with pytest.raises(ValueError):
        drag.glide_from_throw(0, 9, 2)


def test_cd0_from_glide_round_trip():
    cl = 0.4
    ld = drag.lift_to_drag(cl, 0.045, 5.0, 0.7)
    assert drag.cd0_from_glide(ld, cl, 5.0, 0.7) == pytest.approx(0.045)
