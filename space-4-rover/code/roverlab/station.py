"""The two ends of the operations loop.

RoverNode sits on the rover (or around the simulator). It waits for an
uplink, runs it, and sends one downlink back. GroundStation sits on the
laptop. It sends a plan and collects what comes back. Neither knows which
kind of channel or which kind of rover it has.
"""

import json
import os

from . import link, sequence, telemetry
from .executive import Executive
from .odometry import Pose

RESUME = b"C" + b"RESUME"
STATUS = b"C" + b"STATUS"


class RoverNode:
    def __init__(self, hw, cfg, channel, state_path=None, downlink_budget=200, camera=None):
        self.hw, self.cfg, self.channel = hw, cfg, channel
        self.state_path = state_path
        self.budget = downlink_budget
        self.reasm = link.Reassembler()
        self.sol = 0
        self.ex = Executive(hw, cfg, camera=camera)
        self.last = None
        if state_path and os.path.exists(state_path):
            self._load()

    def service(self):
        """Handle everything that has arrived. Returns the SolResults produced."""
        results = []
        for frame in self.channel.poll():
            msg = self.reasm.add(frame)
            if msg is None:
                continue
            if msg == RESUME:
                self.ex.resume()
                results.append(self._run(None, event="RESUMED"))
            elif msg == STATUS:
                results.append(self._run(None))
            else:
                try:
                    seq = sequence.decode(msg)
                except sequence.SequenceError:
                    self.reasm.rejected += 1  # damaged in a way the frame checks missed
                    continue
                self.sol += 1
                results.append(self._run(seq))
        return results

    def _run(self, seq, event=None):
        if seq is None:
            seq = sequence.Sequence(0, ())
            r = self._status(event)
        else:
            r = self.ex.run(seq)
        self.last = r
        data = telemetry.build_downlink(r, self.sol, self.budget)
        for frame in link.split_message(self.sol, data):
            self.channel.send(frame)
        if self.state_path:
            self._save()
        return r

    def _status(self, event):
        from .executive import SolResult
        ex = self.ex
        r = SolResult(mode=ex.mode, fault=ex.fault, pose=ex.odo.pose, odometer_m=ex.odo.total_m,
                      battery_v=self.hw.read_sensors()["battery_v"])
        if event:
            r.events.append((0, event, 0))
        return r

    def _save(self):
        ex = self.ex
        state = {"sol": self.sol, "mode": ex.mode, "fault": ex.fault, "odometer_m": ex.odo.total_m,
                 "pose": [ex.odo.pose.x, ex.odo.pose.y, ex.odo.pose.heading], "hazard_map": ex.hazard_map}
        with open(self.state_path, "w") as f:
            json.dump(state, f, indent=1)

    def _load(self):
        with open(self.state_path) as f:
            s = json.load(f)
        self.sol = s["sol"]
        self.ex.mode, self.ex.fault = s["mode"], s["fault"]
        self.ex.odo.pose = Pose(*s["pose"])
        self.ex.odo.total_m = s["odometer_m"]
        self.ex.href = self.ex.odo.pose.heading
        self.ex.hazard_map = [tuple(h) for h in s["hazard_map"]]


class GroundStation:
    def __init__(self, channel):
        self.channel = channel
        self.reasm = link.Reassembler()
        self.msg_id = 0

    def uplink(self, payload):
        """Send one message. Returns (bytes sent including framing, frame count)."""
        self.msg_id += 1
        frames = link.split_message(self.msg_id, payload)
        for frame in frames:
            self.channel.send(frame)
        return sum(len(f) for f in frames), len(frames)

    def collect(self):
        """Returns a list of parsed downlinks that have fully arrived."""
        out = []
        for frame in self.channel.poll():
            msg = self.reasm.add(frame)
            if msg is not None:
                out.append(telemetry.parse_downlink(msg))
        return out


class FakeClock:
    """A clock you move by hand, so a 20 minute light time takes no time."""

    def __init__(self):
        self.t = 0.0

    def __call__(self):
        return self.t


def simulated_cycle(ground, rover, clock, payload, limit_s=7200.0):
    """One whole uplink, execute, downlink cycle against a simulated rover,
    with the clock jumped forward instead of waited on.
    Returns (parsed downlink or None, timeline dict in seconds)."""
    t0 = clock.t
    up_bytes, _ = ground.uplink(payload)
    timeline = {"uplink_bytes": up_bytes}
    delayed = ground.channel
    while clock.t - t0 < limit_s:
        nxt = delayed.next_release()
        if nxt is None:
            break
        clock.t = max(clock.t, nxt)
        got = ground.collect()          # releases due frames toward the rover, or returns downlinks
        if got:
            timeline["downlink_received_s"] = clock.t - t0
            timeline["downlink_bytes"] = got[-1]["bytes"]
            return got[-1], timeline
        for r in rover.service():       # the rover works; that takes real time too
            timeline.setdefault("uplink_arrived_s", clock.t - t0)
            clock.t += r.seconds
            timeline["executed_s"] = r.seconds
        ground.collect()                # stamps the rover's reply with its arrival time
    return None, timeline
