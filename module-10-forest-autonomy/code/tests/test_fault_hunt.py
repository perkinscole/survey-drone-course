"""The first three tests prove the planted faults are really there.
The last three are yours: they pass once you have fixed each fault.

    LEARNER=1 python3 -m pytest tests/test_fault_hunt.py -q
"""

import os

import pytest

from avoid.stop_model import simulate
from fault_hunt import leaky_eval
from fault_hunt.buggy_planner import BuggyAStar
from fault_hunt.hunt_planner import MARGIN, measure
from forest_sim.planners import GridAStar

learner = pytest.mark.skipif(os.environ.get("LEARNER") != "1",
                             reason="run with LEARNER=1 after fixing the planted faults")
planted = pytest.mark.skipif(os.environ.get("LEARNER") == "1",
                             reason="checks that the faults are planted. Skipped once you start fixing them")


def test_good_planner_keeps_its_margin_around_thick_trunks():
    assert all(gap >= MARGIN - 0.05 for _, _, gap, _ in measure(GridAStar, seeds=6))


@planted
def test_planner_fault_is_planted():
    rows = measure(BuggyAStar, seeds=6)
    assert all(ok for _, ok, _, _ in rows)                       # it never crashes
    assert sum(gap < MARGIN - 0.05 for _, _, gap, _ in rows) >= 4  # but it breaks the margin


@planted
def test_leak_is_planted():
    p, r, *_ = leaky_eval.score()
    assert p > 0.97 and r > 0.97


def test_units_fault_in_the_rehearsal_model():
    assert simulate(fault="units").hit and not simulate(fault="none").hit


@learner
def test_planner_fixed():
    assert all(gap >= MARGIN - 0.05 for _, _, gap, _ in measure(BuggyAStar, seeds=12))


@learner
def test_leak_fixed():
    p, r, *_ = leaky_eval.score()
    assert p < 0.95 and r < 0.95, "still too good to be true for sites the model never saw"
    assert p > 0.6 and r > 0.6, "now it is worse than the module's own location split: check what you train on"
