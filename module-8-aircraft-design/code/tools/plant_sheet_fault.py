#!/usr/bin/env python3
"""Build Session B: plant errors in a design sheet and seal the answer.

    python3 tools/plant_sheet_fault.py plant            writes faulted_sheet.json and fault_answer.sealed
    python3 tools/plant_sheet_fault.py reveal           after the hunt
    python3 tools/plant_sheet_fault.py list             the kinds of error it can plant, without saying which

It starts from designs/review_sheet.json, which passes every check, and plants three
errors: one unit error, one stability error and one performance error. Nothing on
the aircraft is touched. The sealed file is only lightly hidden. Do not open it.
"""

import argparse
import base64
import copy
import json
import os
import random
import sys

from _common import CODE
from sizing import sheet

SOURCE = os.path.join(CODE, "designs", "review_sheet.json")
FAULTED = "faulted_sheet.json"
SEALED = "fault_answer.sealed"


def _area_dm2(s):
    s["wing"]["area_m2"] = round(s["wing"]["area_m2"] * 100.0, 1)


def _arm_mm(s):
    s["tail"]["h_arm_m"] = round(s["tail"]["h_arm_m"] * 1000.0)


def _stall_from_mass(s):
    # stall speed worked out with kilograms where newtons belong
    d = sheet.derive(s)
    s["speeds"]["stall_ms"] = round(d["stall_ms"] / (9.80665 ** 0.5), 1)


def _battery_mwh(s):
    s["power"]["battery_wh"] = round(s["power"]["battery_wh"] * 1000.0)


def _cg_aft(s):
    d = sheet.derive(s)
    s["cg_aft_of_le_m"] = round((d["neutral_point_frac"] + 0.06) * d["mean_chord_m"], 3)


def _small_tail(s):
    s["tail"]["h_area_m2"] = round(s["tail"]["h_area_m2"] * 0.4, 4)
    s["tail"]["h_span_m"] = round(s["tail"]["h_span_m"] * 0.63, 2)


def _slow_cruise(s):
    s["speeds"]["cruise_ms"] = round(s["speeds"]["stall_ms"] - 0.4, 1)
    s["power"]["cruise_w"] = round(sheet.derive(s)["cruise_w"])


def _battery_left_out(s):
    battery = sum(v for k, v in s["mass_items_g"].items() if "battery" in k.lower())
    s["takeoff_mass_g"] = s["takeoff_mass_g"] - battery


def _no_reserve(s):
    s["power"]["reserve_fraction"] = 0.0


def _too_high(s):
    s["mission"]["height_m"] = 130.0


FAULTS = {
    "units": [
        ("U1", "Wing area typed in square decimeters, not square meters", "C1", _area_dm2),
        ("U2", "Tailplane arm typed in millimeters, not meters", "C6", _arm_mm),
        ("U3", "Stall speed worked out from mass in kilograms where weight in newtons belongs", "C3",
         _stall_from_mass),
        ("U4", "Battery energy typed in milliwatt-hours, not watt-hours", "C15", _battery_mwh),
    ],
    "stability": [
        ("S1", "Center of gravity placed behind the neutral point", "C7", _cg_aft),
        ("S2", "Tailplane far too small for the wing", "C6", _small_tail),
    ],
    "performance": [
        ("P1", "Cruise speed set below the stall speed", "C4", _slow_cruise),
        ("P2", "Battery left out of the stated takeoff mass", "C2", _battery_left_out),
        ("P3", "Battery reserve set to zero", "C9", _no_reserve),
        ("P4", "Survey height above the 120 m limit", "C10", _too_high),
    ],
}


def plant(seed=None, source=SOURCE):
    """Returns (faulted sheet, list of (id, description, check id))."""
    rng = random.Random(seed)
    design = sheet.load(source)
    faulted = copy.deepcopy(design)
    chosen = [rng.choice(FAULTS[group]) for group in ("stability", "performance", "units")]
    for _, _, _, apply in chosen:
        apply(faulted)
    faulted["name"] = "Mapping wing design sheet, submitted for review"
    return faulted, [(fid, text, check_id) for fid, text, check_id, _ in chosen]


def seal(answers, path=SEALED):
    blob = base64.b64encode(json.dumps(answers).encode()).decode()
    with open(path, "w") as handle:
        handle.write(blob + "\n")


def unseal(path=SEALED):
    with open(path) as handle:
        return json.loads(base64.b64decode(handle.read().strip()).decode())


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=("plant", "reveal", "list"))
    parser.add_argument("--seed", type=int, default=None)
    args = parser.parse_args(argv)
    if args.command == "list":
        for group, faults in FAULTS.items():
            for fid, text, _, _ in faults:
                print("%-12s %s" % (group, text))
        return 0
    if args.command == "plant":
        if os.path.exists(SEALED):
            print("%s already exists. Run reveal first, then delete it." % SEALED)
            return 1
        faulted, answers = plant(args.seed)
        sheet.save(faulted, FAULTED)
        seal(answers)
        print("Planted 3 errors. Wrote %s and %s." % (FAULTED, SEALED))
        print("Print the sheet with: python3 tools/check_sheet.py %s --stated-only" % FAULTED)
        return 0
    if not os.path.exists(SEALED):
        print("No %s here. Run plant first." % SEALED)
        return 1
    for fid, text, check_id in unseal():
        print("%s  %s  (check %s)" % (fid, text, check_id))
    return 0


if __name__ == "__main__":
    sys.exit(main())
