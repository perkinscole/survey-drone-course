"""Every number that describes YOUR rover, in one place.

The defaults are placeholders that make the simulator behave like a small
four wheel rover on gearbox motors. Lesson 1 and Lesson 2 have you measure
your own values and save them to rover_config.json. A wrong value here is
one of the Build Session A faults, so treat this file as part of the build.
"""

import json
import math
from dataclasses import asdict, dataclass, fields


@dataclass
class RoverConfig:
    # Mechanical. Measure each of these on your own rover.
    wheel_diameter_m: float = 0.063      # across the tread, with a ruler
    track_width_m: float = 0.150         # center of left tread to center of right
    ticks_per_rev: int = 20              # slots you count on the encoder disc
    mass_kg: float = 0.75                # whole rover on the kitchen scale
    max_speed_m_s: float = 0.40          # measured in Lesson 1 at full command
    turn_scrub: float = 0.60             # measured in Lesson 2: turn you get / turn the encoders claim

    # Driving behavior.
    drive_command: float = 0.6           # motor command for straight driving, 0 to 1
    turn_command: float = 0.6            # motor command for turning on the spot
    use_gyro: bool = True                # heading from the gyro (True) or from the encoders (False)
    waypoint_tolerance_m: float = 0.10

    # Hazards.
    stop_distance_m: float = 0.25        # never drive closer than this to anything the sonar sees
    avoid_distance_m: float = 0.45       # GOTO starts going around at this range
    sonar_max_m: float = 2.5
    max_avoid_attempts: int = 8

    # Fault protection limits.
    tilt_limit_deg: float = 25.0
    battery_low_v: float = 4.4           # four NiMH cells at 1.1 V each
    stall_seconds: float = 1.0           # motors commanded with no encoder ticks for this long
    command_time_factor: float = 3.0     # a command may take this many times its estimate

    # Sequence limits enforced on the ground AND on the rover.
    max_drive_m: float = 5.0
    max_site_m: float = 30.0
    max_wait_s: float = 600.0

    # Power, for the sol budget. Measure them in Lesson 3.
    idle_power_w: float = 1.5            # computer and sensors, standing still
    drive_power_w: float = 3.5           # everything, while driving
    battery_wh: float = 18.5             # 5000 mAh x 3.7 V cell inside a USB power bank

    @property
    def wheel_circumference_m(self):
        return math.pi * self.wheel_diameter_m

    @property
    def m_per_tick(self):
        return self.wheel_circumference_m / self.ticks_per_rev

    def save(self, path):
        with open(path, "w") as f:
            json.dump(asdict(self), f, indent=1)

    @classmethod
    def load(cls, path):
        with open(path) as f:
            raw = json.load(f)
        known = {f.name for f in fields(cls)}
        unknown = sorted(set(raw) - known)
        if unknown:
            raise ValueError(f"{path}: unknown setting(s) {unknown}")
        return cls(**raw)
