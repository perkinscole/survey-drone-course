"""Design sheets: one JSON file per aircraft design, and the checks a design review runs on it.

A sheet holds what the designer states. derive() works out what follows from it.
check() compares the two and applies the course rules. Every check has an ID
(C1 to C15) so a review can point at it.
"""

import json
import math

from . import air, wing, drag, rotor, energy, stability, survey

FAMILIES = ("glider", "fixed_wing", "quadplane")

# Course rules. Each is a starting value, not a law of nature. TO-VERIFY.md says where each comes from.
CRUISE_OVER_STALL = 1.3
HAND_LAUNCH_STALL_MS = 9.0
TAIL_VOLUME_H = (0.30, 0.80)
TAIL_VOLUME_V = (0.02, 0.08)
STATIC_MARGIN = (0.05, 0.20)
MIN_RESERVE = 0.30            # MR-7
MAX_GSD_M = 0.03              # MR-2
HEIGHT_M = (50.0, 120.0)      # MR-3
MIN_THRUST_TO_WEIGHT = 2.0    # AIRCRAFT.md target
HOVER_EFFICIENCY = (0.20, 0.80)
BATTERY_WH_PER_KG = (80.0, 270.0)


class NotFilled(ValueError):
    """Raised when a sheet still has empty (null) fields."""


def load(path):
    with open(path) as handle:
        return json.load(handle)


def save(sheet, path):
    with open(path, "w") as handle:
        json.dump(sheet, handle, indent=2)
        handle.write("\n")


def empty_fields(sheet, prefix=""):
    """Names of every field that is still null."""
    found = []
    for key, value in sheet.items():
        name = prefix + key
        if value is None:
            found.append(name)
        elif isinstance(value, dict):
            found.extend(empty_fields(value, name + "."))
    return found


def derive(sheet):
    """Work out everything that follows from the stated numbers."""
    missing = empty_fields(sheet)
    if missing:
        raise NotFilled("not filled in: " + ", ".join(missing))
    family = sheet["family"]
    if family not in FAMILIES:
        raise ValueError("family must be one of %s" % (FAMILIES,))

    d = {}
    mass_g = float(sheet["takeoff_mass_g"])
    d["mass_sum_g"] = float(sum(sheet["mass_items_g"].values()))
    d["weight_n"] = air.weight_n(mass_g / 1000.0)

    w = sheet["wing"]
    span, area = float(w["span_m"]), float(w["area_m2"])
    d["aspect_ratio"] = wing.aspect_ratio(span, area)
    d["mean_chord_m"] = wing.mean_chord(span, area)
    d["wing_loading_n_m2"] = wing.wing_loading(d["weight_n"], area)
    d["wing_loading_g_dm2"] = wing.wing_loading_g_dm2(mass_g, area)
    d["stall_ms"] = wing.stall_speed(d["weight_n"], area, float(w["cl_max"]))

    cruise = float(sheet["speeds"]["cruise_ms"])
    d["cruise_cl"] = wing.cl_required(d["weight_n"], cruise, area)
    d["cruise_over_stall"] = cruise / d["stall_ms"]
    d["reynolds_cruise"] = wing.reynolds(cruise, d["mean_chord_m"])

    cd0, e = float(sheet["drag"]["cd0"]), float(sheet["drag"]["oswald_e"])
    d["cruise_l_over_d"] = drag.lift_to_drag(d["cruise_cl"], cd0, d["aspect_ratio"], e)
    d["best_glide_cl"], d["best_l_over_d"] = drag.best_glide(cd0, d["aspect_ratio"], e)
    d["cruise_aero_w"] = drag.power_required_w(d["weight_n"], cruise, area, cd0, d["aspect_ratio"], e)

    t = sheet["tail"]
    d["tail_aspect_ratio"] = wing.aspect_ratio(float(t["h_span_m"]), float(t["h_area_m2"]))
    d["tail_volume_h"] = stability.tail_volume_h(float(t["h_area_m2"]), float(t["h_arm_m"]),
                                                 area, d["mean_chord_m"])
    d["tail_volume_v"] = stability.tail_volume_v(float(t["v_area_m2"]), float(t["v_arm_m"]), area, span)
    d["neutral_point_frac"] = stability.neutral_point(d["aspect_ratio"], d["tail_aspect_ratio"],
                                                      d["tail_volume_h"])
    d["neutral_point_m"] = d["neutral_point_frac"] * d["mean_chord_m"]
    d["cg_frac"] = float(sheet["cg_aft_of_le_m"]) / d["mean_chord_m"]
    d["static_margin"] = stability.static_margin(d["neutral_point_frac"], d["cg_frac"])

    if family == "glider":
        return d

    p = sheet["power"]
    d["usable_wh"] = energy.usable_wh(float(p["battery_wh"]), float(p["reserve_fraction"]))
    d["cruise_w"] = energy.cruise_electrical_w(d["cruise_aero_w"], float(p["propulsion_efficiency"]),
                                               float(p["other_w"]))
    d["cruise_minutes_to_reserve"] = energy.endurance_min(d["usable_wh"], d["cruise_w"])
    d["equivalent_l_over_d"] = energy.equivalent_lift_to_drag(mass_g / 1000.0, cruise, d["cruise_w"])

    m = sheet["mission"]
    height, side = float(m["height_m"]), m["camera_long_side"]
    d["gsd_m"] = survey.gsd_m(height)
    d["line_spacing_m"] = survey.line_spacing_m(height, long_side=side)
    d["trigger_distance_m"] = survey.trigger_distance_m(height, long_side=side)
    d["max_ground_speed_ms"] = survey.max_ground_speed_ms(height, float(m["capture_time_s"]), long_side=side)
    line_s, d["lines"] = survey.survey_time_s(float(m["site_ha"]), cruise, d["line_spacing_m"],
                                              float(m["turn_s"]), float(m["line_length_m"]))
    d["cruise_time_s"] = line_s + float(m["overhead_s"])
    d["mission_wh"] = d["cruise_w"] * d["cruise_time_s"] / 3600.0

    if family == "quadplane":
        v = sheet["vtol"]
        d["disc_area_m2"] = rotor.disc_area_m2(float(v["prop_diameter_m"]), int(v["rotor_count"]))
        d["disc_loading_n_m2"] = rotor.disc_loading(d["weight_n"], d["disc_area_m2"])
        d["ideal_hover_w"] = rotor.ideal_hover_power_w(d["weight_n"], d["disc_area_m2"])
        d["hover_w"] = energy.hover_power_from_g_per_w(mass_g, float(v["hover_g_per_w"]), float(p["other_w"]))
        d["hover_efficiency"] = d["ideal_hover_w"] / (d["hover_w"] - float(p["other_w"]))
        d["thrust_to_weight"] = int(v["rotor_count"]) * float(v["max_thrust_per_motor_g"]) / mass_g
        d["hover_wh"] = d["hover_w"] * float(v["hover_time_s"]) / 3600.0
        d["mission_wh"] += d["hover_wh"]

    d["energy_margin_wh"] = d["usable_wh"] - d["mission_wh"]
    return d


def _result(check_id, ok, message, warn=False):
    status = "PASS" if ok else ("WARN" if warn else "FAIL")
    return (check_id, status, message)


def _within(stated, computed, tolerance):
    return abs(stated - computed) <= tolerance * abs(computed)


def check(sheet):
    """Run the design review checks. Returns a list of (id, status, message)."""
    d = derive(sheet)
    family = sheet["family"]
    out = []
    span, area = float(sheet["wing"]["span_m"]), float(sheet["wing"]["area_m2"])
    mass_g = float(sheet["takeoff_mass_g"])

    # C1 plausibility. Most unit mistakes land here.
    problems = []
    if not 0.1 <= span <= 5.0:
        problems.append("span %.3g m" % span)
    if not 3.0 <= d["aspect_ratio"] <= 15.0:
        problems.append("aspect ratio %.3g" % d["aspect_ratio"])
    if not 2.0 <= mass_g <= 25000.0:
        problems.append("takeoff mass %.3g g" % mass_g)
    if not 0.2 <= float(sheet["wing"]["cl_max"]) <= 1.6:
        problems.append("CL max %.3g" % float(sheet["wing"]["cl_max"]))
    out.append(_result("C1", not problems,
                       "sizes are plausible (span %.2f m, aspect ratio %.1f, chord %.3f m)"
                       % (span, d["aspect_ratio"], d["mean_chord_m"]) if not problems
                       else "not plausible, look for a unit mistake: " + "; ".join(problems)))

    # C2 mass adds up.
    out.append(_result("C2", _within(mass_g, d["mass_sum_g"], 0.02),
                       "takeoff mass %.0f g stated, the items add to %.0f g" % (mass_g, d["mass_sum_g"])))

    # C3 stated stall speed follows from weight, area and CL max.
    stated_stall = float(sheet["speeds"]["stall_ms"])
    out.append(_result("C3", _within(stated_stall, d["stall_ms"], 0.05),
                       "stall speed %.2f m/s stated, %.2f m/s from weight, wing area and CL max"
                       % (stated_stall, d["stall_ms"])))

    # C4 cruise well above stall.
    out.append(_result("C4", d["cruise_over_stall"] >= CRUISE_OVER_STALL,
                       "cruise is %.2f x stall speed (rule: %.1f or more)"
                       % (d["cruise_over_stall"], CRUISE_OVER_STALL)))

    # C5 launch.
    if sheet.get("launch") == "hand":
        out.append(_result("C5", d["stall_ms"] <= HAND_LAUNCH_STALL_MS,
                           "hand launch: stall %.1f m/s (course rule: %.0f m/s or less)"
                           % (d["stall_ms"], HAND_LAUNCH_STALL_MS)))

    # C6 tail volumes.
    ok_h = TAIL_VOLUME_H[0] <= d["tail_volume_h"] <= TAIL_VOLUME_H[1]
    ok_v = TAIL_VOLUME_V[0] <= d["tail_volume_v"] <= TAIL_VOLUME_V[1]
    out.append(_result("C6", ok_h and ok_v,
                       "tail volumes: horizontal %.2f (rule %.2f to %.2f), vertical %.3f (rule %.2f to %.2f)"
                       % (d["tail_volume_h"], TAIL_VOLUME_H[0], TAIL_VOLUME_H[1],
                          d["tail_volume_v"], TAIL_VOLUME_V[0], TAIL_VOLUME_V[1])))

    # C7 static margin.
    sm = d["static_margin"]
    if sm < 0:
        msg = ("center of gravity at %.0f%% of chord is BEHIND the neutral point at %.0f%%: unstable"
               % (100 * d["cg_frac"], 100 * d["neutral_point_frac"]))
    else:
        msg = ("static margin %.0f%% of chord (rule %.0f%% to %.0f%%). CG at %.0f%%, neutral point at %.0f%%"
               % (100 * sm, 100 * STATIC_MARGIN[0], 100 * STATIC_MARGIN[1],
                  100 * d["cg_frac"], 100 * d["neutral_point_frac"]))
    out.append(_result("C7", STATIC_MARGIN[0] <= sm <= STATIC_MARGIN[1], msg))

    if family == "glider":
        return out

    p, m = sheet["power"], sheet["mission"]
    cruise = float(sheet["speeds"]["cruise_ms"])

    # C8 stated cruise power follows from the drag polar.
    out.append(_result("C8", _within(float(p["cruise_w"]), d["cruise_w"], 0.10),
                       "cruise power %.0f W stated, %.0f W from the drag polar and efficiency"
                       % (float(p["cruise_w"]), d["cruise_w"])))

    # C9 energy closes with the reserve kept.
    reserve_ok = float(p["reserve_fraction"]) >= MIN_RESERVE
    out.append(_result("C9", reserve_ok and d["energy_margin_wh"] >= 0,
                       "mission needs %.1f Wh, %.1f Wh usable with a %.0f%% reserve (MR-7 needs 30%% or more)"
                       % (d["mission_wh"], d["usable_wh"], 100 * float(p["reserve_fraction"]))))

    # C10 camera and height.
    height = float(m["height_m"])
    cam_ok = HEIGHT_M[0] <= height <= HEIGHT_M[1] and d["gsd_m"] <= MAX_GSD_M
    out.append(_result("C10", cam_ok,
                       "height %.0f m (MR-3: %.0f to %.0f m), %.1f cm per pixel (MR-2: 3 cm or less)"
                       % (height, HEIGHT_M[0], HEIGHT_M[1], 100 * d["gsd_m"])))

    # C11 the camera keeps up, and the aircraft makes headway.
    wind = float(m["wind_ms"])
    limit = d["max_ground_speed_ms"]
    if cruise > limit:
        out.append(_result("C11", False,
                           "cruise %.1f m/s is faster than the camera can keep overlap (%.1f m/s)" % (cruise, limit)))
    elif cruise <= wind:
        out.append(_result("C11", False,
                           "cruise %.1f m/s makes no headway against the %.0f m/s wind limit" % (cruise, wind)))
    elif cruise + wind > limit:
        out.append(_result("C11", False,
                           "with a %.0f m/s tailwind the ground speed is %.1f m/s, over the camera's %.1f m/s. "
                           "Fly the lines across the wind, or set a lower wind limit for this design"
                           % (wind, cruise + wind, limit), warn=True))
    else:
        out.append(_result("C11", True, "camera keeps overlap up to %.1f m/s over the ground" % limit))

    # C12 line of sight.
    out.append(_result("C12", float(m["farthest_point_m"]) <= float(m["sight_limit_m"]),
                       "farthest point of the flight is %.0f m from the pilot, sight limit %.0f m"
                       % (float(m["farthest_point_m"]), float(m["sight_limit_m"]))))

    # C13 hover, for a quadplane.
    if family == "quadplane":
        eff = d["hover_efficiency"]
        ok = (d["thrust_to_weight"] >= MIN_THRUST_TO_WEIGHT
              and HOVER_EFFICIENCY[0] <= eff <= HOVER_EFFICIENCY[1])
        out.append(_result("C13", ok,
                           "hover: thrust to weight %.2f (target 2 or more), %.0f W, "
                           "hover efficiency %.2f (plausible range %.2f to %.2f)"
                           % (d["thrust_to_weight"], d["hover_w"], eff,
                              HOVER_EFFICIENCY[0], HOVER_EFFICIENCY[1])))

    # C14 mass limit.
    if sheet.get("mass_limit_g") is not None:
        out.append(_result("C14", mass_g <= float(sheet["mass_limit_g"]),
                           "takeoff mass %.0f g against a limit of %.0f g" % (mass_g, float(sheet["mass_limit_g"]))))

    # C15 battery energy is believable for its weight.
    battery_g = sum(v for k, v in sheet["mass_items_g"].items() if "battery" in k.lower())
    if battery_g > 0:
        per_kg = float(p["battery_wh"]) / (battery_g / 1000.0)
        out.append(_result("C15", BATTERY_WH_PER_KG[0] <= per_kg <= BATTERY_WH_PER_KG[1],
                           "battery holds %.0f Wh per kg of pack (plausible range %.0f to %.0f)"
                           % (per_kg, BATTERY_WH_PER_KG[0], BATTERY_WH_PER_KG[1])))
    return out


def passed(results):
    return all(status != "FAIL" for _, status, _ in results)


def format_results(results):
    lines = ["%-4s %-4s %s" % row for row in results]
    lines.append("RESULT: %s" % ("PASS" if passed(results) else "FAIL"))
    return "\n".join(lines)


def format_stated(sheet):
    """The sheet as its author wrote it, with nothing worked out. Used for the fault hunt."""
    lines = ["# Design sheet: %s" % sheet.get("name", "unnamed"), "", "Family: %s" % sheet["family"]]
    if sheet.get("launch"):
        lines.append("Launch: %s" % sheet["launch"])
    lines += ["", "| Mass item | grams |", "| --- | --- |"]
    for key, value in sheet["mass_items_g"].items():
        lines.append("| %s | %s |" % (key, value))
    lines.append("| **Takeoff mass, stated** | **%s** |" % sheet["takeoff_mass_g"])
    if sheet.get("mass_limit_g") is not None:
        lines.append("| Mass limit | %s |" % sheet["mass_limit_g"])
    lines += ["", "| Quantity | Stated value |", "| --- | --- |"]

    def rows(section, labels):
        for key, label in labels:
            if key in sheet.get(section, {}):
                lines.append("| %s | %s |" % (label, sheet[section][key]))

    rows("wing", [("span_m", "Wing span, m"), ("area_m2", "Wing area, square m"), ("cl_max", "CL max")])
    rows("tail", [("h_area_m2", "Tailplane area, square m"), ("h_span_m", "Tailplane span, m"),
                  ("h_arm_m", "Tailplane arm, m"), ("v_area_m2", "Fin area, square m"),
                  ("v_arm_m", "Fin arm, m")])
    lines.append("| Center of gravity aft of the wing leading edge, m | %s |" % sheet["cg_aft_of_le_m"])
    rows("drag", [("cd0", "CD0"), ("oswald_e", "Oswald e")])
    rows("speeds", [("stall_ms", "Stall speed, m/s"), ("cruise_ms", "Cruise speed, m/s")])
    rows("power", [("battery_wh", "Battery energy, Wh"), ("reserve_fraction", "Reserve fraction"),
                   ("propulsion_efficiency", "Propulsion efficiency"), ("other_w", "Electronics, W"),
                   ("cruise_w", "Cruise power, W")])
    rows("vtol", [("rotor_count", "Lift rotors"), ("prop_diameter_m", "Lift propeller diameter, m"),
                  ("hover_g_per_w", "Grams per watt at hover thrust"),
                  ("max_thrust_per_motor_g", "Full thrust per motor, g"), ("hover_time_s", "Hover time per flight, s")])
    rows("mission", [("height_m", "Survey height, m"), ("site_ha", "Site per flight, ha"),
                     ("line_length_m", "Line length, m"), ("camera_long_side", "Camera long side"),
                     ("capture_time_s", "Longest capture time, s"), ("wind_ms", "Wind limit, m/s"),
                     ("turn_s", "Time per turn, s"), ("overhead_s", "Time not on lines, s"),
                     ("farthest_point_m", "Farthest point from the pilot, m"),
                     ("sight_limit_m", "Sight limit, m")])
    return "\n".join(lines)


def format_derived(sheet):
    """The numbers that follow from the sheet, as a short table."""
    d = derive(sheet)
    order = [
        ("weight_n", "Weight, N", "%.2f"), ("mass_sum_g", "Mass items add to, g", "%.0f"),
        ("aspect_ratio", "Aspect ratio", "%.2f"), ("mean_chord_m", "Mean chord, m", "%.3f"),
        ("wing_loading_n_m2", "Wing loading, N per square m", "%.1f"),
        ("wing_loading_g_dm2", "Wing loading, g per square dm", "%.1f"),
        ("stall_ms", "Stall speed, m/s", "%.2f"), ("cruise_over_stall", "Cruise over stall", "%.2f"),
        ("cruise_cl", "CL in cruise", "%.2f"), ("reynolds_cruise", "Reynolds number in cruise", "%.0f"),
        ("cruise_l_over_d", "L/D in cruise", "%.1f"), ("best_l_over_d", "Best L/D", "%.1f"),
        ("tail_volume_h", "Horizontal tail volume", "%.2f"), ("tail_volume_v", "Vertical tail volume", "%.3f"),
        ("neutral_point_frac", "Neutral point, fraction of chord", "%.3f"),
        ("neutral_point_m", "Neutral point aft of leading edge, m", "%.3f"),
        ("cg_frac", "Center of gravity, fraction of chord", "%.3f"),
        ("static_margin", "Static margin, fraction of chord", "%.3f"),
        ("cruise_aero_w", "Power the air takes in cruise, W", "%.1f"),
        ("cruise_w", "Battery power in cruise, W", "%.1f"),
        ("cruise_minutes_to_reserve", "Cruise minutes to the reserve", "%.1f"),
        ("equivalent_l_over_d", "Weight x speed / battery power", "%.2f"),
        ("gsd_m", "Ground sample distance, m", "%.4f"), ("line_spacing_m", "Line spacing, m", "%.1f"),
        ("trigger_distance_m", "Distance between photos, m", "%.1f"),
        ("max_ground_speed_ms", "Fastest ground speed for overlap, m/s", "%.1f"),
        ("lines", "Flight lines", "%d"), ("cruise_time_s", "Cruise time per flight, s", "%.0f"),
        ("disc_loading_n_m2", "Disc loading, N per square m", "%.1f"),
        ("ideal_hover_w", "Ideal hover power, W", "%.0f"), ("hover_w", "Hover power, W", "%.0f"),
        ("hover_efficiency", "Hover efficiency", "%.2f"), ("thrust_to_weight", "Thrust to weight", "%.2f"),
        ("hover_wh", "Hover energy per flight, Wh", "%.1f"),
        ("mission_wh", "Energy per flight, Wh", "%.1f"), ("usable_wh", "Usable energy, Wh", "%.1f"),
        ("energy_margin_wh", "Energy margin, Wh", "%.1f"),
    ]
    lines = ["| Worked out | Value |", "| --- | --- |"]
    for key, label, fmt in order:
        if key in d:
            lines.append("| %s | %s |" % (label, fmt % d[key]))
    return "\n".join(lines)
