"""Lesson 4: the Tsiolkovsky rocket equation."""
import math

from .constants import G0


def exhaust_velocity(isp_seconds):
    """Exhaust velocity in m/s from specific impulse in seconds: ve = Isp * g0."""
    return isp_seconds * G0


def specific_impulse(ve):
    """Specific impulse in seconds from exhaust velocity in m/s."""
    return ve / G0


def delta_v(ve, m_full, m_empty):
    """The rocket equation: dv = ve * ln(m_full / m_empty).

    m_full is the mass at the start of the burn, m_empty the mass at the end.
    The ratio m_full / m_empty is the mass ratio. It is always more than 1.
    """
    if m_empty <= 0 or m_full < m_empty:
        raise ValueError("m_full must be at least m_empty, and both positive")
    return ve * math.log(m_full / m_empty)


def mass_ratio(dv, ve):
    """The mass ratio a speed change needs: m_full / m_empty = e^(dv / ve)."""
    return math.exp(dv / ve)


def propellant_fraction(dv, ve):
    """Share of the starting mass that must be propellant: 1 - e^(-dv / ve)."""
    return 1.0 - math.exp(-dv / ve)


def propellant_mass(dv, ve, m_empty):
    """Kilograms of propellant needed to give m_empty kilograms a speed change dv."""
    return m_empty * (mass_ratio(dv, ve) - 1.0)


def staged_delta_v(stages, payload):
    """Total dv of a stack of stages, burned bottom first, each dropped when empty.

    stages: list of (ve, propellant_mass, dry_mass), bottom stage first.
    payload: mass carried above the top stage, kg.
    """
    total = 0.0
    for i, (ve, prop, dry) in enumerate(stages):
        above = payload + sum(p + d for _, p, d in stages[i + 1:])
        total += delta_v(ve, above + prop + dry, above + dry)
    return total
