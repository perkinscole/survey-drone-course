"""One small MAVLink client used by every script in this folder.

Single threaded. Call pump() often. It reads whatever has arrived, keeps the
latest vehicle state in self.state and sends this script's own heartbeat once
a second, so the autopilot sees a ground station.

That heartbeat matters for the ground station failsafe. ArduPilot counts a
heartbeat as "the ground station" when its MAVLink source system ID equals the
MAV_GCS_SYSID parameter (default 255, Copter 4.7.3 parameter list). This class
uses 255 by default, the same as Mission Planner, QGroundControl and MAVProxy.
So a script built on Link with send_heartbeat=True keeps FS_GCS_ENABLE from
triggering for as long as it runs. Scripts that stand in for the Pi pass a
different source_system and send_heartbeat=False.

Connection strings (pymavlink format):
    tcp:127.0.0.1:5762     SITL SERIAL1, free when MAVProxy holds 5760
    tcp:127.0.0.1:5763     SITL SERIAL2, the stand-in for the Pi on TELEM2
                           (each SITL TCP port serves ONE client at a time)
    udpin:127.0.0.1:14551  an extra MAVProxy output (`output add 127.0.0.1:14551`)
    udpout:127.0.0.1:14560 the fake autopilot in fake_autopilot.py
    /dev/serial0,921600    the real TELEM2 link on the Pi (W3)
"""
from __future__ import annotations

import os
import time
from dataclasses import dataclass, field

os.environ.setdefault("MAVLINK20", "1")
from pymavlink import mavutil  # noqa: E402

mavlink = mavutil.mavlink

# ArduPilot Copter mode numbers, taken from pymavlink so they are not typed by hand.
COPTER_MODES = {name: num for num, name in mavutil.mode_mapping_acm.items()}
COPTER_MODE_NAMES = dict(mavutil.mode_mapping_acm)


@dataclass
class VehicleState:
    mode: str = "UNKNOWN"
    armed: bool = False
    lat: float = 0.0
    lon: float = 0.0
    rel_alt_m: float = 0.0
    groundspeed_ms: float = 0.0
    voltage_v: float = 0.0
    mission_seq: int = 0
    rc: dict = field(default_factory=dict)       # channel number -> PWM microseconds
    last_heartbeat: float = 0.0
    statustexts: list = field(default_factory=list)  # (time, severity, text)


class Link:
    def __init__(self, url: str, source_system: int = 255, baud: int = 921600,
                 send_heartbeat: bool = True):
        self.mav = mavutil.mavlink_connection(url, baud=baud, source_system=source_system,
                                              source_component=mavlink.MAV_COMP_ID_MISSIONPLANNER)
        self.state = VehicleState()
        self.send_heartbeat = send_heartbeat
        self._last_hb_sent = 0.0
        self.target_system = 1
        self.target_component = 1

    # ---- reading -----------------------------------------------------------
    def pump(self, timeout: float = 0.05, want: str | None = None):
        """Read messages for up to timeout seconds. Returns the first message of
        type `want` if one arrives, else None."""
        end = time.monotonic() + timeout
        found = None
        while True:
            self._heartbeat_tick()
            msg = self.mav.recv_match(blocking=True, timeout=0.01)
            if msg is not None:
                self._absorb(msg)
                if want and msg.get_type() == want and found is None:
                    found = msg
                    return found
            if time.monotonic() >= end:
                return found

    def _heartbeat_tick(self):
        now = time.monotonic()
        if self.send_heartbeat and now - self._last_hb_sent >= 1.0:
            self.mav.mav.heartbeat_send(mavlink.MAV_TYPE_GCS, mavlink.MAV_AUTOPILOT_INVALID, 0, 0, 0)
            self._last_hb_sent = now

    def _absorb(self, msg):
        t = msg.get_type()
        s = self.state
        if t == "HEARTBEAT":
            if msg.type == mavlink.MAV_TYPE_GCS or msg.get_srcComponent() != 1:
                return
            self.target_system = msg.get_srcSystem()
            s.mode = COPTER_MODE_NAMES.get(msg.custom_mode, f"MODE_{msg.custom_mode}")
            s.armed = bool(msg.base_mode & mavlink.MAV_MODE_FLAG_SAFETY_ARMED)
            s.last_heartbeat = time.monotonic()
        elif t == "GLOBAL_POSITION_INT":
            s.lat, s.lon = msg.lat / 1e7, msg.lon / 1e7
            s.rel_alt_m = msg.relative_alt / 1000.0
            s.groundspeed_ms = (msg.vx ** 2 + msg.vy ** 2) ** 0.5 / 100.0
        elif t == "SYS_STATUS":
            s.voltage_v = msg.voltage_battery / 1000.0
        elif t == "MISSION_CURRENT":
            s.mission_seq = msg.seq
        elif t == "RC_CHANNELS":
            for ch in range(1, 17):
                s.rc[ch] = getattr(msg, f"chan{ch}_raw")
        elif t == "STATUSTEXT":
            s.statustexts.append((time.monotonic(), msg.severity, msg.text))

    def wait_heartbeat(self, timeout: float = 30.0) -> bool:
        return self.wait(lambda s: s.last_heartbeat > 0, timeout)

    def wait(self, condition, timeout: float) -> bool:
        """Pump until condition(state) is true. Returns False on timeout."""
        end = time.monotonic() + timeout
        while time.monotonic() < end:
            if condition(self.state):
                return True
            self.pump(0.05)
        return condition(self.state)

    def wait_mode(self, name: str, timeout: float = 10.0) -> bool:
        return self.wait(lambda s: s.mode == name, timeout)

    # ---- commands ----------------------------------------------------------
    def command_long(self, command: int, *params: float, timeout: float = 3.0) -> int | None:
        """Send COMMAND_LONG and return the MAV_RESULT from COMMAND_ACK, or None."""
        p = list(params) + [0.0] * (7 - len(params))
        self.mav.mav.command_long_send(self.target_system, self.target_component, command, 0, *p)
        end = time.monotonic() + timeout
        while time.monotonic() < end:
            ack = self.pump(0.2, want="COMMAND_ACK")
            if ack is not None and ack.command == command:
                return ack.result
        return None

    def set_mode(self, name: str) -> bool:
        """Ask for a flight mode by ArduPilot Copter name, for example "BRAKE"."""
        num = COPTER_MODES[name]
        result = self.command_long(mavlink.MAV_CMD_DO_SET_MODE,
                                   mavlink.MAV_MODE_FLAG_CUSTOM_MODE_ENABLED, num)
        return result == mavlink.MAV_RESULT_ACCEPTED

    def send_set_mode(self, name: str) -> None:
        """Send the mode request and return at once. The caller watches
        state.mode to see whether it took effect."""
        self.mav.mav.command_long_send(self.target_system, self.target_component,
                                       mavlink.MAV_CMD_DO_SET_MODE, 0,
                                       mavlink.MAV_MODE_FLAG_CUSTOM_MODE_ENABLED,
                                       COPTER_MODES[name], 0, 0, 0, 0, 0)

    def request_message(self, message_id: int, hz: float) -> None:
        """Ask the autopilot to send one message type at a set rate on this link
        (MAV_CMD_SET_MESSAGE_INTERVAL, interval in microseconds)."""
        self.mav.mav.command_long_send(self.target_system, self.target_component,
                                       mavlink.MAV_CMD_SET_MESSAGE_INTERVAL, 0,
                                       message_id, 1e6 / hz, 0, 0, 0, 0, 0)

    # Message IDs from https://mavlink.io/en/messages/common.html
    STREAM_IDS = {"SYS_STATUS": 1, "GLOBAL_POSITION_INT": 33, "MISSION_CURRENT": 42, "RC_CHANNELS": 65}

    def request_streams(self, hz: float = 5.0, names=("SYS_STATUS", "GLOBAL_POSITION_INT",
                                                      "MISSION_CURRENT")) -> None:
        """Ask for the messages this folder's scripts read.

        ArduPilot Copter sends only the heartbeat on a MAVLink port until a
        rate is set or requested: its default stream rates are all 0 (Copter
        4.7.3 source, GCS_MAVLink_Parameters.cpp). MAVProxy asks for its own
        streams on TCP 5760, but that does nothing for TCP 5762 or 5763. A
        script that skips this call sees the mode and the armed flag and
        nothing else: height 0, no mission item numbers, no voltage."""
        for name in names:
            self.request_message(self.STREAM_IDS[name], hz)

    def arm(self) -> bool:
        return self.command_long(mavlink.MAV_CMD_COMPONENT_ARM_DISARM, 1) == mavlink.MAV_RESULT_ACCEPTED

    def disarm(self) -> bool:
        return self.command_long(mavlink.MAV_CMD_COMPONENT_ARM_DISARM, 0) == mavlink.MAV_RESULT_ACCEPTED

    def start_mission(self) -> bool:
        return self.command_long(mavlink.MAV_CMD_MISSION_START, 0, 0) == mavlink.MAV_RESULT_ACCEPTED

    # ---- parameters --------------------------------------------------------
    def get_param(self, name: str, timeout: float = 3.0) -> float | None:
        self.mav.mav.param_request_read_send(self.target_system, self.target_component,
                                             name.encode(), -1)
        end = time.monotonic() + timeout
        while time.monotonic() < end:
            msg = self.pump(0.2, want="PARAM_VALUE")
            if msg is not None and msg.param_id == name:
                return msg.param_value
        return None

    def set_param(self, name: str, value: float, timeout: float = 3.0) -> bool:
        """Set a parameter and confirm the autopilot echoes the new value."""
        self.mav.mav.param_set_send(self.target_system, self.target_component, name.encode(),
                                    float(value), mavlink.MAV_PARAM_TYPE_REAL32)
        end = time.monotonic() + timeout
        while time.monotonic() < end:
            msg = self.pump(0.2, want="PARAM_VALUE")
            if msg is not None and msg.param_id == name:
                return abs(msg.param_value - value) < 1e-4 * max(1.0, abs(value))
        return False

    def first_existing_param(self, names) -> str | None:
        """ArduPilot renames parameters between releases. Give the candidates,
        newest first. Returns the first one this firmware has."""
        for n in names:
            if self.get_param(n, timeout=1.5) is not None:
                return n
        return None

    # ---- mission -----------------------------------------------------------
    def upload_mission(self, rows, timeout: float = 10.0) -> bool:
        """Upload mission rows (see mission_file.read_wpl) with the MAVLink
        mission protocol: MISSION_COUNT, then answer each MISSION_REQUEST_INT
        with MISSION_ITEM_INT, until MISSION_ACK.
        https://mavlink.io/en/services/mission.html"""
        self.mav.mav.mission_count_send(self.target_system, self.target_component, len(rows), 0)
        end = time.monotonic() + timeout
        while time.monotonic() < end:
            self._heartbeat_tick()
            msg = self.mav.recv_match(type=["MISSION_REQUEST_INT", "MISSION_REQUEST", "MISSION_ACK"],
                                      blocking=True, timeout=0.5)
            if msg is None:
                continue
            if msg.get_type() == "MISSION_ACK":
                return msg.type == mavlink.MAV_MISSION_ACCEPTED
            r = rows[msg.seq]
            self.mav.mav.mission_item_int_send(
                self.target_system, self.target_component, r["seq"], r["frame"], r["command"],
                r["current"], r["autocontinue"], r["p1"], r["p2"], r["p3"], r["p4"],
                int(round(r["lat"] * 1e7)), int(round(r["lon"] * 1e7)), r["alt"], 0)
        return False
