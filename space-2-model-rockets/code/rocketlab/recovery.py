"""Recovery: how fast the rocket comes down and how far the wind carries it."""
import math

from . import G0
from .atmosphere import RHO_SEA_LEVEL


def canopy_area_m2(diameter_mm):
    """Flat area of a round (or near round, such as hexagon) parachute."""
    return math.pi * (diameter_mm / 1000.0) ** 2 / 4.0


def descent_rate_ms(mass_kg, area_m2, cd=0.8, rho=RHO_SEA_LEVEL):
    """Steady descent speed, where drag equals weight.

    v = sqrt(2 * m * g / (rho * Cd * A))
    """
    if min(mass_kg, area_m2, cd, rho) <= 0:
        raise ValueError("mass, area, cd and rho must be positive")
    return math.sqrt(2.0 * mass_kg * G0 / (rho * cd * area_m2))


def area_for_rate_m2(mass_kg, rate_ms, cd=0.8, rho=RHO_SEA_LEVEL):
    """Canopy area that gives a chosen descent rate."""
    if min(mass_kg, rate_ms, cd, rho) <= 0:
        raise ValueError("mass, rate, cd and rho must be positive")
    return 2.0 * mass_kg * G0 / (rho * cd * rate_ms ** 2)


def diameter_for_rate_mm(mass_kg, rate_ms, cd=0.8, rho=RHO_SEA_LEVEL):
    """Round parachute diameter that gives a chosen descent rate."""
    return 1000.0 * math.sqrt(4.0 * area_for_rate_m2(mass_kg, rate_ms, cd, rho) / math.pi)


def fall_time_s(mass_kg, area_m2, cd, drop_height_m, rho=RHO_SEA_LEVEL, dt=0.001):
    """Time to fall drop_height_m from rest with the canopy already open, by small time steps."""
    t, h, v = 0.0, 0.0, 0.0
    while h < drop_height_m:
        drag = 0.5 * rho * v * v * cd * area_m2
        v += (G0 - drag / mass_kg) * dt
        h += v * dt
        t += dt
    return t


def cd_from_drop(mass_kg, area_m2, drop_height_m, fall_time_s_measured, rho=RHO_SEA_LEVEL):
    """Drag coefficient from a timed drop that starts from rest.

    The mass needs the first few tenths of a second to reach steady speed, so
    height / time is lower than the steady speed. This function allows for
    that: it finds the cd whose simulated fall takes the measured time.
    """
    if min(mass_kg, area_m2, drop_height_m, fall_time_s_measured) <= 0:
        raise ValueError("all inputs must be positive")
    free_fall = math.sqrt(2.0 * drop_height_m / G0)
    if fall_time_s_measured <= free_fall:
        raise ValueError("that is as fast as a fall with no parachute (%.2f s): check the timing" % free_fall)
    lo, hi = 0.0, 50.0
    for _ in range(60):
        mid = (lo + hi) / 2.0
        if fall_time_s(mass_kg, area_m2, mid, drop_height_m, rho) < fall_time_s_measured:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2.0


def equivalent_drop_height_m(speed_ms):
    """The height of a free fall, with no drag, that ends at this speed: v^2 / (2 g)."""
    return speed_ms ** 2 / (2.0 * G0)


def drift_m(deploy_height_m, rate_ms, wind_ms):
    """How far a steady wind carries the rocket during the descent."""
    if rate_ms <= 0:
        raise ValueError("descent rate must be positive")
    return wind_ms * deploy_height_m / rate_ms
