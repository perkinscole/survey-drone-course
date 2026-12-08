"""Dead reckoning for a rover with one encoder per side.

Dead reckoning means working out where you are from where you started and
how the wheels have turned since, with no outside position fix. Calculus
would write this as an integral. Here it is a loop of small steps: each step
assumes the rover moved along a short straight line.

Frame: x and y in meters on the ground, heading in radians, counterclockwise
from the x axis. A positive turn is to the left.
"""

import math
from dataclasses import dataclass


@dataclass
class Pose:
    x: float = 0.0
    y: float = 0.0
    heading: float = 0.0  # radians

    @property
    def heading_deg(self):
        return math.degrees(self.heading)


def wrap(angle):
    """Fold any angle into -pi to +pi."""
    return (angle + math.pi) % (2.0 * math.pi) - math.pi


def ticks_to_m(ticks, wheel_diameter_m, ticks_per_rev):
    """distance = ticks / ticks per turn x pi x wheel diameter"""
    return ticks / ticks_per_rev * math.pi * wheel_diameter_m


def step_pose(pose, d_left, d_right, track_width_m, d_heading=None):
    """Advance a pose by one small step.

    d_left and d_right are the distances each side rolled, in meters, signed.
    If d_heading is given (from a gyro) it replaces the heading change the
    encoders imply. The move is made along the middle heading of the step.
    """
    d = (d_left + d_right) / 2.0
    if d_heading is None:
        d_heading = (d_right - d_left) / track_width_m
    mid = pose.heading + d_heading / 2.0
    return Pose(pose.x + d * math.cos(mid), pose.y + d * math.sin(mid), wrap(pose.heading + d_heading))


def distance(a, b):
    return math.hypot(a.x - b.x, a.y - b.y)


def bearing_to(pose, x, y):
    """Turn needed, in radians, to face the point (x, y)."""
    return wrap(math.atan2(y - pose.y, x - pose.x) - pose.heading)


class Odometer:
    """Keeps the rover's own estimate of where it is.

    The encoders in this build cannot tell forward from backward, so the
    caller passes the direction each side was COMMANDED to turn. That is an
    assumption, and Build Session A shows what happens when it is wrong.
    """

    def __init__(self, cfg, pose=None):
        self.cfg = cfg
        self.pose = pose or Pose()
        self.total_m = 0.0
        self.gyro_bias_dps = 0.0
        self._last = None

    def reset_ticks(self, ticks):
        self._last = tuple(ticks)

    def update(self, ticks, sign_left, sign_right, gyro_dps=None, dt=0.0):
        if self._last is None:
            self._last = tuple(ticks)
        dl = (ticks[0] - self._last[0]) * self.cfg.m_per_tick * sign_left
        dr = (ticks[1] - self._last[1]) * self.cfg.m_per_tick * sign_right
        self._last = tuple(ticks)
        if self.cfg.use_gyro and gyro_dps is not None:
            d_heading = math.radians(gyro_dps - self.gyro_bias_dps) * dt
        else:
            # Four fixed wheels must skid sideways to turn, so the rover turns
            # less than the encoders imply. turn_scrub is the measured ratio.
            d_heading = (dr - dl) / self.cfg.track_width_m * self.cfg.turn_scrub
        self.pose = step_pose(self.pose, dl, dr, self.cfg.track_width_m, d_heading)
        self.total_m += abs(dl + dr) / 2.0
        return self.pose
