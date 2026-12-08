"""Lessons 3 and 4: circular orbits, Kepler's third law, orbital energy and vis-viva.

r is always a distance from the CENTER of the body being orbited, in meters.
Altitude is height above the surface. Mixing the two is the most common
mistake in this subject, so the conversion has its own two functions.
"""
import math

from .constants import MU_EARTH, R_EARTH, TWO_PI


def radius_from_altitude(altitude_m, body_radius=R_EARTH):
    return body_radius + altitude_m


def altitude_from_radius(r, body_radius=R_EARTH):
    return r - body_radius


def circular_speed(mu, r):
    """Speed that holds a circular orbit at radius r: v = sqrt(mu / r)."""
    return math.sqrt(mu / r)


def escape_speed(mu, r):
    """Speed that just never comes back: sqrt(2 mu / r), which is 1.414 times the circular speed."""
    return math.sqrt(2.0 * mu / r)


def period(mu, a):
    """Time for one orbit. Kepler's third law: T = 2 pi sqrt(a^3 / mu).

    a is the semi-major axis: half the long width of the ellipse. For a circle it is the radius.
    """
    return TWO_PI * math.sqrt(a ** 3 / mu)


def semi_major_axis_from_period(mu, T):
    """Kepler's third law turned around: a = (mu T^2 / (4 pi^2)) ^ (1/3)."""
    return (mu * T * T / (TWO_PI ** 2)) ** (1.0 / 3.0)


def kepler_ratio(a, T):
    """T^2 / a^3. Kepler's third law says every body orbiting the same mass gives the same number."""
    return T * T / a ** 3


def period_from_altitude_minutes(altitude_km, mu=MU_EARTH, body_radius=R_EARTH):
    """Circular orbit period in minutes from an altitude in kilometers."""
    return period(mu, body_radius + altitude_km * 1000.0) / 60.0


def specific_energy(mu, a):
    """Orbital energy per kilogram: -mu / (2 a), in J/kg. It depends only on the size of the orbit."""
    return -mu / (2.0 * a)


def vis_viva(mu, r, a):
    """Speed at distance r on an orbit of semi-major axis a: v = sqrt(mu (2/r - 1/a))."""
    return math.sqrt(mu * (2.0 / r - 1.0 / a))


def semi_major_axis_from_state(mu, r, v):
    """Vis-viva turned around: the size of the orbit you are on, from where you are and how fast."""
    return 1.0 / (2.0 / r - v * v / mu)


def semi_major_axis(r_low, r_high):
    """Half the long width of an ellipse, from its nearest and farthest distances."""
    return (r_low + r_high) / 2.0


def eccentricity(r_low, r_high):
    """How stretched the ellipse is. 0 is a circle. Just under 1 is a very long ellipse."""
    return (r_high - r_low) / (r_high + r_low)


def apsides(a, e):
    """Nearest and farthest distances from the center: a (1 - e) and a (1 + e)."""
    return a * (1.0 - e), a * (1.0 + e)
