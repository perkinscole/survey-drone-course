"""Lift, wing loading, stall speed, aspect ratio and Reynolds number."""

import math

from .air import RHO, NU


def dynamic_pressure(speed_ms, rho=RHO):
    """q = 1/2 x density x speed squared, in pascals."""
    return 0.5 * rho * speed_ms ** 2


def lift_n(speed_ms, area_m2, cl, rho=RHO):
    """The lift equation: L = 1/2 x density x speed squared x wing area x CL."""
    return dynamic_pressure(speed_ms, rho) * area_m2 * cl


def cl_required(weight_n, speed_ms, area_m2, rho=RHO):
    """Lift coefficient the wing must make to carry weight_n at speed_ms."""
    if speed_ms <= 0 or area_m2 <= 0:
        raise ValueError("speed and area must be positive")
    return weight_n / (dynamic_pressure(speed_ms, rho) * area_m2)


def speed_for_cl(weight_n, area_m2, cl, rho=RHO):
    """Speed at which the wing carries weight_n at lift coefficient cl."""
    if area_m2 <= 0 or cl <= 0:
        raise ValueError("area and cl must be positive")
    return math.sqrt(2.0 * weight_n / (rho * area_m2 * cl))


def stall_speed(weight_n, area_m2, cl_max, rho=RHO):
    """Slowest speed in level flight: the speed for the largest CL the wing can make."""
    return speed_for_cl(weight_n, area_m2, cl_max, rho)


def wing_loading(weight_n, area_m2):
    """Weight carried by each square meter of wing, in newtons per square meter."""
    if area_m2 <= 0:
        raise ValueError("area must be positive")
    return weight_n / area_m2


def wing_loading_g_dm2(mass_g, area_m2):
    """The model builder's unit: grams per square decimeter. 1 m2 is 100 dm2."""
    if area_m2 <= 0:
        raise ValueError("area must be positive")
    return mass_g / (area_m2 * 100.0)


def area_for_stall(weight_n, stall_ms, cl_max, rho=RHO):
    """Wing area that gives the wanted stall speed."""
    if stall_ms <= 0 or cl_max <= 0:
        raise ValueError("stall speed and cl_max must be positive")
    return weight_n / (dynamic_pressure(stall_ms, rho) * cl_max)


def aspect_ratio(span_m, area_m2):
    """Span squared over area. For a rectangle this is span over chord."""
    if area_m2 <= 0:
        raise ValueError("area must be positive")
    return span_m ** 2 / area_m2


def mean_chord(span_m, area_m2):
    """Average chord: area over span."""
    if span_m <= 0:
        raise ValueError("span must be positive")
    return area_m2 / span_m


def span_for(area_m2, aspect):
    """Span that gives the wanted aspect ratio for a given area."""
    return math.sqrt(area_m2 * aspect)


def reynolds(speed_ms, chord_m, nu=NU):
    """Reynolds number: speed x chord / kinematic viscosity. No units."""
    return speed_ms * chord_m / nu
