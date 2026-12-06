"""A fake autopilot that speaks enough MAVLink to test the scripts in this folder.

THIS IS NOT ARDUPILOT. It is a stand-in written for this course so the helper
scripts and the detector's pause logic can be tested on a machine without SITL.
It answers the same messages (heartbeat, parameters, mission upload, mode
change, arm) and moves a point along the mission. Its failsafe rules are a
simplified copy of what the ArduPilot documentation describes, and its status
text strings are its own. Real behavior is whatever SITL shows you: record that
in your test cards, not this.

Where real ArduPilot differs from this fake (read from the Copter 4.7.3 source
and documentation on 2026-12-06, not from a SITL run):
  - Arming. The fake arms at once. ArduPilot refuses until its pre-arm checks
    pass, which in SITL takes about half a minute after start, and it refuses
    GUIDED until it has a position estimate.
  - Message rates. The fake streams everything at 20 Hz. Copter sends only the
    heartbeat on a port until rates are requested (Link.request_streams).
  - Mission upload. The fake asks with MISSION_REQUEST_INT. ArduPilot 4.7.3
    asks with MISSION_REQUEST and asks again if an item is late.
  - Mode changes. The fake accepts any mode. ArduPilot answers FAILED when a
    mode's conditions are not met (no position, no mission, landed and armed
    with no takeoff item).
  - Ground station failsafe. The fake counts any heartbeat of type GCS.
    ArduPilot counts any heartbeat whose source system ID equals MAV_GCS_SYSID
    (default 255), whatever its type.
  - Battery. The fake's pack is 16.8 V. SITL's default is 12.6 V (3 cells).
  - Speed after a pause. The fake keeps the mission speed. Copter falls back
    to the WP_SPD parameter (default 10 m/s) when AUTO is entered again.
  - Failsafe timing, message texts, RTL height, landing and wind: all its own.

Run it by hand:   python3 -m sitl_helpers.fake_autopilot --port 14560 --speedup 10
Connect with:     udpout:127.0.0.1:14560
"""
from __future__ import annotations

import argparse
import math
import os
import threading
import time

os.environ.setdefault("MAVLINK20", "1")
from pymavlink import mavutil  # noqa: E402

mavlink = mavutil.mavlink
MODES = {name: num for num, name in mavutil.mode_mapping_acm.items()}
NAMES = dict(mavutil.mode_mapping_acm)
R = 6378137.0

DEFAULT_PARAMS = {
    "FS_THR_ENABLE": 1, "FS_GCS_ENABLE": 0, "FS_GCS_TIMEOUT": 5,
    "BATT_LOW_VOLT": 14.4, "BATT_CRT_VOLT": 14.0, "BATT_FS_LOW_ACT": 2, "BATT_FS_CRT_ACT": 1,
    "FENCE_ENABLE": 0, "FENCE_TYPE": 3, "FENCE_ALT_MAX": 100, "FENCE_RADIUS": 300, "FENCE_ACTION": 1,
    "MIS_RESTART": 0,
    "SIM_RC_FAIL": 0, "SIM_BATT_VOLTAGE": 16.8, "SIM_WIND_SPD": 0, "SIM_WIND_DIR": 0,
    "SIM_GPS1_ENABLE": 1, "SIM_GPS1_GLTCH_X": 0, "SIM_GPS1_GLTCH_Y": 0,
}
# BATT_FS_*_ACT values from the Copter parameter list: 1 Land, 2 RTL
BATT_ACTIONS = {1: "LAND", 2: "RTL"}


class FakeAutopilot:
    def __init__(self, port: int = 14560, home=(42.2000, -71.4000), speedup: float = 10.0):
        self.mav = mavutil.mavlink_connection(f"udpin:127.0.0.1:{port}", source_system=1,
                                              source_component=1)
        self.home = home
        self.lat, self.lon = home
        self.alt = 0.0
        self.speed = 5.0
        self.vel = 0.0
        self.mode = "STABILIZE"
        self.armed = False
        self.mission: list = []
        self.seq = 0
        self.params = dict(DEFAULT_PARAMS)
        self.rc8 = 2000            # the autonomy enable switch (Lesson 4)
        self.speedup = speedup
        self.mode_log: list = []   # (sim time, mode, reason)
        self.sim_time = 0.0
        self._incoming_count = None
        self._incoming: dict = {}
        self._last_gcs_hb = None
        self._tripped: set = set()
        self._stop = threading.Event()
        self._thread = None

    # ---- lifecycle ---------------------------------------------------------
    def start(self):
        self._thread = threading.Thread(target=self.run, daemon=True)
        self._thread.start()
        return self

    def stop(self):
        self._stop.set()
        if self._thread:
            self._thread.join(timeout=2)
        self.mav.close()

    def run(self):
        last = time.monotonic()
        last_tx = last_hb = 0.0
        while not self._stop.is_set():
            self._read()
            now = time.monotonic()
            dt = (now - last) * self.speedup
            last = now
            self.sim_time += dt
            self._step(dt)
            if now - last_hb >= 0.25:
                self._send_heartbeat()
                last_hb = now
            if now - last_tx >= 0.05:
                self._send_telemetry()
                last_tx = now
            time.sleep(0.005)

    # ---- MAVLink in --------------------------------------------------------
    def _read(self):
        while True:
            msg = self.mav.recv_match(blocking=False)
            if msg is None:
                return
            t = msg.get_type()
            if t == "HEARTBEAT" and msg.type == mavlink.MAV_TYPE_GCS:
                self._last_gcs_hb = self.sim_time
            elif t == "PARAM_REQUEST_READ":
                name = msg.param_id
                if name in self.params:
                    self._send_param(name)
            elif t == "PARAM_SET":
                self.params[msg.param_id] = msg.param_value
                self._send_param(msg.param_id)
            elif t == "MISSION_COUNT":
                self._incoming_count, self._incoming = msg.count, {}
                self._request(0)
            elif t == "MISSION_ITEM_INT" and self._incoming_count is not None:
                self._incoming[msg.seq] = msg
                if len(self._incoming) == self._incoming_count:
                    self.mission = [self._incoming[i] for i in range(self._incoming_count)]
                    self._incoming_count = None
                    self.seq = 0
                    self.mav.mav.mission_ack_send(msg.get_srcSystem(), msg.get_srcComponent(),
                                                  mavlink.MAV_MISSION_ACCEPTED, 0)
                else:
                    self._request(msg.seq + 1)
            elif t == "COMMAND_LONG":
                self._command(msg)

    def _request(self, seq):
        self.mav.mav.mission_request_int_send(255, 0, seq, 0)

    def _send_param(self, name):
        self.mav.mav.param_value_send(name.encode(), float(self.params[name]),
                                      mavlink.MAV_PARAM_TYPE_REAL32, len(self.params), 0)

    def _command(self, msg):
        ok = mavlink.MAV_RESULT_ACCEPTED
        if msg.command == mavlink.MAV_CMD_DO_SET_MODE:
            name = NAMES.get(int(msg.param2))
            if name is None:
                ok = mavlink.MAV_RESULT_DENIED
            else:
                self.set_mode(name, "command")
        elif msg.command == mavlink.MAV_CMD_COMPONENT_ARM_DISARM:
            self.armed = msg.param1 >= 0.5
            if self.armed:
                self._tripped.clear()
        elif msg.command == mavlink.MAV_CMD_MISSION_START:
            if not (self.armed and self.mode == "AUTO" and self.mission):
                ok = mavlink.MAV_RESULT_DENIED
            elif self.seq == 0:
                self.seq = 1
        elif msg.command == mavlink.MAV_CMD_SET_MESSAGE_INTERVAL:
            pass        # everything is already sent at 20 Hz
        else:
            ok = mavlink.MAV_RESULT_UNSUPPORTED
        self.mav.mav.command_ack_send(msg.command, ok)

    def set_mode(self, name, reason):
        if name != self.mode:
            self.mode = name
            self.mode_log.append((self.sim_time, name, reason))

    def pilot_switch(self, name):
        """Stand-in for the pilot moving the flight mode switch."""
        self.set_mode(name, "pilot")

    # ---- MAVLink out -------------------------------------------------------
    def _send_heartbeat(self):
        base = mavlink.MAV_MODE_FLAG_CUSTOM_MODE_ENABLED
        if self.armed:
            base |= mavlink.MAV_MODE_FLAG_SAFETY_ARMED
        self.mav.mav.heartbeat_send(mavlink.MAV_TYPE_QUADROTOR, mavlink.MAV_AUTOPILOT_ARDUPILOTMEGA,
                                    base, MODES[self.mode], mavlink.MAV_STATE_ACTIVE)

    def _send_telemetry(self):
        ms = int(self.sim_time * 1000) & 0xFFFFFFFF
        gx = self.params.get("SIM_GPS1_GLTCH_X", 0)
        gy = self.params.get("SIM_GPS1_GLTCH_Y", 0)
        self.mav.mav.global_position_int_send(
            ms, int((self.lat + gx) * 1e7), int((self.lon + gy) * 1e7), int(self.alt * 1000),
            int(self.alt * 1000), int(self.vel * 100), 0, 0, 0)
        self.mav.mav.sys_status_send(0, 0, 0, 0, int(self.params["SIM_BATT_VOLTAGE"] * 1000),
                                     -1, -1, 0, 0, 0, 0, 0, 0)
        self.mav.mav.mission_current_send(self.seq)
        # 3D fix and a valid clock, which the Module 2 payload logger waits for
        self.mav.mav.gps_raw_int_send(ms * 1000, 3, int(self.lat * 1e7), int(self.lon * 1e7),
                                      int(self.alt * 1000), 80, 120, int(self.vel * 100), 0, 14)
        self.mav.mav.system_time_send(int(time.time() * 1e6), ms)
        rc = [1500] * 18
        rc[7] = self.rc8
        if self.params["SIM_RC_FAIL"]:
            rc = [0] * 18
        self.mav.mav.rc_channels_send(ms, 16, *rc, 255)

    def _text(self, text, severity=mavlink.MAV_SEVERITY_WARNING):
        self.mav.mav.statustext_send(severity, ("FAKE: " + text).encode()[:50])

    # ---- simulated flight --------------------------------------------------
    def _dist_home(self):
        return self._dist(self.home)

    def _dist(self, target):
        n = math.radians(target[0] - self.lat) * R
        e = math.radians(target[1] - self.lon) * R * math.cos(math.radians(self.lat))
        return math.hypot(n, e)

    def _move_toward(self, target, dt):
        d = self._dist(target)
        step = self.speed * dt
        self.vel = self.speed
        if d <= step:
            self.lat, self.lon = target
            return True
        f = step / d
        self.lat += (target[0] - self.lat) * f
        self.lon += (target[1] - self.lon) * f
        return False

    def _step(self, dt):
        self.vel = 0.0
        if not self.armed:
            return
        self._failsafes()
        if self.mode == "AUTO":
            self._step_auto(dt)
        elif self.mode == "RTL":
            if self._move_toward(self.home, dt):
                self._descend(dt)
        elif self.mode == "LAND":
            self._descend(dt)
        # BRAKE, LOITER, GUIDED and the rest: hold position and height

    def _descend(self, dt):
        self.vel = 0.0
        self.alt = max(0.0, self.alt - 2.0 * dt)
        if self.alt == 0.0:
            self.armed = False
            self._text("landed, disarmed", mavlink.MAV_SEVERITY_INFO)

    def _step_auto(self, dt):
        if self.seq == 0 or self.seq >= len(self.mission):
            return
        item = self.mission[self.seq]
        if item.command == mavlink.MAV_CMD_NAV_TAKEOFF:
            self.alt = min(item.z, self.alt + 3.0 * dt)
            if self.alt >= item.z:
                self.seq += 1
        elif item.command == mavlink.MAV_CMD_DO_CHANGE_SPEED:
            self.speed = item.param2
            self.seq += 1
        elif item.command == mavlink.MAV_CMD_NAV_WAYPOINT:
            if self._move_toward((item.x / 1e7, item.y / 1e7), dt):
                self.seq += 1
        elif item.command == mavlink.MAV_CMD_NAV_RETURN_TO_LAUNCH:
            self.set_mode("RTL", "mission")
        else:
            self.seq += 1

    def _trip(self, key, mode, text):
        if key in self._tripped:
            return
        self._tripped.add(key)
        self._text(text)
        if mode and self.mode not in ("LAND",) and not (mode == "RTL" and self.mode == "RTL"):
            self.set_mode(mode, key)

    def _failsafes(self):
        p = self.params
        if p["SIM_RC_FAIL"] and p["FS_THR_ENABLE"] == 1:
            self._trip("radio", "RTL", "radio failsafe")
        if p["FS_GCS_ENABLE"] == 1 and self._last_gcs_hb is not None \
                and self.sim_time - self._last_gcs_hb > p["FS_GCS_TIMEOUT"] * self.speedup:
            # timeout is counted in wall seconds so a test can wait for it
            self._trip("gcs", "RTL", "ground station failsafe")
        v = p["SIM_BATT_VOLTAGE"]
        if p["BATT_CRT_VOLT"] and v < p["BATT_CRT_VOLT"]:
            self._trip("batt_crit", BATT_ACTIONS.get(int(p["BATT_FS_CRT_ACT"])), "battery critical")
        elif p["BATT_LOW_VOLT"] and v < p["BATT_LOW_VOLT"]:
            self._trip("batt_low", BATT_ACTIONS.get(int(p["BATT_FS_LOW_ACT"])), "battery low")
        if p["FENCE_ENABLE"]:
            ftype = int(p["FENCE_TYPE"])
            if (ftype & 1 and self.alt > p["FENCE_ALT_MAX"]) or \
                    (ftype & 2 and self._dist_home() > p["FENCE_RADIUS"]):
                self._trip("fence", "RTL" if p["FENCE_ACTION"] == 1 else None, "fence breach")


def main():
    ap = argparse.ArgumentParser(description="Fake autopilot for tests. Not ArduPilot.")
    ap.add_argument("--port", type=int, default=14560)
    ap.add_argument("--speedup", type=float, default=10.0)
    a = ap.parse_args()
    fake = FakeAutopilot(a.port, speedup=a.speedup)
    print(f"fake autopilot on udp 127.0.0.1:{a.port}. Connect with udpout:127.0.0.1:{a.port}")
    try:
        fake.run()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
