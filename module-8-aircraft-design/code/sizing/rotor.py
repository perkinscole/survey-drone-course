"""Hover by momentum theory.

A rotor hovers by pushing air down. Momentum theory treats the rotor as
a disc and asks only how much air goes through it and how fast. It gives
the least power any rotor of that size could use to make that thrust:

    ideal power = thrust x sqrt(thrust / (2 x air density x disc area))

Real rotors, motors and speed controllers use more. The ratio
ideal / measured electrical power is the hover efficiency of the whole chain.
"""

import math

from .air import RHO


def disc_area_m2(prop_diameter_m, rotor_count=1):
    """Total area swept by rotor_count propellers of the given diameter."""
    if prop_diameter_m <= 0 or rotor_count < 1:
        raise ValueError("diameter must be positive and rotor_count at least 1")
    return rotor_count * math.pi * (prop_diameter_m / 2.0) ** 2


def disc_loading(thrust_n, disc_area):
    """Thrust carried by each square meter of rotor disc, newtons per square meter."""
    if disc_area <= 0:
        raise ValueError("disc area must be positive")
    return thrust_n / disc_area


def induced_velocity(thrust_n, disc_area, rho=RHO):
    """Speed of the air through the disc in hover, m/s."""
    return math.sqrt(disc_loading(thrust_n, disc_area) / (2.0 * rho))


def ideal_hover_power_w(thrust_n, disc_area, rho=RHO):
    """Least possible hover power for this thrust and disc area."""
    return thrust_n * induced_velocity(thrust_n, disc_area, rho)


def hover_efficiency(thrust_n, disc_area, electrical_w, rho=RHO):
    """Ideal power over measured electrical power. Always below 1 for a real aircraft."""
    if electrical_w <= 0:
        raise ValueError("electrical power must be positive")
    return ideal_hover_power_w(thrust_n, disc_area, rho) / electrical_w


def electrical_hover_power_w(thrust_n, disc_area, efficiency, rho=RHO):
    """Estimate of electrical hover power from an assumed whole-chain hover efficiency."""
    if not 0 < efficiency <= 1:
        raise ValueError("efficiency must be between 0 and 1")
    return ideal_hover_power_w(thrust_n, disc_area, rho) / efficiency
