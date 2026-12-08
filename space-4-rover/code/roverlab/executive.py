"""The on-board executive: runs one uplinked sequence, alone.

Nobody is watching while this runs. It reads the encoders, the gyro and the
sonar, keeps its own position estimate, goes around hazards when the command
allows it, and hands control to fault protection when a monitor trips. All
it keeps is what will fit in the downlink: events, a track and science data.
"""

import math
from dataclasses import dataclass, field

from . import fault
from .odometry import Odometer, Pose, bearing_to, wrap
from .sequence import estimate_seconds, validate

DT = 0.05  # control step in seconds
LOOKAHEAD_M = 0.40       # GOTO checks this far ahead against remembered hazards
KEEPOUT_M = 0.38         # radius of the keep-out circle around each remembered hazard
MIN_TURN_COMMAND = 0.30  # gearbox motors do not move below about this command

EVENT_CODES = {
    "SEQ_START": 1, "CMD_START": 2, "CMD_DONE": 3, "CMD_SKIPPED": 4, "HAZARD": 5, "AVOID": 6,
    "WAYPOINT": 7, "FAULT": 8, "SAFE_MODE": 9, "SEQ_DONE": 10, "SCAN": 11, "PHOTO": 12,
    "REJECTED": 13, "RESUMED": 14,
}
EVENT_NAMES = {v: k for k, v in EVENT_CODES.items()}


@dataclass
class SolResult:
    seq_id: int = 0
    commands_total: int = 0
    commands_done: int = 0
    mode: str = "NOMINAL"
    fault: str = ""
    events: list = field(default_factory=list)   # (seconds since start, event name, value)
    track: list = field(default_factory=list)    # (x, y) the rover BELIEVES, every 0.5 s of motion
    hazards: list = field(default_factory=list)  # (x, y) where the sonar saw something
    scans: list = field(default_factory=list)    # each a list of ranges in meters
    photos: list = field(default_factory=list)
    pose: Pose = field(default_factory=Pose)
    odometer_m: float = 0.0
    battery_v: float = 0.0
    seconds: float = 0.0


def _point_to_segment(px, py, ax, ay, bx, by):
    """Shortest distance from point P to the segment from A to B."""
    dx, dy = bx - ax, by - ay
    length2 = dx * dx + dy * dy
    t = 0.0 if length2 == 0 else max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / length2))
    return math.hypot(px - (ax + t * dx), py - (ay + t * dy))


class _Stop(Exception):
    def __init__(self, trip):
        self.trip = trip


class Executive:
    def __init__(self, hw, cfg, pose=None, camera=None):
        self.hw = hw
        self.cfg = cfg
        self.odo = Odometer(cfg, pose)
        self.fp = fault.FaultProtection(cfg)
        self.camera = camera
        self.mode = "NOMINAL"      # or "SAFE"
        self.fault = ""
        self.sensors = hw.read_sensors()
        self.hazard_map = []       # (x, y) of everything the sonar has stopped for, kept across sols
        self.href = self.odo.pose.heading  # the heading the rover is trying to hold
        self.deadline = float("inf")
        self._last_track_t = -1.0

    # Ground commands that are not sequences.
    def resume(self):
        """The only way out of safe mode."""
        self.mode, self.fault = "NOMINAL", ""
        self.fp = fault.FaultProtection(self.cfg)

    def calibrate_gyro(self, seconds=1.0):
        """Average the gyro while standing still. What it reads then is bias."""
        total, n = 0.0, 0
        self.hw.set_motors(0, 0)
        while n * DT < seconds:
            self.hw.advance(DT)
            total += self.hw.read_sensors()["gyro_dps"]
            n += 1
        self.odo.gyro_bias_dps = total / n

    def run(self, seq):
        r = SolResult(seq_id=seq.seq_id, commands_total=len(seq.commands))
        self.r, self.t0 = r, self.hw.now()
        self.odo.reset_ticks(self.hw.read_ticks())
        if self.mode == "SAFE":
            self._event("REJECTED", seq.seq_id)
            return self._finish()
        problems = validate(seq, self.cfg)
        if problems:
            self._enter_safe(fault.Trip("BAD_SEQUENCE", fault.SAFE_MODE))
            return self._finish()
        self._event("SEQ_START", seq.seq_id)
        self.calibrate_gyro()
        self.href = self.odo.pose.heading
        budgets = estimate_seconds(seq, self.cfg)
        drive_inhibit = False
        for i, cmd in enumerate(seq.commands, 1):
            moves = cmd.op in ("DRIVE", "TURN", "GOTO", "SCAN")
            if drive_inhibit and moves:
                self._event("CMD_SKIPPED", i)
                continue
            self._event("CMD_START", i)
            self.deadline = self.hw.now() + budgets[i - 1] * self.cfg.command_time_factor + 5.0
            try:
                getattr(self, "_do_" + cmd.op.lower())(*cmd.args)
            except _Stop as stop:
                self._halt()
                self._event("FAULT", fault.MONITORS[stop.trip.name][0])
                if stop.trip.response == fault.SAFE_MODE:
                    self._enter_safe(stop.trip)
                    break
                drive_inhibit = True
                self.fault = stop.trip.name
                continue
            r.commands_done += 1
            self._event("CMD_DONE", i)
        self._halt()
        if self.mode != "SAFE":
            self._event("SEQ_DONE", r.commands_done)
        return self._finish()

    # Commands.
    def _do_drive(self, meters):
        self._drive(meters, stop_for_hazard=True)

    def _do_turn(self, degrees):
        self._turn(math.radians(degrees))

    def _do_wait(self, seconds):
        end = self.hw.now() + seconds
        while self.hw.now() < end:
            self._step(0, 0)

    def _do_scan(self, n):
        ranges = []
        for _ in range(int(n)):
            self._settle()
            reading = self.sensors["range_m"]
            ranges.append(self.cfg.sonar_max_m if reading is None else reading)
            self._turn(2.0 * math.pi / int(n))
        self.r.scans.append(ranges)
        self._event("SCAN", len(ranges))

    def _do_setpose(self, x, y, heading_deg):
        """A position fix worked out on the ground. It replaces the rover's own
        estimate. The hazard map is kept: it was built in the old estimate's
        frame, so a large fix leaves it slightly out of place."""
        self.odo.pose = Pose(x, y, math.radians(heading_deg))
        self.href = self.odo.pose.heading

    def _do_photo(self):
        name = self.camera(len(self.r.photos)) if self.camera else ""
        self.r.photos.append(name)
        self._event("PHOTO", 1 if name else 0)

    def _do_goto(self, gx, gy):
        """Drive to a waypoint in steps, going around what the sonar finds.

        Each hazard the sonar reports is remembered as a point with a keep-out
        circle around it. Before each step the rover picks the heading nearest
        to the goal whose next short stretch stays out of every circle. The
        sonar looks along a narrow cone, narrower than the rover is wide, so
        without the remembered circles the rover would clip the side of
        something it had just turned away from.
        """
        cfg, attempts = self.cfg, 0
        while True:
            pose = self.odo.pose
            dist = math.hypot(gx - pose.x, gy - pose.y)
            if dist <= cfg.waypoint_tolerance_m:
                self._event("WAYPOINT", round(dist * 100))
                return
            offset = self._clear_offset(bearing_to(pose, gx, gy), min(LOOKAHEAD_M, dist))
            if offset is None or attempts > cfg.max_avoid_attempts:
                raise _Stop(fault.Trip("NO_PATH", fault.DRIVE_INHIBIT))
            turn = bearing_to(pose, gx, gy) + offset
            if abs(turn) > math.radians(4):
                self._turn_to(wrap(pose.heading + turn))
            self._settle()
            rng = self._range()
            if rng < min(cfg.avoid_distance_m, dist):
                attempts += 1
                self._note_hazard(rng)
                self._event("AVOID", attempts)
                continue
            self._drive(min(0.25, dist, rng - cfg.stop_distance_m), stop_for_hazard=False)

    def _clear_offset(self, bearing, length):
        """Smallest turn away from the goal bearing, in radians, whose next
        `length` meters stay outside every remembered keep-out circle."""
        p = self.odo.pose
        for deg in (0, 20, -20, 40, -40, 60, -60, 80, -80, 100, -100, 120, -120):
            h = p.heading + bearing + math.radians(deg)
            ex, ey = p.x + length * math.cos(h), p.y + length * math.sin(h)
            # A stretch is clear if it stays out of each circle. If the rover is
            # already inside one (it stops closer than the keep-out radius), the
            # stretch is clear if it does not go any deeper in.
            if all(_point_to_segment(hx, hy, p.x, p.y, ex, ey)
                   >= min(KEEPOUT_M, math.hypot(hx - p.x, hy - p.y) - 0.01) for hx, hy in self.hazard_map):
                return math.radians(deg)
        return None

    # Motion primitives.
    def _drive(self, meters, stop_for_hazard):
        if abs(meters) < 0.005:
            return
        sign = 1.0 if meters > 0 else -1.0
        start = self.odo.total_m
        base = self.cfg.drive_command
        while self.odo.total_m - start < abs(meters):
            if sign > 0 and self._range() < self.cfg.stop_distance_m:
                self._halt()
                self._note_hazard(self._range())
                if stop_for_hazard:
                    raise _Stop(fault.Trip("HAZARD_STOP", fault.DRIVE_INHIBIT))
                return
            err = wrap(self.href - self.odo.pose.heading)  # hold the commanded heading
            trim = max(-0.3, min(0.3, 2.0 * err))
            self._step(sign * base - trim, sign * base + trim, hold=True)
        self._halt()

    def _turn(self, radians):
        self._turn_to(wrap(self.href + radians))

    def _turn_to(self, heading):
        """Turn on the spot to an absolute heading. Because every turn aims at
        a heading and not at an amount, one sloppy turn does not carry into
        the next."""
        self.href = heading
        c = self.cfg.turn_command
        # One encoder tick changes the encoder heading by this much. Without a
        # gyro the rover cannot aim finer than that.
        tick_angle = self.cfg.m_per_tick / self.cfg.track_width_m
        tolerance = math.radians(2.0) if self.cfg.use_gyro else max(math.radians(2.0), tick_angle)
        while True:
            err = wrap(self.href - self.odo.pose.heading)
            if abs(err) < tolerance:
                break
            power = max(MIN_TURN_COMMAND, min(c, abs(err) * 0.8))
            sign = 1.0 if err > 0 else -1.0
            self._step(-sign * power, sign * power)
        self._halt()

    def _settle(self):
        for _ in range(4):
            self._step(0, 0)

    def _halt(self):
        self.hw.set_motors(0, 0)

    def _range(self):
        r = self.sensors["range_m"]
        return 0.0 if r is None else r  # no reading is treated as "something is there"

    def _step(self, left, right, hold=False):
        """One control step: command, wait, read, update the estimate, check monitors."""
        before = self.hw.read_ticks()
        self.hw.set_motors(left, right)
        self.hw.advance(DT)
        ticks = self.hw.read_ticks()
        self.sensors = s = self.hw.read_sensors()
        sl = 0 if left == 0 else (1 if left > 0 else -1)
        sr = 0 if right == 0 else (1 if right > 0 else -1)
        self.odo.update(ticks, sl, sr, s["gyro_dps"], DT)
        now = self.hw.now()
        moving = left != 0 or right != 0
        if moving and now - self._last_track_t >= 0.5:
            point = (round(self.odo.pose.x, 2), round(self.odo.pose.y, 2))
            if not self.r.track or self.r.track[-1] != point:
                self.r.track.append(point)
            self._last_track_t = now
        stalled = (left != 0 and ticks[0] == before[0]) or (right != 0 and ticks[1] == before[1])
        off = math.degrees(wrap(self.href - self.odo.pose.heading)) if hold else 0.0
        trip = self.fp.check(now, s, stalled, driving=hold, heading_error_deg=off)
        if trip is None and now > self.deadline:
            trip = fault.Trip("CMD_TIMEOUT", fault.SAFE_MODE)
        if trip:
            raise _Stop(trip)

    # Bookkeeping.
    def _note_hazard(self, rng):
        p = self.odo.pose
        point = (round(p.x + rng * math.cos(p.heading), 2), round(p.y + rng * math.sin(p.heading), 2))
        self.r.hazards.append(point)
        self.hazard_map.append(point)
        self._event("HAZARD", round(rng * 100))

    def _enter_safe(self, trip):
        self._halt()
        self.mode, self.fault = "SAFE", trip.name
        self._event("SAFE_MODE", fault.MONITORS[trip.name][0])

    def _event(self, name, value=0):
        self.r.events.append((round(self.hw.now() - self.t0, 1), name, int(value)))

    def _finish(self):
        r = self.r
        r.mode, r.fault = self.mode, self.fault
        r.pose, r.odometer_m = self.odo.pose, self.odo.total_m
        r.battery_v = self.hw.read_sensors()["battery_v"]
        r.seconds = self.hw.now() - self.t0
        return r
