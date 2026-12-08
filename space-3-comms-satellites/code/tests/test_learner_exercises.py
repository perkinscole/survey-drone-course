"""Checks on your own numbers and code. Run with LEARNER=1."""
import os

import pytest

from commslab import antenna, lora, my_orbit, my_site, orbit, targets

pytestmark = pytest.mark.skipif(os.environ.get("LEARNER") != "1", reason="learner exercises: run with LEARNER=1")


def test_lesson_1_wifi_table_is_plausible():
    assert my_site.WIFI_FREQ_MHZ and 2400 <= my_site.WIFI_FREQ_MHZ <= 7125
    table = my_site.WIFI_DBM_TABLE
    assert 2 <= len(table) <= 6 and all(-100 < r < 0 for r in table), "levels are in dBm, so they are negative"
    assert table[0] > table[-1], "the 1 m reading should be the strongest"


def test_lesson_2_preset_is_a_real_preset():
    assert my_site.PRESET is not None and my_site.PRESET.upper() in lora.PRESETS


def test_lesson_3_doppler_function():
    for rate in (-6.6, -1.0, 0.0, 3.3):
        assert my_orbit.doppler_shift_hz(137.9e6, rate) == pytest.approx(orbit.doppler_shift_hz(137.9e6, rate), abs=0.5)


def test_lesson_3_slant_range_function():
    for alt, el in ((820, 90), (820, 0), (820, 10), (420, 45)):
        assert my_orbit.slant_range_km(alt, el) == pytest.approx(orbit.slant_range_km(alt, el), rel=0.001)


def test_lesson_3_site_is_filled_in():
    assert my_site.SITE_LAT_DEG is not None and -90 <= my_site.SITE_LAT_DEG <= 90
    assert my_site.SITE_LON_DEG is not None and -180 <= my_site.SITE_LON_DEG <= 180
    assert my_site.SITE_HEIGHT_M is not None


def test_lesson_4_antenna_matches_the_target_frequency():
    t = targets.get(my_site.TARGET_KEY)
    assert my_site.TARGET_FREQ_MHZ in (t.freq_mhz, t.backup_freq_mhz) or abs(my_site.TARGET_FREQ_MHZ - t.freq_mhz) < 1.0
    want = antenna.dipole_leg_cm(my_site.TARGET_FREQ_MHZ)
    assert abs(my_site.ANTENNA_LEG_CM - want) <= 1.0, f"each leg should be within 1 cm of {want:.1f} cm"
