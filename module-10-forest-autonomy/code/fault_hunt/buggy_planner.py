"""Build Session B, fault 1. A grid planner with ONE planted fault.

It plans, it flies, it reaches the goal, and it never crashes in the hunt
script. It still breaks a requirement. Find out which one, on which trees,
and why, by measurement first (python3 -m fault_hunt.hunt_planner) and by
reading this file second. Then fix it here and run:

    LEARNER=1 python3 -m pytest tests/test_fault_hunt.py -q
"""

import numpy as np

from forest_sim.planners import GridAStar


class BuggyAStar(GridAStar):
    name = "buggy"

    def blocked_grid(self, forest):
        nx = int(np.ceil(forest.width / self.cell))
        ny = int(np.ceil(forest.length / self.cell))
        xs = (np.arange(nx) + 0.5) * self.cell
        ys = (np.arange(ny) + 0.5) * self.cell
        gx, gy = np.meshgrid(xs, ys, indexing="ij")
        blocked = np.zeros((nx, ny), dtype=bool)
        grow = self.vehicle_radius + self.margin + self.cell * 0.71
        for x, y, r in forest.trunks:
            blocked |= np.hypot(gx - x, gy - y) <= grow
        return blocked
