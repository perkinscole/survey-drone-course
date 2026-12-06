#!/usr/bin/env python3
"""Plant one configuration fault for the Build Session B fault hunt, without
telling you which one.

    python3 -m fault_hunt.plant_fault baseline.param --out fault.param
    ...load fault.param into the aircraft (PROPS OFF), find the fault...
    python3 -m fault_hunt.plant_fault --reveal fault.param.answer

It reads your saved baseline parameter file, picks one fault at random from
the list below, and writes a copy with that one parameter changed. The answer
goes into a second file, scrambled so you do not read it by accident.

Parameter file formats read: Mission Planner ("NAME,VALUE" per line) and
MAVProxy ("NAME VALUE" per line). Lines starting with # are kept.

The parameter names below were checked against the Copter 4.7.3 parameter
list (https://ardupilot.org/copter/docs/parameters.html) on 2026-12-06.
A fault is only offered if its parameter exists in YOUR baseline file, so a
renamed parameter can never be written to the aircraft by this script.

Every fault here is found on the ground with props off. Never fly a fault.
"""
from __future__ import annotations

import argparse
import base64
import json
import random
import sys

# name, new value as a function of the old value, what it is, where it shows
FAULTS = [
    ("RC1_REVERSED", lambda v: 0.0 if v else 1.0, "roll channel reversed",
     "radio calibration screen: the roll bar moves the wrong way"),
    ("RC2_REVERSED", lambda v: 0.0 if v else 1.0, "pitch channel reversed",
     "radio calibration screen: the pitch bar moves the wrong way"),
    ("FRAME_TYPE", lambda v: 0.0 if v == 1 else 1.0, "frame type is not X",
     "motor test, props off: the wrong motors respond to a tilt, or a pre-arm frame message"),
    ("COMPASS_ORIENT", lambda v: 4.0 if v != 4 else 0.0, "external compass orientation wrong",
     "heading on the map is wrong against a real landmark, or a pre-arm compass message"),
    ("FS_THR_ENABLE", lambda v: 0.0, "radio failsafe disabled",
     "parameter compare, or the RC failsafe ground test shows no failsafe"),
    ("FENCE_ENABLE", lambda v: 0.0, "geofence disabled", "parameter compare"),
    ("BATT_LOW_VOLT", lambda v: 0.0, "low battery failsafe voltage disabled", "parameter compare"),
    ("SERIAL2_BAUD", lambda v: 57.0 if v != 57 else 115.0, "TELEM2 baud rate does not match the Pi",
     "the Pi gets no heartbeat on W3. The ground station link still works"),
    ("FLTMODE1", lambda v: 3.0 if v != 3 else 0.0, "mode switch position 1 is not the mode on your label",
     "flip the switch and read the mode shown on the ground station"),
]


def read_params(path: str):
    """Returns (lines, {name: (line index, value, separator)})."""
    with open(path, encoding="utf-8", errors="replace") as f:
        lines = f.read().splitlines()
    table = {}
    for i, ln in enumerate(lines):
        s = ln.strip()
        if not s or s.startswith("#"):
            continue
        sep = "," if "," in s else None
        parts = s.split(sep)
        if len(parts) < 2:
            continue
        try:
            table[parts[0].strip()] = (i, float(parts[1].strip()), sep or " ")
        except ValueError:
            continue
    return lines, table


def plant(baseline_path: str, out_path: str, rng: random.Random | None = None) -> dict:
    rng = rng or random.Random()
    lines, table = read_params(baseline_path)
    possible = [f for f in FAULTS if f[0] in table]
    if not possible:
        raise SystemExit("none of the fault parameters are in this file. Is it a full parameter save?")
    name, change, what, where = rng.choice(possible)
    idx, old, sep = table[name]
    new = change(old)
    lines[idx] = f"{name}{sep}{new:g}"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    answer = {"parameter": name, "baseline": old, "planted": new, "what": what, "shows": where}
    with open(out_path + ".answer", "w") as f:
        f.write(base64.b64encode(json.dumps(answer).encode()).decode() + "\n")
    return answer


def reveal(answer_path: str) -> dict:
    with open(answer_path) as f:
        return json.loads(base64.b64decode(f.read().strip()))


def diff(a_path: str, b_path: str) -> list[tuple[str, float | None, float | None]]:
    """Parameters that differ between two files. The fault hunt's main tool."""
    _, a = read_params(a_path)
    _, b = read_params(b_path)
    out = []
    for name in sorted(set(a) | set(b)):
        va = a[name][1] if name in a else None
        vb = b[name][1] if name in b else None
        if va != vb:
            out.append((name, va, vb))
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("baseline", nargs="?")
    ap.add_argument("--out", default="fault.param")
    ap.add_argument("--reveal", metavar="ANSWER_FILE")
    ap.add_argument("--diff", nargs=2, metavar=("A", "B"), help="list parameters that differ")
    a = ap.parse_args(argv)
    if a.reveal:
        for k, v in reveal(a.reveal).items():
            print(f"{k:10s} {v}")
        return 0
    if a.diff:
        rows = diff(*a.diff)
        for name, va, vb in rows:
            print(f"{name:20s} {va!s:>12} {vb!s:>12}")
        print(f"{len(rows)} difference(s)")
        return 0
    if not a.baseline:
        ap.error("give the baseline parameter file")
    plant(a.baseline, a.out)
    print(f"wrote {a.out} with one fault, and {a.out}.answer. PROPS OFF before you load it.")
    print("When you are done: reload the baseline, then run --diff baseline and a fresh save. "
          "It must say 0 differences before any flight.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
