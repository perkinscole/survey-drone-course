#!/usr/bin/env python3
"""Lesson 1: quadcopter against fixed wing for a marsh survey, from your own numbers.

    python3 tools/trade_study.py
    python3 tools/trade_study.py --wing designs/my_fixed_wing.json     (after Lesson 2)
    python3 tools/trade_study.py --quad-height 90 --quad-speed 7

The quadcopter side comes from my_numbers.json, which holds what you measured in
Modules 2 and 3 (until that file exists, data/numbers_course_guesses.json is used). The fixed wing side comes from a design sheet. Until you have
your own, it uses designs/review_sheet.json as a stand-in.
"""

import argparse
import os

from _common import CODE, DEFAULT_NUMBERS, load_numbers, warn_unmeasured
from sizing import air, energy, rotor, sheet, survey

SITES_HA = (1, 3, 6, 10, 15, 20, 30, 50)


def quad_case(n, height_m, speed_ms, turn_s, overhead_s):
    """Numbers for the survey quadcopter. It is assumed to use hover power while flying lines."""
    mass_kg = n["takeoff_mass_g"] / 1000.0
    hover_w = energy.hover_power_from_g_per_w(n["takeoff_mass_g"], n["hover_g_per_w"], n["other_w"])
    usable = energy.usable_wh(n["battery_wh"])
    area = rotor.disc_area_m2(n["prop_diameter_m"], 4)
    thrust = air.weight_n(mass_kg)
    return {
        "name": "Quadcopter",
        "speed_ms": speed_ms,
        "height_m": height_m,
        "power_w": hover_w,
        "minutes": energy.endurance_min(usable, hover_w),
        "spacing_m": survey.line_spacing_m(height_m, long_side="across"),
        "max_ground_speed_ms": survey.max_ground_speed_ms(height_m, n["capture_time_s"], long_side="across"),
        "gsd_cm": 100 * survey.gsd_m(height_m),
        "turn_s": turn_s,
        "overhead_s": overhead_s,
        "equivalent_ld": energy.equivalent_lift_to_drag(mass_kg, speed_ms, hover_w),
        "disc_loading": rotor.disc_loading(thrust, area),
        "ideal_hover_w": rotor.ideal_hover_power_w(thrust, area),
        "hover_efficiency": rotor.hover_efficiency(thrust, area, hover_w - n["other_w"]),
        "mass_kg": mass_kg,
    }


def wing_case(design, capture_time_s):
    """Numbers for a fixed wing or quadplane design sheet."""
    d = sheet.derive(design)
    m = design["mission"]
    cruise = float(design["speeds"]["cruise_ms"])
    height = float(m["height_m"])
    side = m["camera_long_side"]
    usable = d["usable_wh"] - d.get("hover_wh", 0.0)
    return {
        "name": "Quadplane" if design["family"] == "quadplane" else "Fixed wing",
        "speed_ms": cruise,
        "height_m": height,
        "power_w": d["cruise_w"],
        "minutes": energy.endurance_min(usable, d["cruise_w"]),
        "spacing_m": d["line_spacing_m"],
        "max_ground_speed_ms": survey.max_ground_speed_ms(height, capture_time_s, long_side=side),
        "gsd_cm": 100 * d["gsd_m"],
        "turn_s": float(m["turn_s"]),
        "overhead_s": float(m["overhead_s"]),
        "equivalent_ld": d["equivalent_l_over_d"],
        "wing_loading": d["wing_loading_n_m2"],
        "stall_ms": d["stall_ms"],
        "mass_kg": float(design["takeoff_mass_g"]) / 1000.0,
    }


def flights(case, site_ha):
    return survey.flights_needed(site_ha, case["speed_ms"], case["spacing_m"], case["turn_s"],
                                 case["minutes"], case["overhead_s"])


def per_flight_ha(case):
    return survey.area_per_flight_ha(case["speed_ms"], case["spacing_m"], case["turn_s"],
                                     case["minutes"], case["overhead_s"])


def report(quad, wing_c, packs, sight_limit_m):
    lines = []
    row = "%-34s %12s %12s"
    lines.append(row % ("", quad["name"], wing_c["name"]))
    for label, key, fmt in (
            ("Takeoff mass, kg", "mass_kg", "%.2f"),
            ("Survey height, m", "height_m", "%.0f"),
            ("Ground sample distance, cm", "gsd_cm", "%.1f"),
            ("Survey speed, m/s", "speed_ms", "%.1f"),
            ("Fastest speed the camera allows", "max_ground_speed_ms", "%.1f"),
            ("Line spacing, m", "spacing_m", "%.1f"),
            ("Battery power on the lines, W", "power_w", "%.0f"),
            ("Minutes to the 30% reserve", "minutes", "%.1f"),
            ("Weight x speed / battery power", "equivalent_ld", "%.2f")):
        lines.append(row % (label, fmt % quad[key], fmt % wing_c[key]))
    lines.append(row % ("Square site covered in one flight", "%.1f ha" % per_flight_ha(quad),
                        "%.1f ha" % per_flight_ha(wing_c)))
    lines.append("")
    lines.append("Hover check on the quadcopter: disc loading %.0f N per square meter, ideal hover power %.0f W,"
                 % (quad["disc_loading"], quad["ideal_hover_w"]))
    lines.append("hover efficiency %.2f (ideal power over the power your motors drew)." % quad["hover_efficiency"])
    lines.append("Fixed wing: wing loading %.0f N per square meter, stall %.1f m/s."
                 % (wing_c["wing_loading"], wing_c["stall_ms"]))
    lines.append("")
    lines.append("Flights needed for a square site. You own %d packs, so more than %d flights means"
                 " going home to charge." % (packs, packs))
    lines.append("%8s %12s %12s %10s" % ("site ha", quad["name"], wing_c["name"], "side m"))
    for site in SITES_HA:
        side = (site * 10000.0) ** 0.5
        q, w = flights(quad, site), flights(wing_c, site)
        note = ""
        if q > packs >= w:
            note = "quadcopter runs out of packs"
        # The pilot stands at the middle of one edge, on dry ground (MR-10). The far corners are the farthest points.
        if 1.118 * side > sight_limit_m:
            note = (note + ". " if note else "") + "needs more than one pilot position to stay in sight"
        lines.append(("%8d %12d %12d %10.0f  %s" % (site, q, w, side, note)).rstrip())
    for case in (quad, wing_c):
        if case["speed_ms"] > case["max_ground_speed_ms"]:
            lines.append("WARNING: the %s is faster than the camera can keep 75%% overlap at this height."
                         % case["name"].lower())
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--numbers", default=DEFAULT_NUMBERS,
                        help="default: my_numbers.json if it exists, else the course guesses")
    parser.add_argument("--wing", default=os.path.join(CODE, "designs", "review_sheet.json"),
                        help="design sheet for the fixed wing side")
    parser.add_argument("--quad-height", type=float, default=60.0, help="MR-3 survey height")
    parser.add_argument("--quad-speed", type=float, default=5.0, help="AIRCRAFT.md survey speed")
    parser.add_argument("--quad-turn-s", type=float, default=8.0, help="seconds per turn between lines (a guess)")
    parser.add_argument("--quad-overhead-s", type=float, default=120.0,
                        help="seconds per flight not on lines (a guess)")
    args = parser.parse_args(argv)
    n, unmeasured = load_numbers(args.numbers)
    quad = quad_case(n, args.quad_height, args.quad_speed, args.quad_turn_s, args.quad_overhead_s)
    wing_c = wing_case(sheet.load(args.wing), n["capture_time_s"])
    print(report(quad, wing_c, int(n["packs"]), n["sight_limit_m"]))
    print()
    print(warn_unmeasured(unmeasured))
    print("Quadcopter side read from %s" % os.path.relpath(args.numbers))
    print("Fixed wing side read from %s" % os.path.relpath(args.wing))


if __name__ == "__main__":
    main()
