"""Build Session B: a training mission sheet with planted errors.

The sheet describes a made-up satellite: a parking orbit, a higher target
orbit, the Hohmann transfer between them and the stage that flies it. It is
not a real mission. make_sheet() computes every cell correctly, then plants
four errors of the kinds that have hurt real programs.
"""
import base64
import json
import math
import random

from . import orbits, rocket, transfers
from .constants import MU_EARTH, R_EARTH

# cell name, label, unit, decimal places
CELLS = [
    ("park_alt_km", "Parking orbit altitude", "km", 0),
    ("park_r_km", "Parking orbit radius", "km", 0),
    ("park_v_km_s", "Parking orbit speed", "km/s", 3),
    ("park_T_min", "Parking orbit period", "min", 2),
    ("target_alt_km", "Target orbit altitude", "km", 0),
    ("target_r_km", "Target orbit radius", "km", 0),
    ("target_v_km_s", "Target orbit speed", "km/s", 3),
    ("target_T_min", "Target orbit period", "min", 2),
    ("transfer_a_km", "Transfer ellipse semi-major axis", "km", 0),
    ("dv1_km_s", "First burn", "km/s", 3),
    ("dv2_km_s", "Second burn", "km/s", 3),
    ("dv_total_km_s", "Total delta-v", "km/s", 3),
    ("transfer_time_min", "Transfer time", "min", 1),
    ("ve_km_s", "Stage exhaust velocity", "km/s", 2),
    ("mass_ratio", "Mass ratio needed, full over empty", "", 3),
    ("empty_mass_kg", "Mass at end of burns: satellite plus empty stage", "kg", 0),
    ("propellant_kg", "Propellant to load", "kg", 0),
    ("full_mass_kg", "Mass at start of first burn", "kg", 0),
]

FAULTS = {
    "unit_slip": "A radius was fed to the speed formula in km while mu was in m^3/s^2. The speed came out about 31.6 times too large (the square root of 1000).",
    "altitude_for_radius": "The transfer ellipse's semi-major axis was built from the two ALTITUDES, not the two radii. The transfer time was then computed from that wrong axis.",
    "kepler_broken": "A period was scaled from the other orbit in proportion to radius. Kepler's third law says period goes as radius to the power 1.5, so T^2 / r^3 no longer matches between the two orbits.",
    "mass_ratio_inverted": "The mass ratio was used upside down when it was turned into propellant: empty mass times (1 - 1/ratio), which is the propellant share of the FULL mass, was used where empty mass times (ratio - 1) belongs. The full mass was then added up from that.",
}


def correct_sheet(park_alt_km, target_alt_km, ve_km_s, empty_mass_kg, mu=MU_EARTH):
    r1 = R_EARTH + park_alt_km * 1000.0
    r2 = R_EARTH + target_alt_km * 1000.0
    h = transfers.hohmann(mu, r1, r2)
    ratio = rocket.mass_ratio(h["dv_total"], ve_km_s * 1000.0)
    prop = empty_mass_kg * (ratio - 1.0)
    return {
        "park_alt_km": park_alt_km,
        "park_r_km": r1 / 1000.0,
        "park_v_km_s": orbits.circular_speed(mu, r1) / 1000.0,
        "park_T_min": orbits.period(mu, r1) / 60.0,
        "target_alt_km": target_alt_km,
        "target_r_km": r2 / 1000.0,
        "target_v_km_s": orbits.circular_speed(mu, r2) / 1000.0,
        "target_T_min": orbits.period(mu, r2) / 60.0,
        "transfer_a_km": h["a_transfer"] / 1000.0,
        "dv1_km_s": h["dv1"] / 1000.0,
        "dv2_km_s": h["dv2"] / 1000.0,
        "dv_total_km_s": h["dv_total"] / 1000.0,
        "transfer_time_min": h["time"] / 60.0,
        "ve_km_s": ve_km_s,
        "mass_ratio": ratio,
        "empty_mass_kg": empty_mass_kg,
        "propellant_kg": prop,
        "full_mass_kg": empty_mass_kg + prop,
    }


def plant(sheet, rng, mu=MU_EARTH):
    """Return (faulty copy of the sheet, list of planted faults as dicts)."""
    s = dict(sheet)
    planted = []

    which = rng.choice(["park", "target"])
    r_km = s[which + "_r_km"]
    s[which + "_v_km_s"] = math.sqrt(mu / r_km) / 1000.0
    planted.append({"fault": "unit_slip", "cells": [which + "_v_km_s"]})

    a_wrong_km = (s["park_alt_km"] + s["target_alt_km"]) / 2.0
    s["transfer_a_km"] = a_wrong_km
    s["transfer_time_min"] = math.pi * math.sqrt((a_wrong_km * 1000.0) ** 3 / mu) / 60.0
    planted.append({"fault": "altitude_for_radius", "cells": ["transfer_a_km", "transfer_time_min"]})

    which = rng.choice(["park", "target"])
    other = "target" if which == "park" else "park"
    s[which + "_T_min"] = sheet[other + "_T_min"] * sheet[which + "_r_km"] / sheet[other + "_r_km"]
    planted.append({"fault": "kepler_broken", "cells": [which + "_T_min"]})

    s["propellant_kg"] = s["empty_mass_kg"] * (1.0 - 1.0 / s["mass_ratio"])
    s["full_mass_kg"] = s["empty_mass_kg"] + s["propellant_kg"]
    planted.append({"fault": "mass_ratio_inverted", "cells": ["propellant_kg", "full_mass_kg"]})

    return s, planted


def make_sheet(seed):
    """A faulty sheet and its answer key, the same every time for the same seed."""
    rng = random.Random(seed)
    park = rng.choice([300, 350, 400, 450, 500, 550, 600])
    target = rng.choice([8000, 10000, 12000, 14000, 16000, 18000, 20200, 24000, 28000, 32000])
    ve = rng.choice([2.80, 2.95, 3.10, 3.25, 3.40, 4.30, 4.45])
    empty = rng.choice([900, 1200, 1500, 1800, 2400, 3000])
    good = correct_sheet(park, target, ve, empty)
    bad, planted = plant(good, rng)
    return {"seed": seed, "sheet": bad, "correct": good, "planted": planted}


def fmt(name, value):
    for cell, _label, _unit, places in CELLS:
        if cell == name:
            return "%.*f" % (places, value)
    raise KeyError(name)


def to_markdown(sheet, seed):
    lines = [
        "# Training mission sheet %s" % seed,
        "",
        "**A made-up satellite for a fault hunt. Not a real mission.** Circular orbits around the Earth in one plane, one stage, two burns.",
        "",
        "Constants used: mu = 3.986004418e14 m^3/s^2, Earth radius = 6378.137 km.",
        "",
        "| Row | Quantity | Value | Unit | Your value | Fault? |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for i, (cell, label, unit, _places) in enumerate(CELLS, 1):
        lines.append("| %d | %s | %s | %s | | |" % (i, label, fmt(cell, sheet[cell]), unit))
    lines += ["", "Rows 1, 5, 14 and 16 are the requirements. They are correct. Four errors are planted in the other rows.", ""]
    return "\n".join(lines)


def seal(result):
    """The answer key as one line of base64, so it cannot be read by accident."""
    key = {"seed": result["seed"], "planted": result["planted"],
           "correct": {k: fmt(k, v) for k, v in result["correct"].items()}}
    return base64.b64encode(json.dumps(key).encode()).decode()


def unseal(text):
    return json.loads(base64.b64decode(text.strip()).decode())
