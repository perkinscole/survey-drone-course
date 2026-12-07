#!/usr/bin/env python3
"""Lesson 4: hover numbers for a multirotor or quadplane from your thrust stand table.

    python3 tools/hover_from_table.py data/thrust_table_SYNTHETIC.csv --mass-g 1933
    python3 tools/hover_from_table.py my_thrust_table.csv --mass-g 1933 --motors 6 --prop-diameter 0.254

The table is one motor's thrust in grams against its watts, from Module 3 Lesson 2.
"""

import argparse

from _common import CODE  # noqa: F401
from sizing import air, propulsion, rotor


def report(table, mass_g, motors, prop_diameter_m, other_w, hover_time_s):
    h = propulsion.hover_point(table, mass_g, motors, other_w)
    thrust = air.weight_n(mass_g / 1000.0)
    area = rotor.disc_area_m2(prop_diameter_m, motors)
    ideal = rotor.ideal_hover_power_w(thrust, area)
    one_out = propulsion.thrust_to_weight_one_out(table, mass_g, motors)
    lines = [
        "%d motors, %.0f g takeoff mass" % (motors, mass_g),
        "Hover thrust per motor %.0f g, which is %.0f%% of the highest thrust measured"
        % (h["thrust_per_motor_g"], 100 * h["hover_fraction_of_max"]),
        "Hover power %.0f W (%.1f W per motor, %.2f g/W, plus %.0f W of electronics)"
        % (h["hover_w"], h["watts_per_motor"], h["g_per_w"], other_w),
        "Thrust to weight at the highest step: %.2f to 1" % h["thrust_to_weight"],
        "Disc loading %.0f N per square m, ideal hover power %.0f W, hover efficiency %.2f"
        % (rotor.disc_loading(thrust, area), ideal, ideal / (h["hover_w"] - other_w)),
        "Energy for %.0f s of hover: %.1f Wh" % (hover_time_s, h["hover_w"] * hover_time_s / 3600.0),
        "With one motor stopped, the thrust left is %.2f x weight." % one_out,
    ]
    if motors <= 4:
        lines.append("With four motors or fewer that number does not matter: the aircraft cannot keep "
                     "its balance with one stopped.")
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("thrust_table_csv")
    parser.add_argument("--mass-g", type=float, required=True)
    parser.add_argument("--motors", type=int, default=4)
    parser.add_argument("--prop-diameter", type=float, default=0.254, help="m")
    parser.add_argument("--other-w", type=float, default=10.0)
    parser.add_argument("--hover-time-s", type=float, default=90.0)
    args = parser.parse_args(argv)
    table = propulsion.read_thrust_table(args.thrust_table_csv)
    print(report(table, args.mass_g, args.motors, args.prop_diameter, args.other_w, args.hover_time_s))


if __name__ == "__main__":
    main()
