import math
import os

import pytest

from jungle_reqs import coverage as c


def test_gsd_matches_aircraft_md():
    assert c.gsd_m(60) == pytest.approx(0.01772, abs=0.0001)


def test_footprint_matches_aircraft_md():
    across, along = c.footprint_m(60)
    assert across == pytest.approx(81.7, abs=0.1)
    assert along == pytest.approx(45.9, abs=0.1)


def test_spacings_match_module_6():
    assert c.line_spacing_m(60) == pytest.approx(28.6, abs=0.1)
    assert c.photo_spacing_m(60) == pytest.approx(11.5, abs=0.1)


def test_gsd_at_legal_ceiling():
    assert c.gsd_m(120) == pytest.approx(0.0354, abs=0.0002)


def test_lines_rule_is_round_up_plus_one():
    assert c.lines_for_width(300, 28) == 12
    assert c.lines_for_width(28, 28) == 2
    assert c.lines_for_width(0, 28) == 1


def test_survey_distance():
    assert c.survey_distance_m(1000, 3, 28) == 3056


def test_flight_time():
    assert c.flight_time_min(3600, 5) == pytest.approx(12.0)


def test_reach_per_flight_single_line():
    assert c.reach_per_flight_m(12, 5, 1, 28) == pytest.approx(3600)


def test_reach_per_flight_twelve_lines():
    assert c.reach_per_flight_m(12, 5, 12, 28) == pytest.approx((3600 - 11 * 28) / 12)


def test_reach_per_flight_never_negative():
    assert c.reach_per_flight_m(1, 5, 4, 28, transit_m=1000) == 0.0


def test_round_trip_consistency():
    lines, spacing = 6, 28.0
    reach = c.reach_per_flight_m(12, 5, lines, spacing)
    assert c.flight_time_min(c.survey_distance_m(reach, lines, spacing), 5) == pytest.approx(12.0)


def test_flights_needed():
    assert c.flights_needed(20000, 274) == 73
    with pytest.raises(ValueError):
        c.flights_needed(20000, 0)


def test_area():
    assert c.area_ha(20000, 300) == 600


def test_still_air_range():
    assert c.still_air_range_km(5, 12, 0.0) == pytest.approx(3.6)
    assert c.still_air_range_km(15, 60, 0.30) == pytest.approx(37.8)


def test_days_to_cover():
    assert c.days_to_cover(20, 3) == 7


@pytest.mark.parametrize("bad", [-0.1, 1.0, 1.5])
def test_bad_fractions_rejected(bad):
    with pytest.raises(ValueError):
        c.line_spacing_m(60, bad)


def test_bad_inputs_rejected():
    with pytest.raises(ValueError):
        c.gsd_m(0)
    with pytest.raises(ValueError):
        c.flight_time_min(100, 0)


@pytest.mark.skipif(os.environ.get("LEARNER") != "1", reason="learner exercise: set LEARNER=1 when done")
def test_learner_launch_points_vlos():
    assert c.launch_points_vlos(20000, 400) == 25
    assert c.launch_points_vlos(800, 400) == 1
    assert c.launch_points_vlos(801, 400) == 2
    with pytest.raises(ValueError):
        c.launch_points_vlos(1000, 0)
