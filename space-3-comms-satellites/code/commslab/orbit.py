"""Pass geometry for a satellite in a circular orbit (Lesson 3).

A simple model, exact enough to plan with: a round Earth that does not
turn during the ten minutes of a pass, and a satellite moving at constant
speed on a circle. Where a calculus textbook would differentiate the range
to get the range rate, pass_track() takes small time steps and subtracts.

Units: kilometers, seconds, degrees, hertz, unless a name says otherwise.
Real pass times come from commslab/passes.py, which uses published orbit
elements. This file is for understanding the shape of a pass.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

EARTH_RADIUS_KM = 6371.0            # mean radius
MU_EARTH_KM3_S2 = 398_600.4418      # G times the mass of the Earth
SPEED_OF_LIGHT_KM_S = 299_792.458


def orbit_speed_km_s(altitude_km: float) -> float:
    """Speed on a circular orbit: v = sqrt(mu / r). Space 1 derives it."""
    return math.sqrt(MU_EARTH_KM3_S2 / (EARTH_RADIUS_KM + altitude_km))


def orbit_period_s(altitude_km: float) -> float:
    """Time for one orbit: T = 2 pi sqrt(r^3 / mu). Kepler's third law."""
    r = EARTH_RADIUS_KM + altitude_km
    return 2.0 * math.pi * math.sqrt(r ** 3 / MU_EARTH_KM3_S2)


def slant_range_km(altitude_km: float, elevation_deg: float) -> float:
    """Distance from you to the satellite when it is elevation_deg above your horizon."""
    if not -0.001 <= elevation_deg <= 90.001:
        raise ValueError("elevation must be between 0 and 90 degrees")
    re, r = EARTH_RADIUS_KM, EARTH_RADIUS_KM + altitude_km
    s = math.sin(math.radians(elevation_deg))
    return math.sqrt(r * r - re * re * (1.0 - s * s)) - re * s


def earth_angle_deg(altitude_km: float, elevation_deg: float) -> float:
    """Angle at the Earth's center between you and the point under the satellite."""
    re, r = EARTH_RADIUS_KM, EARTH_RADIUS_KM + altitude_km
    el = math.radians(elevation_deg)
    return math.degrees(math.acos(re * math.cos(el) / r) - el)


def footprint_radius_km(altitude_km: float, min_elevation_deg: float = 0.0) -> float:
    """Ground distance from the point under the satellite to the edge of where it can be seen."""
    return EARTH_RADIUS_KM * math.radians(earth_angle_deg(altitude_km, min_elevation_deg))


def doppler_shift_hz(freq_hz: float, range_rate_km_s: float) -> float:
    """Shift of the received frequency. Range rate is negative while the satellite approaches.

    shift = -(range rate / c) * frequency. Approaching gives a positive shift.
    """
    return -range_rate_km_s / SPEED_OF_LIGHT_KM_S * freq_hz


def light_time_s(distance_km: float) -> float:
    """One-way travel time of a radio signal."""
    return distance_km / SPEED_OF_LIGHT_KM_S


@dataclass(frozen=True)
class PassPoint:
    t_s: float              # seconds from closest approach, negative before it
    elevation_deg: float
    range_km: float
    range_rate_km_s: float
    doppler_hz: float


def _range_and_elevation(altitude_km: float, offset_deg: float, along_deg: float) -> tuple[float, float]:
    """Range and elevation with the satellite along_deg along its track from the closest point.

    offset_deg is the Earth angle between you and the ground track at its closest.
    """
    re, r = EARTH_RADIUS_KM, EARTH_RADIUS_KM + altitude_km
    cos_gamma = math.cos(math.radians(offset_deg)) * math.cos(math.radians(along_deg))
    rng = math.sqrt(re * re + r * r - 2.0 * re * r * cos_gamma)
    sin_el = (r * cos_gamma - re) / rng
    return rng, math.degrees(math.asin(max(-1.0, min(1.0, sin_el))))


def pass_track(altitude_km: float, max_elevation_deg: float, freq_hz: float,
               step_s: float = 1.0, min_elevation_deg: float = 0.0) -> list[PassPoint]:
    """One pass, from rising above min_elevation_deg to setting below it.

    max_elevation_deg is how high the satellite gets: 90 is straight overhead.
    """
    if not 0 < max_elevation_deg <= 90:
        raise ValueError("max elevation must be above 0 and at most 90 degrees")
    if step_s <= 0:
        raise ValueError("step must be above zero")
    offset = earth_angle_deg(altitude_km, max_elevation_deg)
    rate_deg_s = 360.0 / orbit_period_s(altitude_km)
    half = 0.0
    while _range_and_elevation(altitude_km, offset, (half + step_s) * rate_deg_s)[1] >= min_elevation_deg:
        half += step_s
        if half > 3600:
            raise RuntimeError("pass did not end: check the inputs")
    points = []
    dt = 0.01                                   # small step for the range rate
    n = int(round(half / step_s))
    for i in range(-n, n + 1):
        t = i * step_s
        rng, el = _range_and_elevation(altitude_km, offset, t * rate_deg_s)
        before = _range_and_elevation(altitude_km, offset, (t - dt) * rate_deg_s)[0]
        after = _range_and_elevation(altitude_km, offset, (t + dt) * rate_deg_s)[0]
        rate = (after - before) / (2.0 * dt)
        points.append(PassPoint(t, el, rng, rate, doppler_shift_hz(freq_hz, rate)))
    return points


def pass_duration_s(altitude_km: float, max_elevation_deg: float, min_elevation_deg: float = 0.0) -> float:
    track = pass_track(altitude_km, max_elevation_deg, 1.0, 1.0, min_elevation_deg)
    return track[-1].t_s - track[0].t_s
