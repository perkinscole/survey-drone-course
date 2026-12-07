"""LEARNER EXERCISES. Skipped unless you ask for them:

    LEARNER=1 python3 -m pytest tests/test_learner_exercises.py -v

They fail until you finish the TODO(learner) items in learner_exercises.py.
"""

import os

import numpy as np
import pytest

import learner_exercises as lx
from detect.make_synthetic import make_tiles
from forest_sim.speed_limit import brake_test
from nav.dead_reckoning import integrate

pytestmark = pytest.mark.skipif(
    os.environ.get("LEARNER") != "1",
    reason="learner exercise: run with LEARNER=1 after finishing the TODO(learner) items",
)


def test_max_safe_speed_agrees_with_the_brake_test():
    v = lx.max_safe_speed_m_s(6.0, 2.0, 2.5, 0.3)
    assert 3.7 < v < 3.8
    assert brake_test(v - 0.05, 6.0, 2.5, 0.3) >= 2.0
    assert brake_test(v + 0.10, 6.0, 2.5, 0.3) < 2.0
    assert abs(lx.max_safe_speed_m_s(6.0, 2.0, 2.5, 0.0) - (2 * 2.5 * 4.0) ** 0.5) < 1e-6


def test_seconds_until_drift_agrees_with_integration():
    s = lx.seconds_until_drift(5.0, 0.05)
    assert 14.0 < s < 14.3
    t = np.arange(0, 20, 0.01)
    p, _ = integrate(t, np.full_like(t, 0.05), np.zeros_like(t), np.zeros_like(t))
    assert abs(p[int(s * 100), 0] - 5.0) < 0.1


def test_reed_feature_ranks_reed_above_the_rest():
    tiles, y, *_ = make_tiles()
    score = np.array([float(lx.reed_feature(t)) for t in tiles])
    reed, rest = score[y == 1], score[y == 0]
    wins = (reed[:, None] > rest[None, :]).mean()
    assert wins >= 0.75, f"your feature ranks reed above not-reed {wins:.0%} of the time"
    # Not brightness in disguise: the ranking must survive a darker day.
    dark = np.array([float(lx.reed_feature((t * 0.6).astype(np.uint8))) for t in tiles])
    wins_dark = (dark[y == 1][:, None] > score[y == 0][None, :]).mean()
    assert wins_dark >= 0.65, "your feature changes too much with the light level"
