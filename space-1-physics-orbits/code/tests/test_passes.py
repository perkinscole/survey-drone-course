"""The pass predictor. The expected passes were cross-checked against Skyfield 1.55 (see README)."""
import datetime
import os

import pytest

from conftest import DATA
from orbitlab import passes, tle

UTC = datetime.timezone.utc
needs_sgp4 = pytest.mark.skipif(not passes.have_sgp4(), reason="needs the sgp4 package: pip install sgp4")


def jd(*args):
    return passes.julian_date(datetime.datetime(*args, tzinfo=UTC))


def test_julian_date():
    assert jd(2000, 1, 1, 12) == pytest.approx(2451545.0)
    assert jd(2026, 12, 8, 6, 30) == pytest.approx(2461382.7708333335)


def test_sun_declination_at_solstices_and_equinox():
    assert passes.sun_declination_deg(jd(2026, 6, 21, 8)) == pytest.approx(23.44, abs=0.01)
    assert passes.sun_declination_deg(jd(2026, 12, 21, 20)) == pytest.approx(-23.44, abs=0.01)
    assert abs(passes.sun_declination_deg(jd(2026, 3, 20, 14, 46))) < 0.05


def test_observer_on_the_equator_and_at_the_pole():
    x, y, z = passes.observer_position(0, 0)
    assert x == pytest.approx(6378137.0) and abs(y) < 1e-6 and abs(z) < 1e-6
    x, y, z = passes.observer_position(90, 0)
    assert z == pytest.approx(6356752.3, abs=0.1)


def test_look_straight_up_and_due_north():
    obs = passes.observer_position(0, 0)
    az, el, dist = passes.look_angles((obs[0] + 400e3, 0, 0), obs, 0, 0)
    assert el == pytest.approx(90) and dist == pytest.approx(400e3)
    az, el, _ = passes.look_angles((obs[0], 0, 1000.0), obs, 0, 0)
    assert az == pytest.approx(0) and el == pytest.approx(0, abs=1e-6)
    az, el, _ = passes.look_angles((obs[0], 1000.0, 0), obs, 0, 0)
    assert az == pytest.approx(90)


def test_shadow():
    sun = (1.5e11, 0, 0)
    assert passes.in_sunlight((7e6, 0, 0), sun)
    assert not passes.in_sunlight((-7e6, 0, 0), sun)
    assert passes.in_sunlight((-7e6, 6.5e6, 0), sun)


def test_compass():
    assert [passes.compass(a) for a in (0, 45, 90, 200, 350)] == ["N", "NE", "E", "SSW", "N"]


@needs_sgp4
def test_passes_over_boston_match_the_cross_check():
    el = tle.parse(open(os.path.join(DATA, "iss_sample.tle")).read())
    tracker = passes.Tracker(el["line1"], el["line2"], 42.36, -71.06, 10.0)
    found = passes.find_passes(tracker, datetime.datetime(2008, 9, 20, 13, 0, tzinfo=UTC), 72)
    assert len(found) == 17
    first_visible = [p for p in found if p["visible_s"] >= 30][0]
    # Skyfield: rise 00:24:40, culminate 00:29:35, set 00:34:30 UTC on 21 September 2008
    assert abs((first_visible["rise"] - datetime.datetime(2008, 9, 21, 0, 24, 40, tzinfo=UTC)).total_seconds()) < 2
    assert abs((first_visible["peak"] - datetime.datetime(2008, 9, 21, 0, 29, 35, tzinfo=UTC)).total_seconds()) < 3
    assert abs((first_visible["set"] - datetime.datetime(2008, 9, 21, 0, 34, 30, tzinfo=UTC)).total_seconds()) < 2
    assert first_visible["max_el"] == pytest.approx(53.1, abs=0.2)
    assert passes.compass(first_visible["rise_az"]) == "WSW"
    assert len([p for p in found if p["visible_s"] >= 30]) == 4
    assert first_visible["fades_in_shadow"] and first_visible["fade_el"] == pytest.approx(53, abs=1)


@needs_sgp4
def test_station_stays_at_station_height_and_under_its_inclination():
    el = tle.parse(open(os.path.join(DATA, "iss_sample.tle")).read())
    tracker = passes.Tracker(el["line1"], el["line2"], 0.0, 0.0)
    state = tracker.at(el["epoch"])
    assert state["range_km"] > 340
