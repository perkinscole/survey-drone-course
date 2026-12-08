"""Staged rockets: a stack of stages, each with one motor or a cluster.

A stack file is JSON. Stages are listed booster first. Every position is in
millimetres from the nose tip of the WHOLE stack, masses are grams. See
data/stacks/example-two-stage.json for the layout.

What this module works out:

    configurations()   mass, center of gravity, center of pressure and margin
                       for every flight configuration: the full stack, then
                       what is left after each separation
    stage_table()      the rocket equation, one line per stage
    simulate_stack()   a one dimensional flight, straight up, with staging,
                       dropped stages, a motor that fails to light, or a
                       whole stage that fails to light

What it leaves out: wind, tilt, the fraction of a second direct staging
takes, and everything the single stage simulator in sim.py leaves out.
"""
import json
import math

from . import G0, cluster as cl, motors, recovery, sim, stability
from .atmosphere import RHO_SEA_LEVEL


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


# ------------------------------------------------------------------ the parts

def stage_cluster(stage, out=()):
    """The Cluster for one stage. out lists motor positions that fail to light."""
    m = stage["motors"]
    codes = m["codes"]
    motor = motors.load(m["file"])
    weighed = m.get("weighed_mass_g")
    c = cl.Cluster([motor] * len(codes), weighed_kg=[w / 1000.0 for w in weighed] if weighed else None)
    return c.with_out(*out) if out else c


def stage_delays(stage):
    """Delay in seconds for each motor of the stage, from its code. 0 is a booster motor, None is plugged."""
    return [motors.parse_code(c)["delay_s"] for c in stage["motors"]["codes"]]


def stage_dry_g(stage):
    return sum(i["mass_g"] for i in stage["masses"])


def _motor_items(stage, clus, t=0.0):
    """(mass in g, position) of the stage's motors as one lump at their middle."""
    m = stage["motors"]
    length = clus.motors[0].length_mm
    return [(clus.mass_kg(t) * 1000.0, m["aft_end_from_nose_mm"] - length / 2.0)]


def transition_term(front_from_nose, length, front_diameter, rear_diameter, ref_diameter):
    """(normal force coefficient, CP position) of a conical change of diameter.

    Barrowman: CN = 2 * ((d_rear / d)^2 - (d_front / d)^2), with d the
    diameter at the base of the nose. A step up to a wider tube adds force
    there. A step down subtracts it.
    """
    if min(length, front_diameter, rear_diameter, ref_diameter) <= 0:
        raise ValueError("lengths and diameters must be positive")
    if front_diameter == rear_diameter:
        return 0.0, front_from_nose + length / 2.0
    cn = 2.0 * ((rear_diameter / ref_diameter) ** 2 - (front_diameter / ref_diameter) ** 2)
    ratio = front_diameter / rear_diameter
    x = front_from_nose + length / 3.0 * (1.0 + (1.0 - ratio) / (1.0 - ratio * ratio))
    return cn, x


def fin_term_ref(fins, body_diameter, ref_diameter):
    """Fin set term when the tube at the fins is not the diameter at the base of the nose."""
    cn, x = stability.fin_term(fins["count"], fins["root_mm"], fins["tip_mm"], fins["span_mm"],
                               fins["sweep_mm"], fins["le_from_nose_mm"], body_diameter)
    return cn * (body_diameter / ref_diameter) ** 2, x


def center_of_pressure(stack, first_stage=0):
    """(CP position, total normal force coefficient) of the stack from stage first_stage upward."""
    nose = stack["nose"]
    ref = nose["base_diameter_mm"]
    terms = [stability.nose_term(nose["shape"], nose["length_mm"])]
    for stage in stack["stages"][first_stage:]:
        tr = stage.get("transition")
        if tr:
            terms.append(transition_term(tr["front_from_nose_mm"], tr["length_mm"], tr["front_diameter_mm"],
                                         tr["rear_diameter_mm"], ref))
        if stage.get("fins"):
            terms.append(fin_term_ref(stage["fins"], stage["diameter_mm"], ref))
    total = sum(cn for cn, _ in terms)
    if total <= 0:
        raise ValueError("total normal force coefficient is not positive: check the transitions")
    return sum(cn * x for cn, x in terms) / total, total


def configurations(stack):
    """One dict per flight configuration: full stack first, then after each separation.

    Each has the mass and center of gravity at the moment its lowest stage
    lights and at the moment that stage burns out, the center of pressure,
    and both margins in calibers of the widest tube still attached.
    """
    stages = stack["stages"]
    out = []
    for k in range(len(stages)):
        attached = stages[k:]
        dry = [(i["mass_g"], i["cg_from_nose_mm"]) for s in attached for i in s["masses"]]
        upper = [it for s in attached[1:] for it in _motor_items(s, stage_cluster(s))]
        clus = stage_cluster(stages[k])
        lit_items = dry + upper + _motor_items(stages[k], clus, 0.0)
        out_items = dry + upper + _motor_items(stages[k], clus, clus.burn_time_s)
        cp, cna = center_of_pressure(stack, k)
        caliber = max(s["diameter_mm"] for s in attached)
        cg_i = stability.center_of_gravity(lit_items)
        cg_b = stability.center_of_gravity(out_items)
        mass_i = sum(m for m, _ in lit_items)
        out.append({
            "name": " + ".join(s["name"] for s in attached),
            "lowest_stage": k,
            "mass_ignition_g": mass_i,
            "mass_burnout_g": sum(m for m, _ in out_items),
            "cg_ignition_mm": cg_i,
            "cg_burnout_mm": cg_b,
            "cp_mm": cp,
            "cna_per_rad": cna,
            "caliber_mm": caliber,
            "margin_ignition_cal": stability.margin_calibers(cg_i, cp, caliber),
            "margin_burnout_cal": stability.margin_calibers(cg_b, cp, caliber),
            "inertia_kg_m2": sum(m / 1000.0 * ((x - cg_i) / 1000.0) ** 2 for m, x in lit_items),
        })
    return out


# ------------------------------------------------------- the rocket equation

def delta_v(isp_s, m_start, m_end):
    """Ideal speed gain of one burn: Isp * g0 * ln(m_start / m_end). No gravity, no drag."""
    if m_end <= 0 or m_start < m_end:
        raise ValueError("masses must be positive and the start mass the larger")
    return isp_s * G0 * math.log(m_start / m_end)


def stage_table(stack):
    """The rocket equation, one row per stage, booster first.

    m_start is everything still attached when the stage lights. m_end is the
    same less the propellant that stage burns. The upper stages ride along
    as payload, full.
    """
    rows = []
    for cfg, stage in zip(configurations(stack), stack["stages"]):
        clus = stage_cluster(stage)
        m0, m1 = cfg["mass_ignition_g"], cfg["mass_burnout_g"]
        rows.append({
            "stage": stage["name"],
            "motors": clus.count,
            "m_start_g": m0,
            "m_end_g": m1,
            "mass_ratio": m0 / m1,
            "isp_s": clus.specific_impulse_s,
            "delta_v_ms": delta_v(clus.specific_impulse_s, m0, m1),
            "dropped_g": stage_dry_g(stage) + (clus.mass_kg(clus.burn_time_s)) * 1000.0,
        })
    return rows


def single_stage_delta_v(stack):
    """The ideal speed gain if every motor burned at once and nothing was dropped.

    Same propellant, same hardware, one burn. The comparison that shows what
    staging buys, before gravity and drag are counted.
    """
    cfg = configurations(stack)[0]
    prop = imp = 0.0
    for s in stack["stages"]:
        c = stage_cluster(s)
        prop += c.propellant_kg * 1000.0
        imp += c.total_impulse_ns
    isp = imp / (prop / 1000.0 * G0)
    return delta_v(isp, cfg["mass_ignition_g"], cfg["mass_ignition_g"] - prop)


# ------------------------------------------------------------- dropped parts

def _recovery_cda(rec):
    """Drag coefficient times area in m^2 of a recovery device, or None for a tumbling part."""
    if rec["type"] == "tumble":
        return None
    if "diameter_mm" in rec:
        area = recovery.canopy_area_m2(rec["diameter_mm"])
    else:
        area = rec["area_mm2"] / 1e6
    return rec.get("cd", 0.8) * area


def fall(h, v, t, mass_kg, tumble_cda, device_cda, deploy_t, rho=RHO_SEA_LEVEL, dt=0.002, t_max=600.0):
    """Follow a part with no thrust from (h, v) at time t until it reaches the ground.

    Until deploy_t it tumbles with drag area tumble_cda. From deploy_t it
    has device_cda as well, if it has a device. Returns a dict.
    """
    top, deployed = h, None
    while h > 0 and t < t_max:
        cda = tumble_cda
        if device_cda is not None and deploy_t is not None and t >= deploy_t:
            if deployed is None:
                deployed = {"deploy_time_s": t, "deploy_height_m": h, "deploy_speed_ms": v}
            cda = tumble_cda + device_cda
        drag = 0.5 * rho * v * v * cda
        a = -G0 - math.copysign(drag, v) / mass_kg
        v += a * dt
        h += v * dt
        t += dt
        top = max(top, h)
    out = {"peak_m": top, "impact_time_s": t, "impact_speed_ms": abs(v),
           "deploy_time_s": None, "deploy_height_m": None, "deploy_speed_ms": None}
    if deployed:
        out.update(deployed)
    return out


def _tumble_cda(stage):
    rec = stage["recovery"]
    return rec.get("tumble_cd", 1.0) * rec["tumble_area_mm2"] / 1e6


# ------------------------------------------------------------------ the flight

def simulate_stack(stack, out=None, fails_to_light=None, dt=0.001, rho=None, staging_lag_s=0.0):
    """Fly the stack straight up.

    out             {stage index: [motor positions that fail to light]}
    fails_to_light  index of a stage (1 or higher) where no motor lights at
                    all. Everything from that stage up then falls as one
                    piece with no recovery: the case the range must be
                    ready for
    staging_lag_s   time between a stage burning out and the next lighting

    Returns a dict with one entry per stage in "stages" and the totals.
    """
    out = out or {}
    rho = stack.get("air_density", RHO_SEA_LEVEL) if rho is None else rho
    stages = stack["stages"]
    n = len(stages)
    rod = stack.get("rod_length_m", 0.9)
    clusters = [stage_cluster(s, out.get(i, ())) for i, s in enumerate(stages)]
    dry = [stage_dry_g(s) / 1000.0 for s in stages]
    t = h = v = 0.0
    left_pad = False
    res = {"stages": [], "liftoff_mass_g": None, "rod_exit_speed_ms": None, "max_speed_ms": 0.0,
           "max_q_pa": 0.0, "peak_accel_g": 0.0, "apogee_m": 0.0, "apogee_time_s": None,
           "never_left_pad": False, "ballistic": None, "installed_impulse_ns": sum(c.installed_impulse_ns for c in clusters),
           "propellant_g": sum(c.propellant_kg for c in clusters) * 1000.0}

    def note_peak():
        if v > res["max_speed_ms"]:
            res["max_speed_ms"] = v
        if h > res["apogee_m"]:
            res["apogee_m"], res["apogee_time_s"] = h, t

    for k in range(n):
        stage, clus = stages[k], clusters[k]
        area = sim.frontal_area_m2(max(s["diameter_mm"] for s in stages[k:]))
        cd = stage["cd"]
        base = sum(dry[k:]) + sum(c.mass_kg(0.0) for c in clusters[k + 1:])
        if fails_to_light == k:
            if k == 0:
                raise ValueError("fails_to_light is for upper stages. Use out for motors on the pad")
            mass = base + clus.mass_kg(0.0)
            f = fall(h, v, t, mass, cd * area, None, None, rho)
            res["ballistic"] = {"from_stage": stage["name"], "mass_g": mass * 1000.0,
                                "impact_speed_ms": f["impact_speed_ms"], "impact_time_s": f["impact_time_s"],
                                "peak_m": f["peak_m"],
                                "impact_energy_j": 0.5 * mass * f["impact_speed_ms"] ** 2}
            res["apogee_m"], res["apogee_time_s"] = max(res["apogee_m"], f["peak_m"]), None
            return res
        t_ign = t
        m_ign = base + clus.mass_kg(0.0)
        if k == 0:
            res["liftoff_mass_g"] = m_ign * 1000.0
        row = {"name": stage["name"], "motors": clus.count, "motors_lit": clus.lit_count,
               "ignition_time_s": t, "ignition_height_m": h, "ignition_speed_ms": v,
               "ignition_mass_g": m_ign * 1000.0,
               "thrust_to_weight": clus.average_thrust_n / (m_ign * G0),
               "peak_accel_g": 0.0, "joint_load_n": 0.0, "peak_thrust_n": clus.peak_thrust_n}
        above = sum(dry[k + 1:]) + sum(c.mass_kg(0.0) for c in clusters[k + 1:])
        burn = clus.burn_time_s
        while t - t_ign < burn:
            tb = t - t_ign
            thrust = clus.thrust_n(tb)
            mass = base + clus.mass_kg(tb)
            drag = sim.drag_n(v, cd, area, rho)
            net = thrust - mass * G0 - math.copysign(drag, v)
            if k == 0 and not left_pad and net <= 0:
                t += dt
                continue
            left_pad = True
            a = net / mass
            row["peak_accel_g"] = max(row["peak_accel_g"], a / G0)
            row["joint_load_n"] = max(row["joint_load_n"], above * (a + G0) + drag)
            res["max_q_pa"] = max(res["max_q_pa"], 0.5 * rho * v * v)
            v += a * dt
            h += v * dt
            t += dt
            if res["rod_exit_speed_ms"] is None and h >= rod:
                res["rod_exit_speed_ms"] = v
            note_peak()
            if h <= 0:
                break
        if k == 0 and not left_pad:
            res["never_left_pad"] = True
            res["stages"].append(row)
            return res
        res["peak_accel_g"] = max(res["peak_accel_g"], row["peak_accel_g"])
        row.update({"burnout_time_s": t, "burnout_height_m": h, "burnout_speed_ms": v})
        if k < n - 1:
            # Separation. The spent stage goes its own way.
            m_drop = dry[k] + clus.mass_kg(burn)
            delays = [d for d in stage_delays(stage) if d]
            rec = stage["recovery"]
            dev = _recovery_cda(rec)
            deploy_t = t + min(delays) if (delays and dev is not None) else None
            f = fall(h, v, t, m_drop, _tumble_cda(stage), dev, deploy_t, rho)
            row["dropped"] = dict(f, mass_g=m_drop * 1000.0, recovery=rec["type"],
                                  deploys=(dev is None) or (deploy_t is not None),
                                  impact_energy_j=0.5 * m_drop * f["impact_speed_ms"] ** 2)
            res["stages"].append(row)
            # Coast through the staging lag, if any, as the upper stack.
            end = t + staging_lag_s
            area_u = sim.frontal_area_m2(max(s["diameter_mm"] for s in stages[k + 1:]))
            m_u = sum(dry[k + 1:]) + sum(c.mass_kg(0.0) for c in clusters[k + 1:])
            while t < end:
                drag = sim.drag_n(v, stages[k + 1]["cd"], area_u, rho)
                v += (-G0 - math.copysign(drag, v) / m_u) * dt
                h += v * dt
                t += dt
                note_peak()
        else:
            res["stages"].append(row)
    # The last stage has burned out: coast, eject, come down.
    last, clus = stages[-1], clusters[-1]
    m_end = dry[-1] + clus.mass_kg(clus.burn_time_s)
    area = sim.frontal_area_m2(last["diameter_mm"])
    delays = [d for d in stage_delays(last) if d]
    t_burnout = t
    eject_t = t + min(delays) if delays else None
    res.update({"burnout_time_s": t_burnout, "ejection_time_s": eject_t, "ejection_before_impact": False,
                "ejection_height_m": None, "ejection_speed_ms": None})
    while t < 600.0:
        if eject_t is not None and res["ejection_speed_ms"] is None and t >= eject_t and h > 0:
            res.update({"ejection_before_impact": True, "ejection_height_m": h, "ejection_speed_ms": v})
        drag = sim.drag_n(v, last["cd"], area, rho)
        v += (-G0 - math.copysign(drag, v) / m_end) * dt
        h += v * dt
        t += dt
        note_peak()
        if h <= 0:
            break
    res["coast_time_s"] = res["apogee_time_s"] - t_burnout if res["apogee_time_s"] is not None else None
    res["no_recovery_impact_speed_ms"] = abs(v)
    dev = _recovery_cda(last["recovery"])
    res["descent_mass_g"] = m_end * 1000.0
    res["descent_rate_ms"] = math.sqrt(2.0 * m_end * G0 / (rho * dev)) if dev else None
    return res


def descent_rate_ms(mass_kg, cda_m2, rho=RHO_SEA_LEVEL):
    """Steady descent speed for a drag coefficient times area: sqrt(2 m g / (rho * CdA))."""
    return math.sqrt(2.0 * mass_kg * G0 / (rho * cda_m2))


def fly_phases(phases, rho=RHO_SEA_LEVEL, dt=0.001):
    """The bare staged flight, for checking your own simulator in exercises/my_staging.py.

    phases is a list, booster first. Each is a dict:
        "motor"        a Motor or Cluster: thrust_n(t), mass_kg(t), burn_time_s, with t counted from its own ignition
        "carried_kg"   everything else still attached while it burns, upper stages and their motors included
        "diameter_mm"  the widest tube still attached
        "cd"           drag coefficient of that configuration
    Each phase lights the instant the one before burns out. After the last
    burnout the rocket coasts with the last phase's carried mass plus its
    burned-out motor. Returns {"burnout_speeds_ms": [...], "burnout_heights_m": [...],
    "apogee_m": ..., "apogee_time_s": ...}.
    """
    t = h = v = 0.0
    speeds, heights = [], []
    moving = False
    for ph in phases:
        motor, area = ph["motor"], sim.frontal_area_m2(ph["diameter_mm"])
        t0 = t
        while t - t0 < motor.burn_time_s:
            mass = ph["carried_kg"] + motor.mass_kg(t - t0)
            drag = sim.drag_n(v, ph["cd"], area, rho)
            net = motor.thrust_n(t - t0) - mass * G0 - math.copysign(drag, v)
            t += dt
            if not moving and net <= 0:
                continue
            moving = True
            v += net / mass * dt
            h += v * dt
        speeds.append(v)
        heights.append(h)
    last = phases[-1]
    mass = last["carried_kg"] + last["motor"].mass_kg(last["motor"].burn_time_s)
    area = sim.frontal_area_m2(last["diameter_mm"])
    top, t_top = h, t
    while v > 0:
        drag = sim.drag_n(v, last["cd"], area, rho)
        v += (-G0 - drag / mass) * dt
        h += v * dt
        t += dt
        if h > top:
            top, t_top = h, t
    return {"burnout_speeds_ms": speeds, "burnout_heights_m": heights, "apogee_m": top, "apogee_time_s": t_top}
