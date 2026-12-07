"""Drag polar and glide performance.

The polar used here is the simple two-term one:
    CD = CD0 + k x CL squared,   k = 1 / (pi x e x aspect ratio)
CD0 is the drag that is there at any lift (skin, fuselage, camera pod).
The second term is induced drag, the price of making lift with a wing
of limited span. e is the Oswald efficiency factor, usually 0.7 to 0.9.
"""

import math

from .air import RHO
from . import wing


def induced_factor(aspect, oswald_e=0.8):
    if aspect <= 0 or oswald_e <= 0:
        raise ValueError("aspect ratio and e must be positive")
    return 1.0 / (math.pi * oswald_e * aspect)


def cd_total(cl, cd0, aspect, oswald_e=0.8):
    return cd0 + induced_factor(aspect, oswald_e) * cl ** 2


def lift_to_drag(cl, cd0, aspect, oswald_e=0.8):
    """L/D at one lift coefficient. In a steady glide this is the glide ratio."""
    return cl / cd_total(cl, cd0, aspect, oswald_e)


def best_glide(cd0, aspect, oswald_e=0.8):
    """Returns (cl, l_over_d) at the best glide ratio.

    The best L/D is where induced drag equals CD0.
    """
    k = induced_factor(aspect, oswald_e)
    cl = math.sqrt(cd0 / k)
    return cl, cl / (2.0 * cd0)


def drag_n(weight_n, speed_ms, area_m2, cd0, aspect, oswald_e=0.8, rho=RHO):
    """Drag in level flight at speed_ms, with lift equal to weight."""
    cl = wing.cl_required(weight_n, speed_ms, area_m2, rho)
    return wing.dynamic_pressure(speed_ms, rho) * area_m2 * cd_total(cl, cd0, aspect, oswald_e)


def power_required_w(weight_n, speed_ms, area_m2, cd0, aspect, oswald_e=0.8, rho=RHO):
    """Power the air takes from the aircraft in level flight: drag x speed."""
    return drag_n(weight_n, speed_ms, area_m2, cd0, aspect, oswald_e, rho) * speed_ms


def glide_from_throw(release_height_m, distance_m, time_s):
    """Reduce one hand-launched glide to numbers.

    Returns a dict with glide_ratio (ground distance over height lost),
    speed_ms along the flight path, and sink_ms.
    """
    if release_height_m <= 0 or distance_m <= 0 or time_s <= 0:
        raise ValueError("height, distance and time must be positive")
    path = math.hypot(distance_m, release_height_m)
    return {
        "glide_ratio": distance_m / release_height_m,
        "speed_ms": path / time_s,
        "sink_ms": release_height_m / time_s,
    }


def cd0_from_glide(glide_ratio, cl, aspect, oswald_e=0.8):
    """Work back from a measured glide ratio to CD0.

    In a steady glide L/D equals the glide ratio, so CD = CL / glide ratio,
    and CD0 is what is left after the induced part is taken off.
    """
    if glide_ratio <= 0:
        raise ValueError("glide ratio must be positive")
    return cl / glide_ratio - induced_factor(aspect, oswald_e) * cl ** 2
