"""Lesson 4: the Hohmann transfer and launch windows."""
import math

from .orbits import circular_speed, vis_viva


def hohmann(mu, r1, r2):
    """Two-burn transfer between circular orbits of radius r1 and r2 around the same body.

    Returns a dict:
      a_transfer   semi-major axis of the transfer ellipse, m
      dv1          speed change of the first burn, m/s (positive speeds you up)
      dv2          speed change of the second burn, m/s
      dv_total     the two sizes added, m/s
      time         coast time, half the period of the transfer ellipse, s
    """
    a = (r1 + r2) / 2.0
    dv1 = vis_viva(mu, r1, a) - circular_speed(mu, r1)
    dv2 = circular_speed(mu, r2) - vis_viva(mu, r2, a)
    return {
        "a_transfer": a,
        "dv1": dv1,
        "dv2": dv2,
        "dv_total": abs(dv1) + abs(dv2),
        "time": math.pi * math.sqrt(a ** 3 / mu),
    }


def synodic_period(T1, T2):
    """Time between repeats of the same line-up of two planets: 1 / |1/T1 - 1/T2|."""
    return 1.0 / abs(1.0 / T1 - 1.0 / T2)


def phase_angle_at_departure(transfer_time, T_target):
    """How far ahead of you, in degrees, the target must be when you leave.

    You travel half an ellipse (180 degrees). The target moves 360 * time / T_target
    degrees meanwhile. The difference is the lead it needs at the start.
    """
    return 180.0 - 360.0 * transfer_time / T_target


def burn_from_parking_orbit(mu_planet, r_park, v_infinity):
    """Speed change, from a circular parking orbit, that leaves the planet with speed v_infinity left over.

    Energy accounting: the speed you need at the parking orbit is
    sqrt(v_infinity^2 + escape speed^2). Subtract the circular speed you already have.
    """
    v_needed = math.sqrt(v_infinity ** 2 + 2.0 * mu_planet / r_park)
    return v_needed - circular_speed(mu_planet, r_park)
