"""Lesson 3: Newton's law of gravitation."""
from .constants import G, MU_EARTH, R_EARTH


def force(m1, m2, r):
    """Pull between two masses whose centers are r apart: F = G m1 m2 / r^2, in newtons."""
    return G * m1 * m2 / (r * r)


def acceleration(mu, r):
    """Acceleration of anything at distance r from the center of a body: g = mu / r^2."""
    return mu / (r * r)


def g_at_altitude(altitude_m, mu=MU_EARTH, body_radius=R_EARTH):
    """Gravity at a height above the surface. At 400 km it is still about 8.7 m/s^2."""
    return acceleration(mu, body_radius + altitude_m)
