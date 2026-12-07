"""Checks on the numbers you write in meshlab/my_site.py. Run with LEARNER=1."""
import os

import pytest

from meshlab import lora, my_site

pytestmark = pytest.mark.skipif(os.environ.get("LEARNER") != "1", reason="learner exercises: run with LEARNER=1")


def test_lesson_1_heights_are_measured():
    assert my_site.SIK_HEIGHT_AIRCRAFT_M and 0.05 <= my_site.SIK_HEIGHT_AIRCRAFT_M <= 3
    assert my_site.SIK_HEIGHT_LAPTOP_M and 0.05 <= my_site.SIK_HEIGHT_LAPTOP_M <= 3


def test_lesson_1_sik_table_is_plausible_if_present():
    table = my_site.SIK_RSSI_TABLE
    if not table:
        pytest.skip("no Module 2 table entered")
    assert 2 <= len(table) <= 6 and all(0 < r <= 255 for r in table)
    assert table[0] > table[-1], "the 1 m reading should be the strongest"


def test_lesson_2_preset_is_a_real_preset():
    assert my_site.PRESET is not None and my_site.PRESET.upper() in lora.PRESETS


def test_lesson_4_notice_interval_keeps_airtime_at_5_percent_or_less():
    assert my_site.PRESET is not None and my_site.NOTIFY_MIN_INTERVAL_S is not None
    t = lora.text_airtime_s(my_site.NOTIFY_TEXT_BYTES, my_site.PRESET)
    assert my_site.NOTIFY_MIN_INTERVAL_S >= 10
    assert lora.duty_percent(2 * t, my_site.NOTIFY_MIN_INTERVAL_S) <= 5.0
