"""A flight simulator in one dimension: straight up, straight down.

No calculus. Time is cut into small steps. In each step:

    1. look up thrust and mass for this instant
    2. add up the forces: thrust up, weight down, drag against the motion
    3. acceleration = net force / mass
    4. speed changes by acceleration * dt, height changes by speed * dt

What it leaves out: wind, the launch angle, the rocket tilting into the wind
(weathercocking), the small mass burned by the delay charge, and any change
of the drag coefficient with speed.
"""
import math

from . import G0
from .atmosphere import RHO_SEA_LEVEL


def frontal_area_m2(diameter_mm):
    """Area of the circle the air sees head on."""
    return math.pi * (diameter_mm / 1000.0) ** 2 / 4.0


def drag_n(speed, cd, area_m2, rho=RHO_SEA_LEVEL):
    """Drag force magnitude: 0.5 * rho * v^2 * Cd * A."""
    return 0.5 * rho * speed * speed * cd * area_m2


def step(t, h, v, dt, motor, dry_mass_kg, cd, area_m2, rho=RHO_SEA_LEVEL, motor_mass_kg=None):
    """Advance one time step. Returns the new (h, v).

    dry_mass_kg is the rocket ready to fly but with no motor in it.
    """
    thrust = motor.thrust_n(t)
    mass = dry_mass_kg + motor.mass_kg(t, motor_mass_kg)
    weight = mass * G0
    drag = drag_n(v, cd, area_m2, rho)
    if v > 0:
        drag = -drag  # drag always opposes the motion
    net = thrust - weight + drag
    if h <= 0 and v <= 0 and net <= 0:
        return 0.0, 0.0  # still sitting on the pad
    a = net / mass
    v_new = v + a * dt
    h_new = h + v_new * dt
    return h_new, v_new


def simulate(motor, dry_mass_kg, diameter_mm, cd, delay_s=None, rho=RHO_SEA_LEVEL,
             rod_length_m=0.9, dt=0.001, motor_mass_kg=None, t_max=120.0):
    """Fly the rocket with no recovery system until it comes back to the ground.

    Returns a dict of the numbers the lessons use. If delay_s is given, the
    result includes the height and speed at the moment the ejection charge
    would fire (burn time + delay), or ejection_before_impact False if the
    rocket is already back on the ground by then.
    """
    if dry_mass_kg <= 0 or diameter_mm <= 0 or cd < 0 or dt <= 0:
        raise ValueError("mass, diameter and dt must be positive, cd zero or more")
    area = frontal_area_m2(diameter_mm)
    burn = motor.burn_time_s
    t, h, v = 0.0, 0.0, 0.0
    out = {
        "liftoff_mass_kg": dry_mass_kg + motor.mass_kg(0.0, motor_mass_kg),
        "burn_time_s": burn,
        "liftoff_time_s": None,
        "rod_exit_speed_ms": None,
        "burnout_speed_ms": None,
        "burnout_height_m": None,
        "max_speed_ms": 0.0,
        "apogee_m": 0.0,
        "apogee_time_s": None,
        "impact_time_s": None,
        "impact_speed_ms": None,
    }
    eject_t = None if delay_s is None else burn + delay_s
    if eject_t is not None:
        out.update({"ejection_time_s": eject_t, "ejection_before_impact": False,
                    "ejection_height_m": None, "ejection_speed_ms": None})
    left_pad = False
    while t < t_max:
        h_new, v_new = step(t, h, v, dt, motor, dry_mass_kg, cd, area, rho, motor_mass_kg)
        t_new = t + dt
        if not left_pad and h_new > 0:
            left_pad = True
            out["liftoff_time_s"] = t
        if out["rod_exit_speed_ms"] is None and h_new >= rod_length_m:
            out["rod_exit_speed_ms"] = v_new
        if out["burnout_speed_ms"] is None and t_new >= burn:
            out["burnout_speed_ms"] = v_new
            out["burnout_height_m"] = h_new
        if v_new > out["max_speed_ms"]:
            out["max_speed_ms"] = v_new
        if h_new > out["apogee_m"]:
            out["apogee_m"] = h_new
            out["apogee_time_s"] = t_new
        if (eject_t is not None and out["ejection_speed_ms"] is None
                and left_pad and t_new >= eject_t and h_new > 0):
            out["ejection_before_impact"] = True
            out["ejection_height_m"] = h_new
            out["ejection_speed_ms"] = v_new
        if left_pad and h_new <= 0:
            out["impact_time_s"] = t_new
            out["impact_speed_ms"] = abs(v_new)
            break
        if not left_pad and t_new > burn:
            break  # the motor burned out and the rocket never moved
        t, h, v = t_new, h_new, v_new
    if out["apogee_time_s"] is not None:
        out["coast_time_s"] = out["apogee_time_s"] - burn
    else:
        out["coast_time_s"] = None
    return out


def best_delay(coast_time_s, available):
    """The available delay closest to the time from burnout to apogee."""
    if not available:
        raise ValueError("no delays to choose from")
    return min(available, key=lambda d: (abs(d - coast_time_s), d))


def fit_cd(measured_apogee_m, motor, dry_mass_kg, diameter_mm, rho=RHO_SEA_LEVEL,
           motor_mass_kg=None, lo=0.0, hi=3.0, tol_m=0.05, dt=0.002):
    """The drag coefficient that makes the simulator match a measured apogee.

    More drag always means less height, so the answer is found by halving the
    interval: try the middle, keep the half that contains the measurement.
    Raises ValueError if the measurement is outside what any cd from lo to hi
    can produce (for example higher than a flight with no drag at all).
    """
    def apogee(cd):
        return simulate(motor, dry_mass_kg, diameter_mm, cd, rho=rho, dt=dt,
                        motor_mass_kg=motor_mass_kg)["apogee_m"]
    top, bottom = apogee(lo), apogee(hi)
    if not bottom <= measured_apogee_m <= top:
        raise ValueError("measured apogee %.1f m is outside the range %.1f to %.1f m the model can reach"
                         % (measured_apogee_m, bottom, top))
    for _ in range(60):
        mid = (lo + hi) / 2.0
        a = apogee(mid)
        if abs(a - measured_apogee_m) <= tol_m:
            return mid
        if a > measured_apogee_m:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2.0


def ideal_delta_v(motor, dry_mass_kg, motor_mass_kg=None):
    """Speed gain from the rocket equation, with no gravity and no drag.

    delta_v = Isp * g0 * ln(m_start / m_end). See Space 1 for where it comes from.
    """
    m0 = dry_mass_kg + motor.mass_kg(0.0, motor_mass_kg)
    m1 = m0 - motor.propellant_kg
    return motor.specific_impulse_s * G0 * math.log(m0 / m1)
