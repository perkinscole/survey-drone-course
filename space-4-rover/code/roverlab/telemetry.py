"""Downlink design: what is worth sending when every byte costs time.

The downlink is built in priority order and cut off at a byte budget:

  1. HEALTH   21 bytes. Always sent. Enough to plan the next sol if nothing
              else arrives: mode, fault, position, heading, battery.
  2. EVENTS   4 bytes each. What happened and when.
  3. HAZARDS  4 bytes each. Where the sonar saw something.
  4. SCIENCE  1 byte per range reading.
  5. TRACK    4 bytes per point. The path the rover believes it took. Thinned
              to fit whatever budget is left, and dropped first.

Positions go as whole centimeters in signed 16 bit integers. That is plus
or minus 327 m, which is more site than this rover will ever cross.
"""

import json
import struct
from dataclasses import asdict

from .executive import EVENT_CODES, EVENT_NAMES, SolResult
from .fault import FAULT_NAMES, MONITORS
from .odometry import Pose
from .sequence import crc16

MODES = {"NOMINAL": 0, "SAFE": 1}
HEALTH = struct.Struct(">cHBBBBhhhHHHH")  # 21 bytes, see pack_health
MAGIC = b"T"


def _cm(m):
    return max(-32768, min(32767, int(round(m * 100))))


def pack_health(r, sol):
    fault_code = MONITORS[r.fault][0] if r.fault else 0
    return HEALTH.pack(MAGIC, r.seq_id, sol % 256, MODES[r.mode], fault_code, r.commands_done,
                       _cm(r.pose.x), _cm(r.pose.y), int(round(r.pose.heading_deg * 10)),
                       min(65535, int(round(r.odometer_m * 100))), int(round(r.battery_v * 1000)),
                       min(65535, int(round(r.seconds))), r.commands_total)


def thin(points, keep):
    """Keep `keep` points spread evenly along the list, always with the last one."""
    if keep <= 0:
        return []
    if len(points) <= keep:
        return list(points)
    if keep == 1:
        return [points[-1]]
    return [points[round(i * (len(points) - 1) / (keep - 1))] for i in range(keep)]


def build_downlink(r, sol, budget_bytes=200):
    """SolResult to bytes, no longer than budget_bytes. Raises ValueError if
    the budget cannot hold even the health block."""
    out = bytearray(pack_health(r, sol))
    floor = len(out) + 4 + 2  # health, four section counts, CRC
    if budget_bytes < floor:
        raise ValueError(f"budget {budget_bytes} bytes is under the {floor} byte minimum")
    room = budget_bytes - floor
    events = r.events[-(room // 4):] if room >= 4 else []
    room -= 4 * len(events)
    hazards = r.hazards[:room // 4]
    room -= 4 * len(hazards)
    science = [x for scan in r.scans for x in scan][:room]
    room -= len(science)
    track = thin(r.track, room // 4)
    out += struct.pack(">BBBB", len(events), len(hazards), len(science), len(track))
    for t, name, value in events:
        out += struct.pack(">HBB", min(65535, int(round(t))), EVENT_CODES[name], max(0, min(255, value)))
    for x, y in hazards:
        out += struct.pack(">hh", _cm(x), _cm(y))
    out += bytes(min(255, int(round(x * 100 / 2))) for x in science)  # 2 cm steps, up to 5.1 m
    for x, y in track:
        out += struct.pack(">hh", _cm(x), _cm(y))
    out += struct.pack(">H", crc16(bytes(out)))
    return bytes(out)


def parse_downlink(data):
    """Bytes back to a plain dict. Raises ValueError on damage."""
    if len(data) < HEALTH.size + 6 or data[:1] != MAGIC:
        raise ValueError("not a telemetry block")
    if struct.unpack(">H", data[-2:])[0] != crc16(data[:-2]):
        raise ValueError("checksum mismatch: the downlink was damaged on the way")
    (_, seq_id, sol, mode, fault_code, done, x, y, hdg, odo, mv, secs, total) = HEALTH.unpack(data[:HEALTH.size])
    pos = HEALTH.size
    ne, nh, ns, nt = struct.unpack(">BBBB", data[pos:pos + 4])
    pos += 4
    events = []
    for _ in range(ne):
        t, code, value = struct.unpack(">HBB", data[pos:pos + 4])
        events.append([t, EVENT_NAMES.get(code, f"?{code}"), value])
        pos += 4
    hazards = []
    for _ in range(nh):
        hx, hy = struct.unpack(">hh", data[pos:pos + 4])
        hazards.append([hx / 100, hy / 100])
        pos += 4
    science = [b * 2 / 100 for b in data[pos:pos + ns]]
    pos += ns
    track = []
    for _ in range(nt):
        tx, ty = struct.unpack(">hh", data[pos:pos + 4])
        track.append([tx / 100, ty / 100])
        pos += 4
    return {
        "seq_id": seq_id, "sol": sol, "mode": {v: k for k, v in MODES.items()}[mode],
        "fault": FAULT_NAMES.get(fault_code, ""), "commands_done": done, "commands_total": total,
        "x_m": x / 100, "y_m": y / 100, "heading_deg": hdg / 10, "odometer_m": odo / 100,
        "battery_v": mv / 1000, "seconds": secs, "events": events, "hazards": hazards,
        "science_ranges_m": science, "track": track, "bytes": len(data),
    }


def as_json_bytes(r, sol):
    """The same result as readable JSON, to compare sizes. Never sent."""
    d = asdict(r)
    d["sol"] = sol
    return json.dumps(d, separators=(",", ":")).encode()


__all__ = ["build_downlink", "parse_downlink", "pack_health", "thin", "as_json_bytes", "SolResult", "Pose"]
