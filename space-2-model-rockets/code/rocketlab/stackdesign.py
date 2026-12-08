"""The design sheet for a clustered or staged rocket, and the checks it must pass.

evaluate() runs everything: legal class, every flight configuration's
stability, the staged flight, each dropped stage, one motor out on the pad,
a whole upper stage failing to light, and the staging plan motor by motor.
findings() lists what fails. A design with zero findings is ready to be
shown to a range safety officer. It is not approved until they approve it.
"""
import math

from . import G0, cluster as cl, limits, motor_out, motors, recovery, sim, staging
from .atmosphere import RHO_SEA_LEVEL

# This course's own choices, explained in the capstone sessions. Not standards.
MARGIN_MIN_CAL = 1.0
ROD_SPEED_PER_WIND = 3.0
EJECTION_SPEED_MAX_MS = 10.0
DESCENT_RATE_MAX_MS = 5.5
TUMBLE_ENERGY_MAX_J = 1.0          # a part with no recovery device: about 100 g dropped 1 m
TILT_AT_STAGING_MAX_DEG = 20.0     # all motors lit, in the design wind
TILT_MOTOR_OUT_MAX_DEG = 30.0      # one booster motor out, still air
DRIFT_MAX_FRACTION = 0.5


def staging_plan(lower, upper):
    """Motor by motor: what lights each upper stage motor, and what each lower motor does.

    Returns a dict:
        lit_by        for each upper motor, the index of the lower motor
                      directly beneath it, or None
        wrong_type    lower motors under an upper motor that are not "-0"
                      booster motors, so they cannot light it
        open_boosters lower "-0" motors with nothing above them
        recovery      lower motors with a delay: their ejection charge is
                      what deploys the dropped stage's recovery device
    """
    lo = cl.positions_mm(lower["motors"]["layout"], lower["motors"].get("pitch_mm", 1.0))
    up = cl.positions_mm(upper["motors"]["layout"], upper["motors"].get("pitch_mm", 1.0))
    delays = staging.stage_delays(lower)
    lit_by = []
    for x, y in up:
        under = [i for i, (a, b) in enumerate(lo) if math.hypot(x - a, y - b) <= 1.0]
        lit_by.append(under[0] if under else None)
    used = {i for i in lit_by if i is not None}
    return {
        "lit_by": lit_by,
        "wrong_type": sorted(i for i in used if delays[i] != 0),
        "open_boosters": [i for i, d in enumerate(delays) if d == 0 and i not in used],
        "recovery": [i for i, d in enumerate(delays) if d],
    }


def evaluate(stack, dt=0.002):
    """Every predicted number for a stack. Returns a nested dict."""
    stages = stack["stages"]
    n = len(stages)
    rho = stack.get("air_density", RHO_SEA_LEVEL)
    wind = stack.get("design_wind_ms", 4.0)
    cfgs = staging.configurations(stack)
    table = staging.stage_table(stack)
    flight = staging.simulate_stack(stack, dt=dt)
    clusters = [staging.stage_cluster(s) for s in stages]

    # Legal class. Propellant is counted twice: from the curve files, and from
    # what the learner read off the packages. The larger one is the one used.
    file_prop = sum(c.propellant_kg for c in clusters) * 1000.0
    package = [s["motors"].get("propellant_g_from_package") for s in stages]
    package_prop = (sum(p * c.count for p, c in zip(package, clusters))
                    if all(p is not None for p in package) else None)
    counted = file_prop if package_prop is None else max(file_prop, package_prop)
    impulse = sum(c.installed_impulse_ns for c in clusters)
    is_model, over = limits.classify(flight["liftoff_mass_g"], counted, impulse,
                                     max(m.total_impulse_ns for c in clusters for m in c.motors),
                                     max(m.average_thrust_n for c in clusters for m in c.motors))
    site = limits.site_dimension(impulse)

    # What each stage's motors are asked to lift, against the makers' charts.
    lift = []
    for s, c, cfg in zip(stages, clusters, cfgs):
        per = s["motors"].get("maker_max_liftoff_g")
        lift.append({"stage": s["name"], "mass_g": cfg["mass_ignition_g"], "per_motor_g": per,
                     "cluster_g": None if per is None else per * c.count})

    # One motor out on the pad, and the same flight in the design wind.
    s0, c0, cfg0 = stages[0], clusters[0], cfgs[0]
    pts = cl.positions_mm(s0["motors"]["layout"], s0["motors"].get("pitch_mm", 1.0))
    base = flight["liftoff_mass_g"] / 1000.0 - c0.mass_kg(0.0)
    frontal = max(s["diameter_mm"] for s in stages)
    ref = stack["nose"]["base_diameter_mm"]
    rod = stack.get("rod_length_m", 0.9)
    common = dict(cd=s0["cd"], frontal_diameter_mm=frontal, ref_diameter_mm=ref, rod_length_m=rod, rho=rho)
    windy = motor_out.cluster_case(c0, pts, base, cfg0, wind_ms=wind, **common)
    one_out = None
    if c0.count > 1:
        worst = cl.worst_single_out(pts)
        one_out = motor_out.cluster_case(c0, pts, base, cfg0, out_index=worst, **common)
        one_out["motor_index"] = worst
        one_out["moment_nm"] = cl.offset_moment_nm(c0.motors[worst].average_thrust_n, math.hypot(*pts[worst]))
        one_out["flight"] = staging.simulate_stack(stack, out={0: [worst]}, dt=dt)

    # Upper stages: the staging plan, and what comes down if one does not light.
    plans, ballistic = [], []
    for k in range(1, n):
        plans.append(staging_plan(stages[k - 1], stages[k]))
        ballistic.append(staging.simulate_stack(stack, fails_to_light=k, dt=dt)["ballistic"])

    last = stages[-1]
    rate = flight.get("descent_rate_ms")
    deploy_h = flight.get("ejection_height_m") or flight["apogee_m"]
    return {
        "name": stack.get("name", ""),
        "stage_names": [s["name"] for s in stages],
        "counts": [c.count for c in clusters],
        "motor_codes": [s["motors"]["codes"] for s in stages],
        "configurations": cfgs,
        "table": table,
        "total_delta_v_ms": sum(r["delta_v_ms"] for r in table),
        "single_stage_delta_v_ms": staging.single_stage_delta_v(stack),
        "flight": flight,
        "propellant_file_g": file_prop,
        "propellant_package_g": package_prop,
        "propellant_counted_g": counted,
        "installed_impulse_ns": impulse,
        "is_model_rocket": is_model,
        "over_limits": over,
        "site": site,
        "lift": lift,
        "windy": windy,
        "one_out": one_out,
        "plans": plans,
        "staging_approved_by": [s.get("staging_approved_by") for s in stages],
        "ballistic": ballistic,
        "last_stage_delays": staging.stage_delays(last),
        "design_wind_ms": wind,
        "rod_length_m": rod,
        "descent_rate_ms": rate,
        "drift_m": recovery.drift_m(deploy_h, rate, wind) if rate else None,
        "field_shortest_side_m": stack.get("field_shortest_side_m"),
    }


def findings(r):
    """The checks a stack fails, as a list of (check id, sentence)."""
    bad = []
    f = r["flight"]
    for text in r["over_limits"]:
        bad.append(("not-a-model-rocket", text))
    if r["propellant_package_g"] is None:
        bad.append(("propellant-unread", "propellant mass per motor has not been read off the package for every stage"))
    for row in r["lift"]:
        if row["per_motor_g"] is None:
            bad.append(("max-liftoff-missing", "%s: the maker's maximum liftoff weight is not filled in" % row["stage"]))
        elif row["mass_g"] > row["cluster_g"]:
            bad.append(("too-heavy-for-motors", "%s: %.0f g to lift is over %.0f g, the maker's maximum times the motor count"
                        % (row["stage"], row["mass_g"], row["cluster_g"])))
    for cfg in r["configurations"]:
        worst = min(cfg["margin_ignition_cal"], cfg["margin_burnout_cal"])
        if worst < MARGIN_MIN_CAL:
            bad.append(("stability", "%s: margin %.2f calibers, needs %.1f" % (cfg["name"], worst, MARGIN_MIN_CAL)))
    if f["never_left_pad"]:
        bad.append(("slow-off-rod", "the stack never leaves the pad"))
        return bad
    need = ROD_SPEED_PER_WIND * r["design_wind_ms"]
    if f["rod_exit_speed_ms"] is None or f["rod_exit_speed_ms"] < need:
        bad.append(("slow-off-rod", "speed leaving the rod %s, needs %.0f m/s for a %.0f m/s wind"
                    % ("never reached" if f["rod_exit_speed_ms"] is None else "%.1f m/s" % f["rod_exit_speed_ms"],
                       need, r["design_wind_ms"])))
    staged = len(r["counts"]) > 1
    if staged and abs(r["windy"]["tilt_at_burnout_deg"]) > TILT_AT_STAGING_MAX_DEG:
        bad.append(("tilt-at-staging", "in a %.0f m/s wind the stack is tilted %.0f degrees when the booster burns out, limit %.0f"
                    % (r["design_wind_ms"], abs(r["windy"]["tilt_at_burnout_deg"]), TILT_AT_STAGING_MAX_DEG)))
    o = r["one_out"]
    if o:
        if o["rod_exit_speed_ms"] is None or o["rod_exit_speed_ms"] < need:
            bad.append(("motor-out-slow", "with one booster motor out it leaves the rod at %s, needs %.0f m/s"
                        % ("no speed at all" if o["rod_exit_speed_ms"] is None else "%.1f m/s" % o["rod_exit_speed_ms"], need)))
        if o["tilt_at_burnout_deg"] is not None and abs(o["tilt_at_burnout_deg"]) > TILT_MOTOR_OUT_MAX_DEG:
            bad.append(("motor-out-tilt", "with one booster motor out the stack is tilted %.0f degrees at burnout, limit %.0f"
                        % (abs(o["tilt_at_burnout_deg"]), TILT_MOTOR_OUT_MAX_DEG)))
    for k, plan in enumerate(r["plans"], start=1):
        name = r["stage_names"][k]
        approved = r["staging_approved_by"][k]
        unlit = [i for i, src in enumerate(plan["lit_by"]) if src is None]
        if (unlit or plan["wrong_type"]) and not approved:
            what = []
            if unlit:
                what.append("%d of its motors have no booster motor directly beneath" % len(unlit))
            if plan["wrong_type"]:
                what.append("%d motors beneath it are not -0 booster motors" % len(plan["wrong_type"]))
            bad.append(("staging-plan", "%s: %s. Direct staging cannot light it. Another method needs the "
                        "maker's instructions and a named mentor's approval" % (name, " and ".join(what))))
        if plan["open_boosters"]:
            bad.append(("open-booster", "%s: %d booster (-0) motors have nothing above them to light"
                        % (r["stage_names"][k - 1], len(plan["open_boosters"]))))
    if any(d == 0 for d in r["last_stage_delays"]) or not any(r["last_stage_delays"]):
        bad.append(("no-ejection", "the last stage needs motors with a delay and an ejection charge, not -0 or plugged"))
    for row in f["stages"]:
        d = row.get("dropped")
        if not d:
            continue
        if not d["deploys"]:
            bad.append(("booster-no-deploy", "%s: it has a %s but no motor with a delay to push it out"
                        % (row["name"], d["recovery"])))
        elif d["recovery"] == "tumble":
            if d["impact_energy_j"] > TUMBLE_ENERGY_MAX_J:
                bad.append(("dropped-hard", "%s tumbles in at %.1f m/s with %.1f J, limit %.1f J: it needs a streamer or parachute"
                            % (row["name"], d["impact_speed_ms"], d["impact_energy_j"], TUMBLE_ENERGY_MAX_J)))
        elif d["impact_speed_ms"] > DESCENT_RATE_MAX_MS:
            bad.append(("dropped-hard", "%s lands at %.1f m/s, limit %.1f" % (row["name"], d["impact_speed_ms"], DESCENT_RATE_MAX_MS)))
    if f.get("ejection_time_s") is not None:
        if not f["ejection_before_impact"]:
            bad.append(("ejection-after-impact", "the last stage is back on the ground before its ejection charge fires"))
        elif abs(f["ejection_speed_ms"]) > EJECTION_SPEED_MAX_MS:
            bad.append(("ejection-speed", "ejection at %.0f m/s, %s" % (abs(f["ejection_speed_ms"]),
                        "still climbing" if f["ejection_speed_ms"] > 0 else "already falling")))
    if r["descent_rate_ms"] is None:
        bad.append(("descent-fast", "the last stage has no recovery device"))
    elif r["descent_rate_ms"] > DESCENT_RATE_MAX_MS:
        bad.append(("descent-fast", "last stage descends at %.1f m/s, limit %.1f" % (r["descent_rate_ms"], DESCENT_RATE_MAX_MS)))
    side = r["field_shortest_side_m"]
    if side is not None:
        if r["site"] is not None and side < r["site"][2]:
            bad.append(("site-too-small", "the safety code's table asks for %d ft (%.0f m) for %.0f N s installed. The field is %.0f m"
                        % (r["site"][1], r["site"][2], r["installed_impulse_ns"], side)))
        if r["drift_m"] is not None and r["drift_m"] > DRIFT_MAX_FRACTION * side:
            bad.append(("drift", "drift of %.0f m in a %.0f m/s wind is more than half the %.0f m field"
                        % (r["drift_m"], r["design_wind_ms"], side)))
    return bad


def sheet(r):
    """The stack design sheet as text lines."""
    f = r["flight"]
    lines = ["Stack: %s" % r["name"],
             "  motors                  %s = %d" % (" + ".join(str(c) for c in r["counts"]), sum(r["counts"]))]
    for name, codes in zip(r["stage_names"], r["motor_codes"]):
        lines.append("    %-20s  %s" % (name, " ".join(codes)))
    pk = "not read yet" if r["propellant_package_g"] is None else "%.1f g" % r["propellant_package_g"]
    lines += [
        "  liftoff mass            %.1f g (Class 1 limit 1,500 g)" % f["liftoff_mass_g"],
        "  propellant              %.1f g by the curve files, %s by the packages (Class 1 limit 125 g)"
        % (r["propellant_file_g"], pk),
        "  installed total impulse %.1f N s (safety code limit 320 N s)" % r["installed_impulse_ns"],
        "  a model rocket?         %s" % ("yes, by these numbers" if r["is_model_rocket"] else "NO"),
    ]
    if r["site"]:
        lines.append("  launch site             %d ft (%.0f m) minimum by the safety code's table, as %s"
                     % (r["site"][1], r["site"][2], r["site"][0]))
    lines.append("  Configurations (CG and CP in mm from the nose tip, margin in calibers):")
    for cfg in r["configurations"]:
        lines.append("    %-28s %6.1f g  CG %6.1f to %6.1f  CP %6.1f  margin %.2f to %.2f"
                     % (cfg["name"], cfg["mass_ignition_g"], cfg["cg_ignition_mm"], cfg["cg_burnout_mm"], cfg["cp_mm"],
                        cfg["margin_ignition_cal"], cfg["margin_burnout_cal"]))
    lines.append("  Rocket equation, stage by stage:")
    for row in r["table"]:
        lines.append("    %-20s %6.1f g to %6.1f g  ratio %.3f  Isp %.0f s  ideal gain %.0f m/s"
                     % (row["stage"], row["m_start_g"], row["m_end_g"], row["mass_ratio"], row["isp_s"], row["delta_v_ms"]))
    lines.append("    total ideal gain %.0f m/s. The same motors in one burn, nothing dropped: %.0f m/s"
                 % (r["total_delta_v_ms"], r["single_stage_delta_v_ms"]))
    if f["never_left_pad"]:
        lines.append("  THE STACK NEVER LEAVES THE PAD")
        return lines
    lines.append("  Flight, straight up:")
    lines.append("    speed leaving the %.1f m rod or rail  %s"
                 % (r["rod_length_m"], "never reached" if f["rod_exit_speed_ms"] is None else "%.1f m/s" % f["rod_exit_speed_ms"]))
    for row in f["stages"]:
        lines.append("    %-20s lights at %.2f s, %.0f m, %.0f m/s. Thrust to weight %.1f. Burnout %.2f s, %.0f m, %.0f m/s. Peak %.1f g"
                     % (row["name"], row["ignition_time_s"], row["ignition_height_m"], row["ignition_speed_ms"],
                        row["thrust_to_weight"], row["burnout_time_s"], row["burnout_height_m"], row["burnout_speed_ms"],
                        row["peak_accel_g"]))
        d = row.get("dropped")
        if d:
            lines.append("      dropped: %.0f g, %s, lands at %.1f m/s (%.1f J) at %.1f s"
                         % (d["mass_g"], d["recovery"], d["impact_speed_ms"], d["impact_energy_j"], d["impact_time_s"]))
            lines.append("      load on the joint above it, peak: %.1f N" % row["joint_load_n"])
    lines.append("    peak altitude %.0f m at %.1f s. Fastest %.0f m/s. Burnout to peak %.1f s"
                 % (f["apogee_m"], f["apogee_time_s"], f["max_speed_ms"], f["coast_time_s"]))
    if f.get("ejection_time_s") is not None and f["ejection_before_impact"]:
        lines.append("    ejection at %.1f s, %.0f m, %.1f m/s (minus means falling)"
                     % (f["ejection_time_s"], f["ejection_height_m"], f["ejection_speed_ms"]))
    if r["descent_rate_ms"]:
        lines.append("    last stage descends at %.1f m/s, drift %.0f m in a %.0f m/s wind"
                     % (r["descent_rate_ms"], r["drift_m"], r["design_wind_ms"]))
    lines.append("  What can go wrong:")
    wt = abs(r["windy"]["tilt_at_burnout_deg"])
    lines.append("    in a %.0f m/s wind, all lit: %s at booster burnout"
                 % (r["design_wind_ms"], "it tumbles" if wt > 90 else "tilt %.0f degrees" % wt))
    o = r["one_out"]
    if o:
        rod = "never reached" if o["rod_exit_speed_ms"] is None else "%.1f m/s" % o["rod_exit_speed_ms"]
        lines.append("    one booster motor out (position %d, the worst): moment %.3f N m, off the rod at %s,"
                     % (o["motor_index"], o["moment_nm"], rod))
        tilt = o["tilt_at_burnout_deg"]
        word = "none" if tilt is None else ("over 90 degrees: it tumbles" if abs(tilt) > 90 else "%.0f degrees" % abs(tilt))
        trim = o["trim_at_rod_exit_deg"]
        lines.append("      balance angle at the rod's end %s, tilt at burnout %s, peak altitude if it flew straight %.0f m"
                     % ("none: it is unstable" if trim == float("inf") else "%.1f degrees" % trim, word, o["flight"]["apogee_m"]))
    for b in r["ballistic"]:
        lines.append("    %s fails to light: %.0f g comes down with no recovery at %.0f m/s (%.0f J)"
                     % (b["from_stage"], b["mass_g"], b["impact_speed_ms"], b["impact_energy_j"]))
    return lines
