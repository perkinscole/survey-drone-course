"""Pause, burst, resume: the decision logic, with no MAVLink and no camera in it.

Feed it a Snapshot of the vehicle on every tick. It returns a list of Actions.
companion.py turns Actions into MAVLink and camera calls. Because this file
does no I/O, test_state_machine.py can test every path in milliseconds.

What the logic may ever ask for:
    SetMode(hold mode)   stop and hold position at the current height
    SetMode("AUTO")      carry on with the mission
    StartBurst(n)        take n extra photos
    Log(text)

It never asks for a height change, a new waypoint, a landing or a disarm.
It never moves toward the thing it saw (MR-3 and MR-10).

The pilot always wins. If the observed flight mode is ever something this
logic did not ask for, or the enable switch is off, it goes to STOOD_DOWN and
sends nothing more until the aircraft has been disarmed.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class State(Enum):
    IDLE = "IDLE"                # not in a mission, nothing to do
    SURVEY = "SURVEY"            # in AUTO, watching photos
    PAUSING = "PAUSING"          # asked for the hold mode, waiting to see it
    SETTLING = "SETTLING"        # holding, waiting for the aircraft to stop
    BURST = "BURST"              # stopped, extra photos being taken
    RESUMING = "RESUMING"        # asked for AUTO, waiting to see it
    COOLDOWN = "COOLDOWN"        # back in AUTO, ignoring detections for a while
    STOOD_DOWN = "STOOD_DOWN"    # pilot or autopilot took over, or a limit was hit


@dataclass(frozen=True)
class Snapshot:
    mode: str
    armed: bool
    rel_alt_m: float
    groundspeed_ms: float
    enabled: bool                # the pilot's autonomy enable switch
    heartbeat_age_s: float = 0.0
    voltage_v: float = 16.0


@dataclass(frozen=True)
class SetMode:
    name: str


@dataclass(frozen=True)
class StartBurst:
    count: int
    event_id: int


@dataclass(frozen=True)
class Log:
    text: str


@dataclass(frozen=True)
class Config:
    hold_mode: str = "BRAKE"
    min_height_m: float = 50.0        # MR-3 floor. Lower only at the tarp test field
    burst_count: int = 5
    settle_speed_ms: float = 0.5
    mode_timeout_s: float = 5.0       # how long to wait to see a mode we asked for
    settle_timeout_s: float = 8.0
    burst_timeout_s: float = 15.0
    max_hold_s: float = 30.0          # longest total pause, whatever happens
    max_alt_drift_m: float = 3.0      # leave the pause if height moves this far
    cooldown_s: float = 20.0          # at 5 m/s this is 100 m, past the same target
    max_events_per_flight: int = 3    # battery budget, MR-7
    min_voltage_v: float = 14.8       # do not start a pause on a low pack
    max_heartbeat_age_s: float = 3.0


class PauseBurstResume:
    def __init__(self, config: Config = Config()):
        self.cfg = config
        self.state = State.IDLE
        self.events = 0
        self._t_state = 0.0
        self._t_pause = 0.0
        self._pause_alt = 0.0
        self._resume_retried = False
        self.reason = ""

    def _go(self, state: State, now: float, reason: str = "") -> None:
        self.state = state
        self._t_state = now
        self.reason = reason

    def tick(self, now: float, snap: Snapshot, candidate: bool = False,
             burst_done: bool = False) -> list:
        cfg = self.cfg
        st = self.state
        out: list = []

        def stand_down(reason: str) -> list:
            self._go(State.STOOD_DOWN, now, reason)
            return out + [Log(f"STAND DOWN: {reason}. No more commands this flight.")]

        # A disarm ends the flight and clears everything.
        if not snap.armed:
            if st != State.IDLE:
                self._go(State.IDLE, now)
                self.events = 0
                self._resume_retried = False
            return out
        if st == State.STOOD_DOWN:
            return out
        if not snap.enabled:
            return stand_down("enable switch is off")
        if snap.heartbeat_age_s > cfg.max_heartbeat_age_s:
            return stand_down("no heartbeat from the autopilot")

        in_dwell = now - self._t_state

        if st == State.IDLE:
            if snap.mode == "AUTO":
                self._go(State.SURVEY, now)
            return out

        if st in (State.SURVEY, State.COOLDOWN):
            if snap.mode != "AUTO":
                self._go(State.IDLE, now)      # mission ended, or the pilot changed mode
                return out
            if st == State.COOLDOWN:
                if in_dwell >= cfg.cooldown_s:
                    self._go(State.SURVEY, now)
                return out
            if not candidate:
                return out
            if self.events >= cfg.max_events_per_flight:
                return out + [Log("candidate ignored: event limit for this flight reached")]
            if snap.rel_alt_m < cfg.min_height_m:
                return out + [Log(f"candidate ignored: {snap.rel_alt_m:.0f} m is below the height floor")]
            if snap.voltage_v < cfg.min_voltage_v:
                return out + [Log(f"candidate ignored: pack at {snap.voltage_v:.1f} V")]
            self.events += 1
            self._t_pause = now
            self._pause_alt = snap.rel_alt_m
            self._resume_retried = False
            self._go(State.PAUSING, now)
            return out + [Log(f"event {self.events}: candidate at {snap.rel_alt_m:.0f} m, pausing"),
                          SetMode(cfg.hold_mode)]

        # From here on we are inside a pause that this logic started.
        expected = {State.PAUSING: ("AUTO", cfg.hold_mode), State.SETTLING: (cfg.hold_mode,),
                    State.BURST: (cfg.hold_mode,), State.RESUMING: (cfg.hold_mode, "AUTO")}[st]
        if snap.mode not in expected:
            return stand_down(f"mode is {snap.mode}, which this program did not ask for")

        def resume(why: str) -> list:
            self._go(State.RESUMING, now)
            return out + [Log(f"event {self.events}: {why}, resuming"), SetMode("AUTO")]

        if st == State.PAUSING:
            if snap.mode == cfg.hold_mode:
                self._go(State.SETTLING, now)
            elif in_dwell > cfg.mode_timeout_s:
                return stand_down(f"asked for {cfg.hold_mode} but the autopilot stayed in AUTO")
            return out

        if abs(snap.rel_alt_m - self._pause_alt) > cfg.max_alt_drift_m:
            return resume(f"height moved {snap.rel_alt_m - self._pause_alt:+.1f} m during the pause")
        if now - self._t_pause > cfg.max_hold_s and st != State.RESUMING:
            return resume("longest pause time reached")

        if st == State.SETTLING:
            if snap.groundspeed_ms <= cfg.settle_speed_ms:
                self._go(State.BURST, now)
                return out + [StartBurst(cfg.burst_count, self.events)]
            if in_dwell > cfg.settle_timeout_s:
                return resume("aircraft did not stop")
            return out

        if st == State.BURST:
            if burst_done:
                return resume("burst complete")
            if in_dwell > cfg.burst_timeout_s:
                return resume("burst timed out")
            return out

        if st == State.RESUMING:
            if snap.mode == "AUTO":
                self._go(State.COOLDOWN, now)
                return out + [Log(f"event {self.events}: back in AUTO")]
            if in_dwell > cfg.mode_timeout_s:
                if not self._resume_retried:
                    self._resume_retried = True
                    self._t_state = now
                    return out + [Log("AUTO not seen, asking once more"), SetMode("AUTO")]
                return stand_down(f"could not return to AUTO. Aircraft is holding in {cfg.hold_mode}. "
                                  "Pilot: take over")
            return out
        return out


@dataclass
class SafetyMonitor:
    """A second, much simpler check between the logic above and the autopilot.

    It knows nothing about detections or states. It only knows which commands
    this component is ever allowed to send and when. If a bug in the state
    machine, or in your later changes to it, asks for anything else, the
    monitor drops it and says so. This is the "run-time assurance" pattern in
    the Lesson 4 industry note.
    """
    hold_mode: str = "BRAKE"
    min_height_m: float = 50.0
    max_mode_commands: int = 12       # per flight, about 3 events with one retry each
    sent: int = 0
    we_paused: bool = False
    refused: list = field(default_factory=list)

    def filter(self, actions: list, snap: Snapshot) -> list:
        if not snap.armed:
            self.sent = 0
            self.we_paused = False
        passed = []
        for a in actions:
            if not isinstance(a, SetMode):
                passed.append(a)
                continue
            why = self._refuse(a, snap)
            if why:
                self.refused.append((a, why))
                passed.append(Log(f"MONITOR REFUSED {a}: {why}"))
                continue
            self.sent += 1
            self.we_paused = a.name == self.hold_mode
            passed.append(a)
        return passed

    def _refuse(self, a: SetMode, snap: Snapshot) -> str:
        if a.name not in (self.hold_mode, "AUTO"):
            return "mode is not on the allowed list"
        if not snap.armed:
            return "not armed"
        if not snap.enabled:
            return "enable switch is off"
        if self.sent >= self.max_mode_commands:
            return "command limit for this flight reached"
        if a.name == self.hold_mode:
            if snap.mode != "AUTO":
                return "may only pause from AUTO"
            if snap.rel_alt_m < self.min_height_m:
                return "below the height floor"
        if a.name == "AUTO":
            if not self.we_paused:
                return "may only resume a pause this program started"
            if snap.mode != self.hold_mode:
                return "may only resume from the hold mode"
        return ""
