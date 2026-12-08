import datetime
import os

import pytest

from conftest import DATA
from orbitlab import tle

TEXT = open(os.path.join(DATA, "iss_sample.tle")).read()


def test_checksums_of_the_sample():
    _, l1, l2 = tle.split_lines(TEXT)
    assert len(l1) == 69 and len(l2) == 69
    assert tle.checksum(l1) == 7 and tle.checksum(l2) == 7


def test_fields_of_the_sample():
    el = tle.parse(TEXT)
    assert el["name"] == "ISS (ZARYA)"
    assert el["catalog_number"] == 25544
    assert el["international_designator"] == "98067A"
    assert el["epoch_year"] == 2008
    assert el["epoch_day"] == pytest.approx(264.51782528)
    assert el["inclination_deg"] == pytest.approx(51.6416)
    assert el["raan_deg"] == pytest.approx(247.4627)
    assert el["eccentricity"] == pytest.approx(0.0006703)
    assert el["arg_perigee_deg"] == pytest.approx(130.5360)
    assert el["mean_anomaly_deg"] == pytest.approx(325.0288)
    assert el["mean_motion_rev_per_day"] == pytest.approx(15.72125391)
    assert el["rev_number"] == 56353
    assert el["mean_motion_dot"] == pytest.approx(-0.00002182)
    assert el["bstar"] == pytest.approx(-0.11606e-4)
    assert el["mean_motion_ddot"] == 0.0


def test_epoch_is_day_264_of_a_leap_year():
    el = tle.parse(TEXT)
    assert el["epoch"].date() == datetime.date(2008, 9, 20)
    assert el["epoch"].hour == 12 and el["epoch"].minute == 25


def test_derived_period_and_altitude():
    d = tle.derived(tle.parse(TEXT))
    assert d["period_min"] == pytest.approx(91.60, abs=0.01)
    assert d["mean_altitude_km"] == pytest.approx(353, abs=1)
    assert d["perigee_altitude_km"] < d["mean_altitude_km"] < d["apogee_altitude_km"]
    assert d["mean_speed_km_s"] == pytest.approx(7.695, abs=0.001)


def test_works_without_a_name_line():
    lines = TEXT.splitlines()
    el = tle.parse("\n".join(lines[1:]))
    assert el["name"] == "" and el["catalog_number"] == 25544


def test_a_changed_digit_fails_the_checksum():
    bad = TEXT.replace("51.6416", "51.6417")
    with pytest.raises(ValueError, match="checksum"):
        tle.parse(bad)


def test_a_short_line_is_rejected():
    lines = TEXT.splitlines()
    with pytest.raises(ValueError, match="69"):
        tle.parse(lines[1][:60] + "\n" + lines[2])


def test_every_column_is_covered_by_a_field_or_a_space():
    _, l1, l2 = tle.split_lines(TEXT)
    for n, line in ((1, l1), (2, l2)):
        covered = set()
        for _name, ln, first, last, _m in tle.FIELDS:
            if ln == n:
                covered.update(range(first, last + 1))
        for col in range(1, 70):
            if col not in covered:
                assert line[col - 1] == " ", "line %d column %d" % (n, col)


def test_raw_fields_show_the_text_at_the_columns():
    _, l1, l2 = tle.split_lines(TEXT)
    raw = {name: text for name, text, _m in tle.raw_fields(l1, l2)}
    assert raw["mean_motion_rev_per_day"] == "15.72125391"
    assert raw["eccentricity"] == "0006703"
    assert raw["epoch_year"] == "08"


def test_age_in_days():
    el = tle.parse(TEXT)
    assert tle.age_days(el, el["epoch"] + datetime.timedelta(days=2.5)) == pytest.approx(2.5)


def test_two_digit_years_before_57_are_2000s():
    el = tle.parse(TEXT)
    assert el["epoch_year"] == 2008
