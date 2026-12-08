"""LEARNER EXERCISES. Skipped unless you ask for them:

    LEARNER=1 python3 -m pytest tests/test_learner_exercises.py -v

They fail until you finish the TODO(learner) items in learner_exercises.py.
"""

import os

import pytest

import learner_exercises as lx
from roverlab import budget, mobility
from roverlab.fault import Persistence

pytestmark = pytest.mark.skipif(
    os.environ.get("LEARNER") != "1",
    reason="learner exercise: run with LEARNER=1 after finishing the TODO(learner) items",
)


def test_lesson_1_max_slope_is_the_lower_limit():
    stall = 0.6 * mobility.KGCM_TO_NM
    assert abs(lx.max_slope_deg(0.75, 0.063, 4, stall, 0.4) - 21.8) < 0.2
    assert abs(lx.max_slope_deg(0.75, 0.063, 4, stall, 0.9) - mobility.torque_limited_slope_deg(0.75, 0.063, 4, stall)) < 0.2


def test_lesson_2_ticks_for_distance():
    assert lx.ticks_for_distance(1.0, 0.063, 20) == 101
    assert lx.ticks_for_distance(0.0, 0.063, 20) == 0
    assert isinstance(lx.ticks_for_distance(2.5, 0.063, 20), int)


def test_lesson_3_plans_per_window():
    assert lx.plans_per_window(3600, 60, 200, 100, 240, 90) == 6
    assert lx.plans_per_window(3600, 60, 200, 100, 1320, 90) == 1
    one = budget.cycle_seconds(60, 200, 100, 240, 90)
    assert lx.plans_per_window(one - 1, 60, 200, 100, 240, 90) == 0


def test_lesson_4_should_trip_matches_the_rover():
    spike = [(0.0, 1), (0.1, 40), (0.2, 1), (0.3, 1)]
    steady = [(0.0, 1), (0.1, 40), (0.2, 41), (0.3, 40), (0.4, 39), (0.5, 40)]
    gap = [(0.0, 40), (0.1, 40), (0.2, 1), (0.3, 40), (0.4, 40), (0.5, 1)]
    for samples, want in ((spike, False), (steady, True), (gap, False)):
        assert lx.should_trip(samples, 25, 0.3) is want
        p = Persistence(0.3)
        assert any(p.update(v > 25, t) for t, v in samples) is want
