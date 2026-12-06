"""Distance and camera geometry. Arithmetic only, no MAVLink, no camera."""

from __future__ import annotations

import math

EARTH_RADIUS_M = 6371000.0


def distance_m(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Ground distance between two points in decimal degrees (haversine)."""
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = p2 - p1
    dl = math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * EARTH_RADIUS_M * math.asin(min(1.0, math.sqrt(a)))


def to_local_m(lat: float, lon: float, lat0: float, lon0: float) -> tuple[float, float]:
    """East and north offsets in meters from (lat0, lon0). Good for a few km."""
    east = math.radians(lon - lon0) * EARTH_RADIUS_M * math.cos(math.radians(lat0))
    north = math.radians(lat - lat0) * EARTH_RADIUS_M
    return east, north


def offset_latlon(lat: float, lon: float, east_m: float, north_m: float) -> tuple[float, float]:
    """The point east_m and north_m away from (lat, lon)."""
    dlat = math.degrees(north_m / EARTH_RADIUS_M)
    dlon = math.degrees(east_m / (EARTH_RADIUS_M * math.cos(math.radians(lat))))
    return lat + dlat, lon + dlon


def cross_track_m(lat: float, lon: float, a: tuple[float, float], b: tuple[float, float]) -> float:
    """Distance in meters from a point to the straight segment a to b."""
    px, py = to_local_m(lat, lon, a[0], a[1])
    bx, by = to_local_m(b[0], b[1], a[0], a[1])
    seg2 = bx * bx + by * by
    if seg2 == 0:
        return math.hypot(px, py)
    t = max(0.0, min(1.0, (px * bx + py * by) / seg2))
    return math.hypot(px - t * bx, py - t * by)


def gsd_m(height_m: float, pixel_pitch_m: float, focal_length_m: float) -> float:
    """Ground sample distance: the ground width one pixel covers."""
    return height_m * pixel_pitch_m / focal_length_m


def footprint_m(height_m: float, pixels: int, pixel_pitch_m: float, focal_length_m: float) -> float:
    """Ground length covered by `pixels` pixels of the sensor."""
    return pixels * gsd_m(height_m, pixel_pitch_m, focal_length_m)


def overlap_fraction(spacing_m: float, footprint_along_m: float) -> float:
    """Share of one photo that the next photo also covers. Can be negative (a gap)."""
    return 1.0 - spacing_m / footprint_along_m
