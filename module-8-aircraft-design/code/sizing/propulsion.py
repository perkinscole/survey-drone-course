"""Matching motors and propellers to a design from a thrust stand table.

The table is the one you measured in Module 3 Lesson 2: for one motor,
thrust in grams against electrical power in watts.
"""

import csv


def read_thrust_table(path):
    """Read a CSV with the columns thrust_g and watts (one motor). Lines starting with # are skipped.

    Returns a list of (thrust_g, watts) sorted by thrust.
    """
    rows = []
    with open(path, newline="") as handle:
        reader = csv.DictReader(line for line in handle if not line.startswith("#"))
        for row in reader:
            rows.append((float(row["thrust_g"]), float(row["watts"])))
    if len(rows) < 2:
        raise ValueError("the thrust table needs at least two rows")
    rows.sort()
    return rows


def max_thrust_g(table):
    return table[-1][0]


def watts_at_thrust(table, thrust_g):
    """Electrical watts one motor draws at thrust_g, by straight-line interpolation."""
    if thrust_g < table[0][0] or thrust_g > table[-1][0]:
        raise ValueError("thrust %.0f g is outside the measured table (%.0f to %.0f g)"
                         % (thrust_g, table[0][0], table[-1][0]))
    for (t0, w0), (t1, w1) in zip(table, table[1:]):
        if t0 <= thrust_g <= t1:
            if t1 == t0:
                return w0
            return w0 + (w1 - w0) * (thrust_g - t0) / (t1 - t0)
    raise ValueError("thrust not bracketed")


def hover_point(table, mass_g, motors=4, other_w=0.0):
    """Hover numbers for an aircraft of mass_g on `motors` copies of the measured motor."""
    per_motor = mass_g / motors
    watts = watts_at_thrust(table, per_motor)
    return {
        "thrust_per_motor_g": per_motor,
        "watts_per_motor": watts,
        "g_per_w": per_motor / watts,
        "hover_w": watts * motors + other_w,
        "hover_fraction_of_max": per_motor / max_thrust_g(table),
        "thrust_to_weight": motors * max_thrust_g(table) / mass_g,
    }


def thrust_to_weight_one_out(table, mass_g, motors):
    """Thrust to weight with one motor stopped.

    This is only the thrust left. A four-motor aircraft cannot hold its attitude on
    three, whatever this number says, because each motor is needed for balance.
    """
    if motors < 2:
        raise ValueError("needs at least two motors")
    return (motors - 1) * max_thrust_g(table) / mass_g
