"""What happens when one motor of a cluster does not light.

The lit motors no longer push through the centreline. Their summed thrust
acts a little to one side, and force times arm is a turning moment. The fins
answer with a moment the other way that grows with speed squared. This file
has the hand formula for the angle where the two balance, and a flight in
two dimensions (up and sideways, with pitch) by small time steps.

A rough model. It uses the Barrowman normal force slope, which holds for
small angles only, a fixed moment of inertia, point masses, and still air
unless you give it a wind. It has never been compared with a flight. Use it
to compare designs and to see which way the numbers move, not to promise a
range safety officer a trajectory.
"""
import math

from . import G0, sim
from .atmosphere import RHO_SEA_LEVEL


def trim_angle_deg(thrust_out_n, offset_mm, speed_ms, cna_per_rad, ref_diameter_mm, arm_mm, rho=RHO_SEA_LEVEL):
    """The angle of attack at which the fins' moment balances the off-centre thrust.

        angle = (T_out * r) / (0.5 * rho * v^2 * A * CNa * arm)     in radians

    thrust_out_n    thrust of the motor that did not light (what is missing on that side)
    offset_mm       r: that motor's distance from the centreline
    speed_ms        v: airspeed
    cna_per_rad     CNa: the Barrowman total normal force coefficient
    ref_diameter_mm diameter at the base of the nose, which sets the area A
    arm_mm          CP minus CG: the stability margin as a length
    Returns degrees. An answer above about 10 means the small angle model
    has stopped being true, and the rocket is in trouble.
    """
    if min(speed_ms, cna_per_rad, ref_diameter_mm, arm_mm, rho) <= 0:
        raise ValueError("speed, CNa, diameter, arm and density must be positive")
    q = 0.5 * rho * speed_ms ** 2
    area = sim.frontal_area_m2(ref_diameter_mm)
    return math.degrees(thrust_out_n * offset_mm / 1000.0 / (q * area * cna_per_rad * arm_mm / 1000.0))


def fly(thrust_n, mass_kg, burn_time_s, inertia_kg_m2, cna_per_rad, ref_diameter_mm, arm_mm,
        cd, frontal_diameter_mm, offset_mm=0.0, rod_length_m=0.9, wind_ms=0.0, rho=RHO_SEA_LEVEL,
        dt=0.0005, stop_at_burnout=False, t_max=120.0):
    """Fly in a vertical plane. x is sideways, z is up, theta is the nose's tilt from vertical.

    thrust_n(t), mass_kg(t)  functions of time since ignition
    offset_mm    how far the thrust line sits from the centreline. Positive
                 pushes the nose toward negative x
    wind_ms      steady wind blowing toward positive x
    Returns a dict. Angles in degrees.
    """
    area_ref = sim.frontal_area_m2(ref_diameter_mm)
    area_front = sim.frontal_area_m2(frontal_diameter_mm)
    arm = arm_mm / 1000.0
    e = offset_mm / 1000.0
    t = x = z = vx = vz = theta = omega = 0.0
    travelled = 0.0
    on_rod, left_pad = True, False
    out = {"rod_exit_speed_ms": None, "max_alpha_deg": 0.0, "max_tilt_deg": 0.0,
           "tilt_at_burnout_deg": None, "path_angle_at_burnout_deg": None, "speed_at_burnout_ms": None,
           "height_at_burnout_m": None, "sideways_at_burnout_m": None,
           "apogee_m": 0.0, "sideways_at_apogee_m": 0.0, "apogee_time_s": None}
    while t < t_max:
        thrust, mass = thrust_n(t), mass_kg(t)
        bx, bz = math.sin(theta), math.cos(theta)      # unit vector along the body, toward the nose
        nx, nz = math.cos(theta), -math.sin(theta)     # unit vector across the body
        rvx, rvz = vx - wind_ms, vz                    # velocity through the air
        speed = math.hypot(rvx, rvz)
        q = 0.5 * rho * speed * speed
        if on_rod:
            # The rod allows motion along itself only, and no rotation.
            drag = q * cd * area_front
            net = thrust - mass * G0 - (drag if vz > 0 else -drag)
            if not left_pad and net <= 0:
                t += dt
                if t > burn_time_s:
                    break
                continue
            left_pad = True
            vz += net / mass * dt
            z += vz * dt
            travelled = z
            if travelled >= rod_length_m:
                on_rod = False
                out["rod_exit_speed_ms"] = vz
        else:
            alpha = math.atan2(rvx * nx + rvz * nz, rvx * bx + rvz * bz) if speed > 1e-6 else 0.0
            alpha = max(-math.pi / 2, min(math.pi / 2, alpha))
            normal = q * area_ref * cna_per_rad * alpha            # acts along -n at the CP
            drag = q * cd * area_front
            fx = thrust * bx - normal * nx - (drag * rvx / speed if speed > 1e-6 else 0.0)
            fz = thrust * bz - normal * nz - (drag * rvz / speed if speed > 1e-6 else 0.0) - mass * G0
            damping = q * area_ref * cna_per_rad * arm * arm * omega / speed if speed > 1e-6 else 0.0
            torque = normal * arm - thrust * e - damping
            omega += torque / inertia_kg_m2 * dt
            theta += omega * dt
            vx += fx / mass * dt
            vz += fz / mass * dt
            x += vx * dt
            z += vz * dt
            out["max_alpha_deg"] = max(out["max_alpha_deg"], abs(math.degrees(alpha)))
            out["max_tilt_deg"] = max(out["max_tilt_deg"], abs(math.degrees(theta)))
        t += dt
        if out["tilt_at_burnout_deg"] is None and t >= burn_time_s:
            out.update({"tilt_at_burnout_deg": math.degrees(theta),
                        "path_angle_at_burnout_deg": math.degrees(math.atan2(vx, vz)),
                        "speed_at_burnout_ms": math.hypot(vx, vz), "height_at_burnout_m": z,
                        "sideways_at_burnout_m": x})
            if stop_at_burnout:
                break
        if z > out["apogee_m"]:
            out["apogee_m"], out["sideways_at_apogee_m"], out["apogee_time_s"] = z, x, t
        if left_pad and (z <= 0 or (vz < 0 and t > burn_time_s)):
            break
    return out


def cluster_case(clus, layout_points_mm, base_mass_kg, cfg, cd, frontal_diameter_mm, ref_diameter_mm,
                 out_index=None, rod_length_m=0.9, wind_ms=0.0, rho=RHO_SEA_LEVEL, stop_at_burnout=True):
    """Fly one cluster burn with one motor out (or none).

    clus               a cluster.Cluster with every motor lit
    layout_points_mm   motor positions from cluster.positions_mm
    base_mass_kg       everything except this cluster's motors
    cfg                the matching dict from staging.configurations()
    """
    from . import cluster as cl
    lit = clus if out_index is None else clus.with_out(out_index)
    _, _, off = cl.thrust_line_offset_mm(layout_points_mm, lit.lit)
    arm = cfg["cp_mm"] - cfg["cg_ignition_mm"]
    r = fly(lit.thrust_n, lambda t: base_mass_kg + lit.mass_kg(t), clus.burn_time_s, cfg["inertia_kg_m2"],
            cfg["cna_per_rad"], ref_diameter_mm, arm, cd, frontal_diameter_mm, offset_mm=off,
            rod_length_m=rod_length_m, wind_ms=wind_ms, rho=rho, stop_at_burnout=stop_at_burnout)
    r["thrust_line_offset_mm"] = off
    r["motors_lit"] = lit.lit_count
    r["thrust_to_weight"] = lit.average_thrust_n / ((base_mass_kg + lit.mass_kg(0.0)) * G0)
    if r["rod_exit_speed_ms"] and out_index is not None and arm > 0:
        dead = layout_points_mm[out_index]
        r["trim_at_rod_exit_deg"] = trim_angle_deg(
            clus.motors[out_index].average_thrust_n, math.hypot(*dead), r["rod_exit_speed_ms"],
            cfg["cna_per_rad"], ref_diameter_mm, arm, rho)
    else:
        r["trim_at_rod_exit_deg"] = 0.0 if out_index is None else float("inf")
    return r
