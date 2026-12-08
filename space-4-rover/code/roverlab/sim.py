"""A simulated rover with the same five methods as the real one.

The executive (roverlab/executive.py) cannot tell this from the hardware
driver. That is the point: every sequence runs here before it runs on the
rover. It is a teaching model, not a physics engine. What it does model is
what makes dead reckoning go wrong: wheels of slightly different size, slip,
turns that scrub, a gyro with a bias, and things in the way.
"""

import math
import random
from dataclasses import dataclass, field

from .odometry import Pose, wrap

ROVER_RADIUS_M = 0.12  # half the diagonal of a 200 x 150 mm deck, rounded up


@dataclass
class World:
    """Flat ground with round obstacles. Each obstacle is (x, y, radius)."""
    obstacles: list = field(default_factory=list)
    stuck_zones: list = field(default_factory=list)   # (x, y, radius): wheels spin, rover does not move
    tilt_zones: list = field(default_factory=list)    # (x, y, radius, tilt in degrees)

    def in_zone(self, zones, x, y):
        for z in zones:
            if math.hypot(x - z[0], y - z[1]) <= z[2]:
                return z
        return None


class SimRover:
    """Truth is kept here. The executive never reads it. Tests and the
    mission report do, through truth_pose()."""

    def __init__(self, cfg, world=None, start=None, seed=1, slip=0.03, left_gain=1.0,
                 right_gain=1.0, gyro_bias_dps=0.4, gyro_noise_dps=0.2, gyro_scale=1.02, faults=None):
        self.cfg = cfg
        self.world = world or World()
        self.truth = start or Pose()
        self.slip = slip
        self.gain = (left_gain, right_gain)
        self.gyro_bias_dps = gyro_bias_dps
        self.gyro_noise_dps = gyro_noise_dps
        self.gyro_scale = gyro_scale  # a real gyro reads a percent or two high or low
        self.faults = set(faults or [])
        self.rng = random.Random(seed)
        self.t = 0.0
        self.cmd = (0.0, 0.0)
        self._ticks = [0.0, 0.0]
        self._yaw_rate = 0.0
        self.used_wh = 0.0
        self.drive_seconds = 0.0
        self.blocked = False

    # The five hardware methods.
    def now(self):
        return self.t

    def set_motors(self, left, right):
        self.cmd = (max(-1.0, min(1.0, left)), max(-1.0, min(1.0, right)))

    def read_ticks(self):
        left = 0 if "encoder_dead_left" in self.faults else int(self._ticks[0])
        right = 0 if "encoder_dead_right" in self.faults else int(self._ticks[1])
        return left, right

    def read_sensors(self):
        """Returns a dict: range_m (None if the sonar gave nothing), gyro_dps,
        tilt_deg, battery_v."""
        zone = self.world.in_zone(self.world.tilt_zones, self.truth.x, self.truth.y)
        gyro = self._yaw_rate * self.gyro_scale + self.gyro_bias_dps + self.rng.gauss(0.0, self.gyro_noise_dps)
        if "gyro_sign" in self.faults:
            gyro = -gyro
        return {
            "range_m": None if "sonar_dead" in self.faults else self._range(),
            "gyro_dps": gyro,
            "tilt_deg": zone[3] if zone else 0.0,
            "battery_v": 3.0 if "battery_low" in self.faults else 5.2 - 0.8 * min(1.0, self.used_wh / self.cfg.battery_wh),
            # 0.16 A per running motor is Adafruit's no-load figure for this motor. Four motors.
            "motor_current_a": 0.64 * (abs(self.cmd[0]) + abs(self.cmd[1])) / 2.0,
        }

    def advance(self, dt):
        """Let dt seconds pass. On the real rover this is time.sleep(dt)."""
        cl, cr = self.cmd
        if "motor_reversed_left" in self.faults:
            cl = -cl
        if "motor_reversed_right" in self.faults:
            cr = -cr
        vl = cl * self.cfg.max_speed_m_s * self.gain[0]
        vr = cr * self.cfg.max_speed_m_s * self.gain[1]
        stuck = self.world.in_zone(self.world.stuck_zones, self.truth.x, self.truth.y) is not None
        v = 0.0 if stuck else (vl + vr) / 2.0 * (1.0 - self.slip)
        yaw = 0.0 if stuck else (vr - vl) / self.cfg.track_width_m * self.cfg.turn_scrub
        nx = self.truth.x + v * dt * math.cos(self.truth.heading + yaw * dt / 2.0)
        ny = self.truth.y + v * dt * math.sin(self.truth.heading + yaw * dt / 2.0)
        self.blocked = self._hits(nx, ny) and (
            not self._hits(self.truth.x, self.truth.y) or self._closer(nx, ny))
        if self.blocked:
            # Pressed against something solid: the wheels stall and the encoders stop.
            self._yaw_rate = 0.0
        else:
            self.truth = Pose(nx, ny, wrap(self.truth.heading + yaw * dt))
            self._yaw_rate = math.degrees(yaw)
            per_m = self.cfg.ticks_per_rev / (math.pi * self.cfg.wheel_diameter_m)
            self._ticks[0] += abs(vl) * dt * per_m
            self._ticks[1] += abs(vr) * dt * per_m
        moving = abs(cl) + abs(cr) > 0.0
        self.used_wh += (self.cfg.drive_power_w if moving else self.cfg.idle_power_w) * dt / 3600.0
        self.drive_seconds += dt if moving else 0.0
        self.t += dt

    # Not part of the hardware interface.
    def truth_pose(self):
        return self.truth

    def _hits(self, x, y):
        return any(math.hypot(x - ox, y - oy) < r + ROVER_RADIUS_M for ox, oy, r in self.world.obstacles)

    def _closer(self, x, y):
        def nearest(px, py):
            return min(math.hypot(px - ox, py - oy) - r for ox, oy, r in self.world.obstacles)
        return nearest(x, y) < nearest(self.truth.x, self.truth.y)

    def _range(self):
        """Three rays stand in for the sonar's cone of about 15 degrees each side."""
        best = self.cfg.sonar_max_m
        for off in (-0.2, 0.0, 0.2):
            a = self.truth.heading + off
            dx, dy = math.cos(a), math.sin(a)
            for ox, oy, r in self.world.obstacles:
                fx, fy = ox - self.truth.x, oy - self.truth.y
                along = fx * dx + fy * dy
                if along <= 0:
                    continue
                across2 = fx * fx + fy * fy - along * along
                if across2 > r * r:
                    continue
                best = min(best, along - math.sqrt(r * r - across2))
        if best >= self.cfg.sonar_max_m:
            return self.cfg.sonar_max_m
        return max(0.02, best + self.rng.gauss(0.0, 0.005))
