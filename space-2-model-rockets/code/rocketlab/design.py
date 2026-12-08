"""A whole rocket design in one JSON file, and the checks a design must pass.

Lengths in the file are millimetres from the nose tip, masses are grams.
See data/example_rocket.json for the layout.
"""
import json
import math

from . import G0, motors, recovery, sim, stability
from .atmosphere import RHO_SEA_LEVEL

# Limits. The first two come from law and from the safety code. The rest are
# this course's own conservative choices, explained in Lesson 3.
CLASS_1_MAX_LIFTOFF_G = 1500.0      # 14 CFR 101.22(a)(5)
CLASS_1_MAX_PROPELLANT_G = 125.0    # 14 CFR 101.22(a)(1)
MARGIN_MIN_CAL = 1.0                # the one caliber rule of thumb
MARGIN_MAX_CAL = 2.5                # above this the rocket turns hard into the wind
ROD_SPEED_PER_WIND = 3.0            # leave the rod at 3 times the wind speed or more
EJECTION_SPEED_MAX_MS = 10.0        # about one second either side of the peak
DESCENT_RATE_MAX_MS = 5.5           # like a fall from about 1.5 m
DRIFT_MAX_FRACTION = 0.5            # of the field's shortest side


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _fins(d):
    f = d["fins"]
    return dict(count=f["count"], root=f["root_mm"], tip=f["tip_mm"], span=f["span_mm"],
                sweep=f["sweep_mm"], le_from_nose=f["le_from_nose_mm"])


def evaluate(d, dt=0.002):
    """Every predicted number for a design. Returns a flat dict."""
    motor = motors.load(d["motor"]["file"])
    code = motors.parse_code(d["motor"]["code"])
    motor_g = d["motor"].get("weighed_mass_g") or motor.total_kg * 1000.0
    motor_cg = d["motor"]["aft_end_from_nose_mm"] - motor.length_mm / 2.0
    dry_items = [(m["mass_g"], m["cg_from_nose_mm"]) for m in d["masses"]]
    dry_g = sum(m for m, _ in dry_items)
    burnout_motor_g = motor_g - motor.propellant_kg * 1000.0
    dia = d["body"]["diameter_mm"]
    cg_loaded = stability.center_of_gravity(dry_items + [(motor_g, motor_cg)])
    cg_burnout = stability.center_of_gravity(dry_items + [(burnout_motor_g, motor_cg)])
    cp, _ = stability.barrowman_cp(d["nose"]["shape"], d["nose"]["length_mm"], dia, _fins(d))
    rho = d.get("air_density", RHO_SEA_LEVEL)
    flight = sim.simulate(motor, dry_g / 1000.0, dia, d["cd"], delay_s=code["delay_s"], rho=rho,
                          rod_length_m=d.get("rod_length_m", 0.9), dt=dt,
                          motor_mass_kg=motor_g / 1000.0)
    rec = d["recovery"]
    descent_g = dry_g + burnout_motor_g
    rate = recovery.descent_rate_ms(descent_g / 1000.0, recovery.canopy_area_m2(rec["diameter_mm"]),
                                    rec.get("cd", 0.8), rho)
    wind = d.get("design_wind_ms", 4.0)
    deploy_h = flight["ejection_height_m"] if flight.get("ejection_height_m") else flight["apogee_m"]
    out = {
        "name": d.get("name", ""),
        "motor_code": d["motor"]["code"],
        "dry_mass_g": dry_g,
        "motor_mass_g": motor_g,
        "liftoff_mass_g": dry_g + motor_g,
        "propellant_g": motor.propellant_kg * 1000.0,
        "cg_loaded_mm": cg_loaded,
        "cg_burnout_mm": cg_burnout,
        "cp_mm": cp,
        "margin_loaded_cal": stability.margin_calibers(cg_loaded, cp, dia),
        "margin_burnout_cal": stability.margin_calibers(cg_burnout, cp, dia),
        "thrust_to_weight": motor.average_thrust_n / ((dry_g + motor_g) / 1000.0 * G0),
        "design_wind_ms": wind,
        "descent_mass_g": descent_g,
        "descent_rate_ms": rate,
        "equivalent_drop_m": recovery.equivalent_drop_height_m(rate),
        "drift_m": recovery.drift_m(deploy_h, rate, wind),
        "field_shortest_side_m": d.get("field_shortest_side_m"),
        "maker_max_liftoff_g": d["motor"].get("maker_max_liftoff_g"),
        "best_delay_s": None,
    }
    out.update(flight)
    delays = d["motor"].get("available_delays_s")
    if delays and flight.get("coast_time_s") is not None:
        out["best_delay_s"] = sim.best_delay(flight["coast_time_s"], delays)
    return out


def findings(r):
    """The checks a design fails, as a list of (check id, sentence)."""
    bad = []
    if r["liftoff_mass_g"] > CLASS_1_MAX_LIFTOFF_G or r["propellant_g"] > CLASS_1_MAX_PROPELLANT_G:
        bad.append(("class-1", "outside the FAA Class 1 model rocket limits"))
    if r["maker_max_liftoff_g"] is None:
        bad.append(("max-liftoff-missing", "the motor maker's maximum liftoff weight is not filled in"))
    elif r["liftoff_mass_g"] > r["maker_max_liftoff_g"]:
        bad.append(("too-heavy-for-motor", "liftoff mass %.0f g is over the maker's maximum of %.0f g for this motor"
                    % (r["liftoff_mass_g"], r["maker_max_liftoff_g"])))
    if r["margin_loaded_cal"] < MARGIN_MIN_CAL:
        word = "ahead of" if r["margin_loaded_cal"] < 0 else "too close behind"
        bad.append(("stability", "center of pressure is %s the center of gravity: margin %.2f calibers"
                    % (word, r["margin_loaded_cal"])))
    elif r["margin_loaded_cal"] > MARGIN_MAX_CAL:
        bad.append(("overstable", "margin %.2f calibers: it will turn hard into any wind" % r["margin_loaded_cal"]))
    need = ROD_SPEED_PER_WIND * r["design_wind_ms"]
    if r["rod_exit_speed_ms"] is None or r["rod_exit_speed_ms"] < need:
        got = "never leaves the rod" if r["rod_exit_speed_ms"] is None else "%.1f m/s" % r["rod_exit_speed_ms"]
        bad.append(("slow-off-rod", "speed leaving the rod: %s, needs %.0f m/s for a %.0f m/s wind"
                    % (got, need, r["design_wind_ms"])))
    if "ejection_time_s" in r:
        if not r["ejection_before_impact"]:
            bad.append(("ejection-after-impact", "the rocket is back on the ground before the ejection charge fires"))
        elif abs(r["ejection_speed_ms"]) > EJECTION_SPEED_MAX_MS:
            way = "still climbing" if r["ejection_speed_ms"] > 0 else "already falling"
            bad.append(("ejection-speed", "ejection at %.0f m/s, %s" % (abs(r["ejection_speed_ms"]), way)))
    if r["descent_rate_ms"] > DESCENT_RATE_MAX_MS:
        bad.append(("descent-fast", "descent at %.1f m/s, like a fall from %.1f m"
                    % (r["descent_rate_ms"], r["equivalent_drop_m"])))
    side = r["field_shortest_side_m"]
    if side is not None and r["drift_m"] > DRIFT_MAX_FRACTION * side:
        bad.append(("drift", "drift of %.0f m in a %.0f m/s wind is more than half the %.0f m field"
                    % (r["drift_m"], r["design_wind_ms"], side)))
    return bad


def sheet(r):
    """The design sheet as text lines."""
    def f(key, fmt="%.1f"):
        v = r.get(key)
        return "none" if v is None else fmt % v
    lines = [
        "Design: %s on %s" % (r["name"], r["motor_code"]),
        "  mass without motor      %s g" % f("dry_mass_g"),
        "  motor                   %s g" % f("motor_mass_g"),
        "  liftoff mass            %s g (maker's maximum for this motor: %s g)" % (f("liftoff_mass_g"), f("maker_max_liftoff_g", "%.0f")),
        "  center of gravity       %s mm from the nose tip, loaded" % f("cg_loaded_mm"),
        "  center of pressure      %s mm from the nose tip (Barrowman)" % f("cp_mm"),
        "  stability margin        %s calibers loaded, %s at burnout" % (f("margin_loaded_cal", "%.2f"), f("margin_burnout_cal", "%.2f")),
        "  speed leaving the rod   %s m/s" % f("rod_exit_speed_ms"),
        "  burnout                 %s m/s at %s m" % (f("burnout_speed_ms"), f("burnout_height_m")),
        "  peak altitude           %s m at %s s" % (f("apogee_m"), f("apogee_time_s", "%.2f")),
        "  burnout to peak         %s s (closest delay you listed: %s s)" % (f("coast_time_s", "%.2f"), f("best_delay_s", "%.0f")),
    ]
    if "ejection_time_s" in r:
        if r["ejection_before_impact"]:
            lines.append("  ejection                at %s s, %s m, %s m/s (minus means falling)"
                         % (f("ejection_time_s", "%.2f"), f("ejection_height_m"), f("ejection_speed_ms")))
        else:
            lines.append("  ejection                at %s s, AFTER the rocket is back on the ground" % f("ejection_time_s", "%.2f"))
    lines += [
        "  descent rate            %s m/s, like a fall from %s m" % (f("descent_rate_ms"), f("equivalent_drop_m", "%.2f")),
        "  drift in %s m/s wind   %s m" % (f("design_wind_ms", "%.0f"), f("drift_m", "%.0f")),
    ]
    return lines
