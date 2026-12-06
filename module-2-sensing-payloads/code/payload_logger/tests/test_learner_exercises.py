"""LEARNER EXERCISES. Skipped unless you ask for them:

    LEARNER=1 python -m pytest tests/test_learner_exercises.py -v

They fail until you finish the TODO(learner) items in payload_logger/config.py.
Do the arithmetic on paper first (Lesson 2 and Lesson 4), then run these.
"""

import os

import pytest

from payload_logger import config, geo
from payload_logger.app import PayloadLogger
from payload_logger.camera import FakeCamera
from payload_logger.clock import SimClock
from payload_logger.csvlog import read_rows
from payload_logger.sources import SyntheticSource
from payload_logger.trigger import DistanceTrigger

pytestmark = pytest.mark.skipif(
    os.environ.get("LEARNER") != "1",
    reason="learner exercise: run with LEARNER=1 after finishing the TODO(learner) items in config.py",
)

FOOTPRINT = geo.footprint_m(config.SURVEY_HEIGHT_M, config.ALONG_TRACK_PX, config.PIXEL_PITCH_M, config.FOCAL_LENGTH_M)


def test_trigger_distance_holds_mr5_in_the_worst_case(tmp_path):
    d = config.trigger_distance_m()
    clock = SimClock(wall_s=1804341600.0)
    src = SyntheticSource(clock=clock, length_m=600.0, speed_m_s=config.SURVEY_SPEED_M_S,
                          rate_hz=config.POSITION_RATE_HZ)
    logger = PayloadLogger(src, FakeCamera(), DistanceTrigger(d), str(tmp_path), clock=clock)
    logger.run()
    _, rows = read_rows(logger.csv_path)
    gaps = [float(r["dist_from_prev_m"]) for r in rows[1:]]
    worst = min(geo.overlap_fraction(g, FOOTPRINT) for g in gaps)
    assert worst >= config.FORWARD_OVERLAP, f"lowest overlap {worst:.1%} is under MR-5"


def test_trigger_distance_is_not_wasteful():
    # More than 80% overlap means a third more photos than MR-5 asks for.
    assert geo.overlap_fraction(config.trigger_distance_m(), FOOTPRINT) <= 0.80


def test_exposure_limit_is_one_pixel_of_blur():
    gsd = geo.gsd_m(config.SURVEY_HEIGHT_M, config.PIXEL_PITCH_M, config.FOCAL_LENGTH_M)
    limit = config.max_exposure_us()
    blur_px = config.SURVEY_SPEED_M_S * limit / 1e6 / gsd
    assert 0.9 <= blur_px <= 1.0, f"{limit} us gives {blur_px:.2f} pixels of blur"


def test_locked_camera_settings_are_filled_in():
    assert config.EXPOSURE_US is not None and config.EXPOSURE_US <= config.max_exposure_us()
    assert config.ANALOGUE_GAIN is not None and config.ANALOGUE_GAIN >= 1.0
    # 60 m away is 1/60 dioptre. Anything from 0 to 0.1 is focused far away.
    assert config.LENS_POSITION is not None and 0.0 <= config.LENS_POSITION <= 0.1
