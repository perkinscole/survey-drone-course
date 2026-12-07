"""Measure the planner under test on forests of thin and thick trees.

    python3 -m fault_hunt.hunt_planner            the planner with the planted fault
    python3 -m fault_hunt.hunt_planner --good     the module's own planner, for comparison

The requirement: the gap between the vehicle's edge and any trunk never goes
below the planner's margin (0.5 m), less 0.05 m for grid rounding.
"""

import argparse

import numpy as np

from forest_sim.forest import VEHICLE_RADIUS_M, make_forest
from forest_sim.planners import GridAStar
from forest_sim.sim import fly

from .buggy_planner import BuggyAStar

MARGIN = 0.5


def closest_with_trunk(forest, track):
    """Smallest edge to trunk gap along a track, and the radius of the trunk
    it happened at."""
    t = forest.trunks
    d = np.hypot(track[:, None, 0] - t[None, :, 0], track[:, None, 1] - t[None, :, 1]) - t[None, :, 2]
    i, j = np.unravel_index(np.argmin(d), d.shape)
    return float(d[i, j] - VEHICLE_RADIUS_M), float(t[j, 2])


def measure(planner_cls, seeds=12, density=500, r_min=0.05, r_max=0.45):
    rows = []
    for s in range(seeds):
        f = make_forest(density, s, r_min=r_min, r_max=r_max)
        res = fly(f, planner_cls(margin=MARGIN))
        gap, r = closest_with_trunk(f, res.track)
        rows.append((s, res.success, gap, r))
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--good", action="store_true")
    a = ap.parse_args(argv)
    rows = measure(GridAStar if a.good else BuggyAStar)
    print("forest  reached  closest gap m  radius of that trunk m")
    for s, ok, gap, r in rows:
        flag = "" if gap >= MARGIN - 0.05 else "   <-- inside the margin"
        print(f"{s:6d}  {'yes' if ok else 'no ':>7}  {gap:13.2f}  {r:22.2f}{flag}")
    bad = sum(1 for _, _, gap, _ in rows if gap < MARGIN - 0.05)
    print(f"{bad} of {len(rows)} flights went inside the {MARGIN} m margin")


if __name__ == "__main__":
    main()
