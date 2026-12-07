"""Shared helpers for the Module 6 data scripts.

Reads the payload logger CSV, converts positions to local meters and splits a
flight into transects (the straight parallel survey lines of MR-4).

Payload logger columns this module depends on. They are the REQUIRED_COLUMNS
in module-2-sensing-payloads/code/payload_logger/payload_logger/csvlog.py:

    time_utc   ISO 8601 UTC time of the photo, for example 2027-03-06T14:00:02.300Z
    lat        latitude in decimal degrees, WGS84
    lon        longitude in decimal degrees, WGS84
    alt_m      height above the takeoff point in meters
    filename   photo file name, no folder

The logger writes more columns. These scripts use four of them when present
(alt_msl_m, fix_type, hdop, pos_age_s) and keep the rest untouched.
"""

from __future__ import annotations

import csv
import math
from dataclasses import dataclass, field
from datetime import datetime, timezone

REQUIRED_COLUMNS = ("time_utc", "lat", "lon", "alt_m", "filename")

# Camera numbers from AIRCRAFT.md (Raspberry Pi Camera Module 3).
PIXEL_PITCH_M = 1.4e-6
FOCAL_LENGTH_M = 4.74e-3
IMAGE_WIDTH_PX = 4608
IMAGE_HEIGHT_PX = 2592

# Mission requirements from MISSION.md. If you set a stricter value for your site,
# write it in your survey protocol first, then here.
MR3_SURVEY_HEIGHT_M = 60.0
MR3_MIN_HEIGHT_M = 50.0
MR3_MAX_HEIGHT_M = 120.0
MR4_MAX_AREA_HA = 3.0
MR5_ALONG_OVERLAP = 0.75
MR5_CROSS_OVERLAP = 0.65
MR6_POSITION_ERROR_M = 5.0
MR7_MAX_FLIGHT_MIN = 12.0

EARTH_RADIUS_M = 6371000.0


@dataclass
class Photo:
    """One row of the payload logger CSV."""

    row: int                  # 1-based data row number in the file
    time: datetime | None
    lat: float
    lon: float
    alt_m: float
    filename: str
    raw: dict = field(default_factory=dict)
    east: float = 0.0         # local meters, filled by to_local()
    north: float = 0.0


def parse_time(text: str) -> datetime:
    """Parse an ISO 8601 time. A missing zone is treated as UTC."""
    t = text.strip()
    if t.endswith("Z"):
        t = t[:-1] + "+00:00"
    dt = datetime.fromisoformat(t)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def format_time(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"


def read_logger_csv(path: str) -> tuple[list[Photo], list[str]]:
    """Return (photos, problems). Rows that cannot be parsed go into problems."""
    photos: list[Photo] = []
    problems: list[str] = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        missing = [c for c in REQUIRED_COLUMNS if c not in (reader.fieldnames or [])]
        if missing:
            raise ValueError(f"{path}: missing column(s) {', '.join(missing)}")
        for i, raw in enumerate(reader, start=1):
            try:
                photos.append(
                    Photo(
                        row=i,
                        time=parse_time(raw["time_utc"]),
                        lat=float(raw["lat"]),
                        lon=float(raw["lon"]),
                        alt_m=float(raw["alt_m"]),
                        filename=raw["filename"].strip(),
                        raw=dict(raw),
                    )
                )
            except (ValueError, TypeError, AttributeError) as exc:
                problems.append(f"row {i}: cannot parse ({exc})")
    return photos, problems


def read_fieldnames(path: str) -> list[str]:
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f).fieldnames or [])


def gsd_m(height_m: float) -> float:
    """Ground sample distance: the ground width one pixel covers."""
    return height_m * PIXEL_PITCH_M / FOCAL_LENGTH_M


def footprint_m(height_m: float, long_side_across_track: bool = True) -> tuple[float, float]:
    """Return (along_track_m, cross_track_m) of one photo on flat ground."""
    g = gsd_m(height_m)
    long_side = IMAGE_WIDTH_PX * g
    short_side = IMAGE_HEIGHT_PX * g
    if long_side_across_track:
        return short_side, long_side
    return long_side, short_side


def offset_m(lat0: float, lon0: float, lat: float, lon: float) -> tuple[float, float]:
    """East and north distance in meters from (lat0, lon0). Good for small sites."""
    north = math.radians(lat - lat0) * EARTH_RADIUS_M
    east = math.radians(lon - lon0) * EARTH_RADIUS_M * math.cos(math.radians(lat0))
    return east, north


def latlon_from_offset(lat0: float, lon0: float, east: float, north: float) -> tuple[float, float]:
    lat = lat0 + math.degrees(north / EARTH_RADIUS_M)
    lon = lon0 + math.degrees(east / (EARTH_RADIUS_M * math.cos(math.radians(lat0))))
    return lat, lon


def distance_m(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    e, n = offset_m(lat1, lon1, lat2, lon2)
    return math.hypot(e, n)


def to_local(photos: list[Photo]) -> tuple[float, float]:
    """Fill east and north on every photo. Returns the origin (lat0, lon0)."""
    if not photos:
        return 0.0, 0.0
    lats = sorted(p.lat for p in photos)
    lons = sorted(p.lon for p in photos)
    lat0 = lats[len(lats) // 2]
    lon0 = lons[len(lons) // 2]
    for p in photos:
        p.east, p.north = offset_m(lat0, lon0, p.lat, p.lon)
    return lat0, lon0


def dominant_axis_deg(photos: list[Photo]) -> float:
    """Direction of the survey lines, 0 to 180 degrees clockwise from north.

    Uses a histogram of step directions weighted by step length, so the long
    straight lines win over the short turns.
    """
    bins = [0.0] * 36
    for a, b in zip(photos, photos[1:]):
        de, dn = b.east - a.east, b.north - a.north
        step = math.hypot(de, dn)
        if step < 0.5:
            continue
        bearing = math.degrees(math.atan2(de, dn)) % 180.0
        bins[int(bearing // 5) % 36] += step
    best = max(range(36), key=lambda i: bins[i - 1] + bins[i] + bins[(i + 1) % 36])
    return best * 5 + 2.5


@dataclass
class Transect:
    photos: list[Photo]
    cross_m: float      # mean position across the lines
    direction: int      # +1 or -1 along the line axis


def split_transects(photos: list[Photo], min_photos: int = 3) -> tuple[list[Transect], float]:
    """Split a flight into transects. Returns (transects, axis_deg).

    A transect is a run of photos that keeps moving the same way along the
    line axis without stepping sideways by more than it moves forward.
    Call to_local() first.
    """
    if len(photos) < min_photos:
        return [], 0.0
    axis = dominant_axis_deg(photos)
    ux, uy = math.sin(math.radians(axis)), math.cos(math.radians(axis))   # along
    vx, vy = uy, -ux                                                      # across

    def along(p: Photo) -> float:
        return p.east * ux + p.north * uy

    def across(p: Photo) -> float:
        return p.east * vx + p.north * vy

    runs: list[tuple[list[Photo], int]] = []
    current: list[Photo] = [photos[0]]
    direction = 0
    for a, b in zip(photos, photos[1:]):
        du = along(b) - along(a)
        dv = across(b) - across(a)
        on_line = abs(du) > abs(dv) and abs(du) > 0.5
        step_dir = 1 if du > 0 else -1
        if on_line and (direction == 0 or step_dir == direction):
            direction = step_dir
            current.append(b)
        else:
            runs.append((current, direction))
            current = [b]
            direction = 0
    runs.append((current, direction))

    transects = [
        Transect(photos=r, cross_m=sum(across(p) for p in r) / len(r), direction=d)
        for r, d in runs
        if len(r) >= min_photos
    ]
    return transects, axis


def along_positions(transect: Transect, axis_deg: float) -> list[float]:
    ux, uy = math.sin(math.radians(axis_deg)), math.cos(math.radians(axis_deg))
    return [p.east * ux + p.north * uy for p in transect.photos]
