import math

import pytest

from sizing import stability, survey


def test_lift_slope():
    assert stability.lift_slope(7.0) == pytest.approx(2 * math.pi * 7 / 9)
    assert stability.lift_slope(10.0) > stability.lift_slope(5.0)


def test_tail_volumes_by_hand():
    # 0.06 x 0.65 / (0.36 x 0.225) = 0.481
    assert stability.tail_volume_h(0.06, 0.65, 0.36, 0.225) == pytest.approx(0.4815, abs=1e-3)
    # 0.03 x 0.65 / (0.36 x 1.6) = 0.0339
    assert stability.tail_volume_v(0.03, 0.65, 0.36, 1.6) == pytest.approx(0.0339, abs=1e-4)


def test_tail_area_round_trip():
    area = stability.tail_area_for_volume_h(0.5, 0.65, 0.36, 0.225)
    assert stability.tail_volume_h(area, 0.65, 0.36, 0.225) == pytest.approx(0.5)
    fin = stability.fin_area_for_volume_v(0.035, 0.65, 0.36, 1.6)
    assert stability.tail_volume_v(fin, 0.65, 0.36, 1.6) == pytest.approx(0.035)


def test_no_tail_means_quarter_chord():
    assert stability.neutral_point(7.0, 4.0, 0.0) == pytest.approx(0.25)


def test_bigger_tail_moves_neutral_point_aft():
    assert stability.neutral_point(7.0, 4.0, 0.6) > stability.neutral_point(7.0, 4.0, 0.3) > 0.25


def test_neutral_point_value():
    # worked by hand in the Lesson 3 concept: about 0.46 for AR 7, tail AR 4, volume 0.5
    assert stability.neutral_point(7.0, 4.0, 0.5) == pytest.approx(0.464, abs=0.003)


def test_static_margin_sign():
    assert stability.static_margin(0.46, 0.36) == pytest.approx(0.10)
    assert stability.static_margin(0.46, 0.52) < 0
    assert stability.cg_for_margin(0.46, 0.10) == pytest.approx(0.36)


def test_camera_numbers_match_aircraft_md():
    assert survey.gsd_m(60) == pytest.approx(0.0177, abs=1e-4)
    long_m, short_m = survey.footprint_m(60)
    assert long_m == pytest.approx(81.7, abs=0.1)
    assert short_m == pytest.approx(45.9, abs=0.1)


def test_spacing_and_trigger_at_60_m():
    assert survey.line_spacing_m(60) == pytest.approx(28.6, abs=0.1)
    assert survey.trigger_distance_m(60) == pytest.approx(11.5, abs=0.1)
    # 11.5 m every 2.0 s is 5.7 m/s: just above the 5 m/s survey speed
    assert survey.max_ground_speed_ms(60, 2.0) == pytest.approx(5.74, abs=0.02)


def test_turning_the_camera_trades_swath_for_speed():
    assert survey.line_spacing_m(90, long_side="along") < survey.line_spacing_m(90, long_side="across")
    assert (survey.max_ground_speed_ms(90, 2.0, long_side="along")
            > survey.max_ground_speed_ms(90, 2.0, long_side="across"))
    with pytest.raises(ValueError):
        survey.line_spacing_m(90, long_side="sideways")


def test_gsd_limit_height():
    assert survey.gsd_m(100) < 0.03 < survey.gsd_m(102)


def test_blur_limit():
    assert survey.blur_limit_s(60, 5.0) == pytest.approx(0.00354, abs=1e-5)


def test_survey_time_by_hand():
    # 4 ha square: 200 m lines, 200 m wide. 30 m spacing: 7 lines. 7 x 200 / 5 + 6 x 10 = 340 s
    seconds, lines = survey.survey_time_s(4.0, 5.0, 30.0, 10.0)
    assert lines == 7
    assert seconds == pytest.approx(340.0)


def test_flights_needed():
    assert survey.flights_needed(4.0, 5.0, 30.0, 10.0, minutes_to_reserve=10.0, overhead_s=120.0) == 1
    assert survey.flights_needed(40.0, 5.0, 30.0, 10.0, minutes_to_reserve=10.0, overhead_s=120.0) > 3
    with pytest.raises(ValueError):
        survey.flights_needed(4.0, 5.0, 30.0, 10.0, minutes_to_reserve=1.0, overhead_s=120.0)


def test_area_per_flight_is_the_edge():
    area = survey.area_per_flight_ha(5.0, 28.6, 8.0, 11.3, 120.0)
    assert survey.flights_needed(area, 5.0, 28.6, 8.0, 11.3, 120.0) == 1
    assert survey.flights_needed(area + 0.1, 5.0, 28.6, 8.0, 11.3, 120.0) == 2
