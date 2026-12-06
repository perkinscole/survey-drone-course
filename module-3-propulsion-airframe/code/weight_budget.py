#!/usr/bin/env python3
"""Weight budget and endurance arithmetic for Module 3 Lesson 1.

Reads the weight budget CSV, adds it up and checks it against the mission:

  MR-8  takeoff weight 2.0 kg or less
  MR-7  survey flight of 12 minutes or less, landing with 30% battery left
  AIRCRAFT.md targets: thrust to weight 2 to 1 or more

Everything here is arithmetic. The two numbers it cannot know are the
motor's grams per watt at hover and its full thrust. Lesson 1 uses an
estimate. Lesson 2 measures them on the thrust stand, then you run this
again with the measured values.

Example
  python3 weight_budget.py weight_budget_template.csv
  python3 weight_budget.py ../../build-record/parts/weight_budget.csv \
      --g-per-w 7.4 --max-thrust-g 1080
"""

import argparse
import csv
import sys

MR8_MAX_TAKEOFF_G = 2000.0
MR7_FLIGHT_MIN = 12.0
MR7_RESERVE = 0.30
THRUST_TO_WEIGHT_TARGET = 2.0
MOTORS = 4
PACK_NOMINAL_V = 14.8       # 4S, AIRCRAFT.md
PACK_CAPACITY_AH = 5.0      # 5000 mAh, AIRCRAFT.md


def read_budget(path):
    """Return a list of row dicts. measured_g is None where the cell is blank."""
    rows = []
    with open(path, newline="") as f:
        lines = (line for line in f if line.strip() and not line.startswith("#"))
        for row in csv.DictReader(lines):
            measured = (row.get("measured_g") or "").strip()
            rows.append({
                "item": row["item"],
                "group": row["group"],
                "qty": int(row["qty"]),
                "estimate_g": float(row["estimate_g"]),
                "measured_g": float(measured) if measured else None,
            })
    return rows


def line_weight(row):
    """Weight of one budget line. A measurement always beats an estimate."""
    unit = row["measured_g"] if row["measured_g"] is not None else row["estimate_g"]
    return row["qty"] * unit


def total_weight(rows):
    return sum(line_weight(r) for r in rows)


def group_totals(rows):
    totals = {}
    for r in rows:
        totals[r["group"]] = totals.get(r["group"], 0.0) + line_weight(r)
    return totals


def measured_fraction(rows):
    """Share of the total weight that comes from measured lines, 0 to 1."""
    total = total_weight(rows)
    if total == 0:
        return 0.0
    measured = sum(line_weight(r) for r in rows if r["measured_g"] is not None)
    return measured / total


def hover_thrust_per_motor(takeoff_g):
    return takeoff_g / MOTORS


def required_max_thrust_per_motor(takeoff_g, ratio=THRUST_TO_WEIGHT_TARGET):
    return ratio * takeoff_g / MOTORS


def battery_energy_wh(volts=PACK_NOMINAL_V, amp_hours=PACK_CAPACITY_AH):
    return volts * amp_hours


def hover_power_w(takeoff_g, g_per_w, other_w):
    """Electrical power in hover: motors plus everything else on the aircraft."""
    return takeoff_g / g_per_w + other_w


def endurance_min(takeoff_g, g_per_w, other_w, reserve=MR7_RESERVE, energy_wh=None):
    """Minutes of hover before the pack is down to the reserve."""
    if energy_wh is None:
        energy_wh = battery_energy_wh()
    usable_wh = energy_wh * (1.0 - reserve)
    return 60.0 * usable_wh / hover_power_w(takeoff_g, g_per_w, other_w)


def report(rows, g_per_w, other_w, max_thrust_g=None):
    total = total_weight(rows)
    lines = []
    lines.append("%-12s %8s" % ("group", "grams"))
    for group, grams in sorted(group_totals(rows).items()):
        lines.append("%-12s %8.0f" % (group, grams))
    lines.append("%-12s %8.0f" % ("TOTAL", total))
    lines.append("")
    lines.append("Measured share of the total: %.0f%%" % (100 * measured_fraction(rows)))
    margin = MR8_MAX_TAKEOFF_G - total
    lines.append("MR-8 limit %.0f g. Margin %.0f g. %s" % (
        MR8_MAX_TAKEOFF_G, margin, "PASS" if margin >= 0 else "FAIL"))
    lines.append("Hover thrust per motor: %.0f g" % hover_thrust_per_motor(total))
    need = required_max_thrust_per_motor(total)
    lines.append("Full thrust needed per motor for 2 to 1: %.0f g" % need)
    if max_thrust_g is not None:
        ratio = MOTORS * max_thrust_g / total
        lines.append("Measured full thrust %.0f g per motor gives %.2f to 1. %s" % (
            max_thrust_g, ratio, "PASS" if ratio >= THRUST_TO_WEIGHT_TARGET else "FAIL"))
        lines.append("Hover thrust is %.0f%% of full thrust (target 50%% or less)" % (
            100 * hover_thrust_per_motor(total) / max_thrust_g))
    energy = battery_energy_wh()
    lines.append("Battery energy: %.1f V x %.1f Ah = %.1f Wh, %.1f Wh usable with %.0f%% reserve" % (
        PACK_NOMINAL_V, PACK_CAPACITY_AH, energy, energy * (1 - MR7_RESERVE), 100 * MR7_RESERVE))
    power = hover_power_w(total, g_per_w, other_w)
    lines.append("Hover power at %.1f g/W plus %.0f W for electronics: %.0f W" % (g_per_w, other_w, power))
    minutes = endurance_min(total, g_per_w, other_w)
    lines.append("Hover time to the reserve: %.1f min. MR-7 needs %.0f min. %s" % (
        minutes, MR7_FLIGHT_MIN, "PASS" if minutes >= MR7_FLIGHT_MIN else "FAIL"))
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("budget_csv")
    parser.add_argument("--g-per-w", type=float, default=7.0,
                        help="grams of thrust per watt at hover. 7.0 is the Lesson 1 guess. Replace with the thrust stand value")
    parser.add_argument("--other-w", type=float, default=10.0,
                        help="watts drawn by the autopilot, radios, Pi and camera. 10 is a guess. Measure it with the watt meter")
    parser.add_argument("--max-thrust-g", type=float, default=None,
                        help="measured full thrust of one motor in grams, from the thrust stand")
    args = parser.parse_args(argv)
    print(report(read_budget(args.budget_csv), args.g_per_w, args.other_w, args.max_thrust_g))
    return 0


if __name__ == "__main__":
    sys.exit(main())
