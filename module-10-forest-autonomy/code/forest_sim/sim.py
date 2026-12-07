"""Fly one planner through one forest and measure what happened."""

from dataclasses import dataclass

import numpy as np

from .forest import VEHICLE_RADIUS_M, clearance


@dataclass
class Result:
    reached_goal: bool
    collided: bool
    time_s: float
    path_length_m: float
    closest_approach_m: float  # from the vehicle's edge to the nearest trunk surface
    track: np.ndarray
    stuck: bool = False  # stopped for stuck_after_s with the goal not reached

    @property
    def success(self):
        return self.reached_goal and not self.collided


def fly(forest, planner, v_max=2.0, a_max=3.0, dt=0.05, timeout_s=180.0,
        vehicle_radius=VEHICLE_RADIUS_M, latency_s=0.0, stop_on_collision=True,
        stuck_after_s=5.0):
    """The vehicle is a point with a speed limit and an acceleration limit.
    It cannot change its velocity faster than a_max, which is what makes
    speed dangerous: turning and braking both take distance.

    latency_s delays every planner command, as sensing and computing do.
    A vehicle that sits still for stuck_after_s is counted as stuck, and the
    run ends: a real aircraft in that state is burning battery in a dead end.
    """
    planner.reset(forest)
    p = forest.start.astype(float).copy()
    v = np.zeros(2)
    track = [p.copy()]
    closest = clearance(forest, p) - vehicle_radius
    length = 0.0
    t = 0.0
    collided = False
    reached = False
    stuck = False
    still_s = 0.0
    delay_steps = int(round(latency_s / dt))
    queue = [np.zeros(2)] * delay_steps
    while t < timeout_s:
        queue.append(np.asarray(planner.command(forest, p, v, v_max), dtype=float))
        want = queue.pop(0)
        dv = want - v
        n = float(np.linalg.norm(dv))
        if n > a_max * dt:
            dv *= a_max * dt / n
        v = v + dv
        step = v * dt
        p = p + step
        p[0] = min(max(p[0], 0.0), forest.width)
        length += float(np.linalg.norm(step))
        t += dt
        track.append(p.copy())
        c = clearance(forest, p) - vehicle_radius
        closest = min(closest, c)
        if c < 0.0:
            collided = True
            if stop_on_collision:
                break
        if np.linalg.norm(forest.goal - p) < 1.0:
            reached = True
            break
        still_s = still_s + dt if np.linalg.norm(v) < 0.05 and t > 1.0 else 0.0
        if still_s >= stuck_after_s:
            stuck = True
            break
    return Result(reached, collided, t, length, closest, np.array(track), stuck)
