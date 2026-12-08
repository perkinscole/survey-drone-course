"""Fault protection: monitors that watch, and responses that act.

A monitor is a rule that reads sensors and says "tripped" or "fine". A
response is what the rover does about it. Flight software keeps the two
apart so that the list can be reviewed as a table. This rover has nine
monitors and two responses:

  DRIVE_INHIBIT  stop, refuse every later driving command in this sequence,
                 carry on with commands that do not move the rover.
  SAFE_MODE      stop, drop the rest of the sequence, keep reporting, and
                 run nothing new until the ground sends RESUME.

Each monitor must stay tripped for a persistence time before it acts, so
that one bad reading does not end a sol.
"""

from dataclasses import dataclass

DRIVE_INHIBIT = "DRIVE_INHIBIT"
SAFE_MODE = "SAFE_MODE"

# name: (code sent in telemetry, response, persistence in seconds)
MONITORS = {
    "STALL":        (1, SAFE_MODE, None),      # persistence comes from cfg.stall_seconds
    "TILT":         (2, SAFE_MODE, 0.3),
    "BATTERY_LOW":  (3, SAFE_MODE, 2.0),
    "CMD_TIMEOUT":  (4, SAFE_MODE, 0.0),
    "SONAR_LOST":   (5, DRIVE_INHIBIT, 0.5),
    "NO_PATH":      (6, DRIVE_INHIBIT, 0.0),
    "HAZARD_STOP":  (7, DRIVE_INHIBIT, 0.0),
    "BAD_SEQUENCE": (8, SAFE_MODE, 0.0),
    "OFF_COURSE":   (9, SAFE_MODE, 0.5),
}
OFF_COURSE_DEG = 30.0
FAULT_NAMES = {v[0]: k for k, v in MONITORS.items()}


@dataclass
class Trip:
    name: str
    response: str
    detail: float = 0.0


class Persistence:
    """True only after `condition` has held for `seconds` without a break."""

    def __init__(self, seconds):
        self.seconds = seconds
        self.since = None

    def update(self, condition, now):
        if not condition:
            self.since = None
            return False
        if self.since is None:
            self.since = now
        return now - self.since >= self.seconds


class FaultProtection:
    def __init__(self, cfg):
        self.cfg = cfg
        self.stall = Persistence(cfg.stall_seconds)
        self.tilt = Persistence(MONITORS["TILT"][2])
        self.battery = Persistence(MONITORS["BATTERY_LOW"][2])
        self.sonar = Persistence(MONITORS["SONAR_LOST"][2])
        self.course = Persistence(MONITORS["OFF_COURSE"][2])

    def check(self, now, sensors, stalled, driving, heading_error_deg=0.0):
        """Called every control step. Returns a Trip or None.
        stalled: a side is commanded to turn and its encoder did not count.
        driving: the rover is commanded straight ahead or straight back.
        heading_error_deg: how far the heading is from the one being held."""
        if self.tilt.update(abs(sensors["tilt_deg"]) > self.cfg.tilt_limit_deg, now):
            return Trip("TILT", SAFE_MODE, sensors["tilt_deg"])
        if self.battery.update(sensors["battery_v"] < self.cfg.battery_low_v, now):
            return Trip("BATTERY_LOW", SAFE_MODE, sensors["battery_v"])
        if self.stall.update(stalled, now):
            return Trip("STALL", SAFE_MODE)
        if self.course.update(driving and abs(heading_error_deg) > OFF_COURSE_DEG, now):
            return Trip("OFF_COURSE", SAFE_MODE, heading_error_deg)
        if self.sonar.update(driving and sensors["range_m"] is None, now):
            return Trip("SONAR_LOST", DRIVE_INHIBIT)
        return None
