#!/usr/bin/env python3
"""Generate a lawnmower survey mission for a rectangle, as a QGC WPL 110 file.

The rectangle is described from one corner:

    corner (lat, lon)  the corner where the first line starts
    heading            compass direction the first line is flown, degrees true
    length             size along the lines, meters
    width              size across the lines, meters, measured 90 degrees
                       clockwise from heading (to the right of the first line)

Line spacing comes from the camera footprint and the side overlap (MR-5):

    spacing = footprint_across * (1 - side_overlap)

File format: plain text "QGC WPL 110", one mission item per row, tab separated:

    index current frame command p1 p2 p3 p4 lat lon alt autocontinue

Reference: https://mavlink.io/en/file_formats/ (section on the plain-text
format, read 2026-12-06). The field list on that page is the one above, with
latitude before longitude. Its example rows show 8.548 then 47.376, which is
longitude first and does not match its own field list. This script follows the
field list, which is also what pymavlink and ArduPilot read. Row 0 is the home
position. The tests load the output with pymavlink's
own reader (pymavlink.mavwp.MAVWPLoader) to check the format.

Standard library only. pymavlink is needed only by the tests.
"""
from __future__ import annotations

import argparse
import math
from dataclasses import dataclass

EARTH_RADIUS_M = 6378137.0

# MAVLink numbers used in the file. See https://mavlink.io/en/messages/common.html
MAV_FRAME_GLOBAL = 0                # altitude above sea level (used for home row)
MAV_FRAME_GLOBAL_RELATIVE_ALT = 3   # altitude above home
MAV_CMD_NAV_WAYPOINT = 16
MAV_CMD_NAV_RETURN_TO_LAUNCH = 20
MAV_CMD_NAV_TAKEOFF = 22
MAV_CMD_DO_CHANGE_SPEED = 178

# AIRCRAFT.md and MISSION.md numbers
SURVEY_HEIGHT_M = 60.0       # MR-3
MIN_HEIGHT_M = 50.0          # MR-3 floor over the marsh
MAX_HEIGHT_M = 120.0         # MR-3 ceiling (400 ft)
FOOTPRINT_ACROSS_M = 81.0    # long side of the photo, across the flight line. About 82 m in AIRCRAFT.md, rounded down here so side overlap stays at 65% or more
FOOTPRINT_ALONG_M = 46.0     # short side of the photo, along the flight line
SIDE_OVERLAP = 0.65          # MR-5
FRONT_OVERLAP = 0.75         # MR-5
SURVEY_SPEED_MS = 5.0


@dataclass(frozen=True)
class MissionItem:
    seq: int
    current: int
    frame: int
    command: int
    p1: float
    p2: float
    p3: float
    p4: float
    lat: float
    lon: float
    alt: float
    autocontinue: int = 1

    def to_row(self) -> str:
        fields = [
            str(self.seq), str(self.current), str(self.frame), str(self.command),
            f"{self.p1:.6f}", f"{self.p2:.6f}", f"{self.p3:.6f}", f"{self.p4:.6f}",
            f"{self.lat:.8f}", f"{self.lon:.8f}", f"{self.alt:.2f}",
            str(self.autocontinue),
        ]
        return "\t".join(fields)


def line_spacing(footprint_across_m: float, side_overlap: float) -> float:
    """Distance between neighboring flight lines, in meters."""
    if not 0.0 <= side_overlap < 1.0:
        raise ValueError("side_overlap must be 0 or more and less than 1")
    if footprint_across_m <= 0:
        raise ValueError("footprint must be positive")
    return footprint_across_m * (1.0 - side_overlap)


def photo_interval(footprint_along_m: float, front_overlap: float) -> float:
    """Distance flown between photos, in meters."""
    return line_spacing(footprint_along_m, front_overlap)


def line_count(width_m: float, spacing_m: float) -> int:
    """Number of lines so that neighbors are never further apart than spacing_m.

    Lines sit on both edges of the rectangle and are spread evenly between.
    """
    if width_m <= 0:
        return 1
    return int(math.ceil(width_m / spacing_m - 1e-9)) + 1


def offset_latlon(lat: float, lon: float, north_m: float, east_m: float) -> tuple[float, float]:
    """Move a point by meters north and east. Flat-earth arithmetic, good to
    well under a meter across a site a few hundred meters wide."""
    dlat = math.degrees(north_m / EARTH_RADIUS_M)
    dlon = math.degrees(east_m / (EARTH_RADIUS_M * math.cos(math.radians(lat))))
    return lat + dlat, lon + dlon


def distance_m(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Flat-earth distance between two nearby points, meters."""
    north = math.radians(lat2 - lat1) * EARTH_RADIUS_M
    east = math.radians(lon2 - lon1) * EARTH_RADIUS_M * math.cos(math.radians((lat1 + lat2) / 2))
    return math.hypot(north, east)


def grid_points(corner_lat: float, corner_lon: float, heading_deg: float,
                length_m: float, width_m: float, spacing_m: float) -> list[tuple[float, float]]:
    """Turn points of the lawnmower pattern, in flight order, as (lat, lon)."""
    n = line_count(width_m, spacing_m)
    actual_spacing = width_m / (n - 1) if n > 1 else 0.0
    h = math.radians(heading_deg)
    along = (math.cos(h), math.sin(h))                 # (north, east) unit vector
    across = (math.cos(h + math.pi / 2), math.sin(h + math.pi / 2))
    points = []
    for i in range(n):
        off = i * actual_spacing
        start_d, end_d = (0.0, length_m) if i % 2 == 0 else (length_m, 0.0)
        for d in (start_d, end_d):
            north = along[0] * d + across[0] * off
            east = along[1] * d + across[1] * off
            points.append(offset_latlon(corner_lat, corner_lon, north, east))
    return points


def build_mission(home_lat: float, home_lon: float, corner_lat: float, corner_lon: float,
                  heading_deg: float, length_m: float, width_m: float,
                  height_m: float = SURVEY_HEIGHT_M,
                  footprint_across_m: float = FOOTPRINT_ACROSS_M,
                  side_overlap: float = SIDE_OVERLAP,
                  speed_ms: float = SURVEY_SPEED_MS,
                  min_height_m: float = MIN_HEIGHT_M) -> list[MissionItem]:
    """Home row, takeoff, speed change, the grid, then return to launch."""
    if not min_height_m <= height_m <= MAX_HEIGHT_M:
        raise ValueError(
            f"height {height_m} m is outside {min_height_m} to {MAX_HEIGHT_M} m (MR-3)")
    spacing = line_spacing(footprint_across_m, side_overlap)
    rel = MAV_FRAME_GLOBAL_RELATIVE_ALT
    items = [MissionItem(0, 1, MAV_FRAME_GLOBAL, MAV_CMD_NAV_WAYPOINT,
                         0, 0, 0, 0, home_lat, home_lon, 0.0)]
    items.append(MissionItem(1, 0, rel, MAV_CMD_NAV_TAKEOFF, 0, 0, 0, 0, 0.0, 0.0, height_m))
    # DO_CHANGE_SPEED: p1 = 1 means ground speed, p2 = speed in m/s, p3 = -1 no throttle change
    # (MAVLink common.xml). Copter drops this speed when it leaves AUTO, so a pause in BRAKE
    # followed by AUTO flies on at the WP_SPD parameter. Set WP_SPD to the survey speed too.
    items.append(MissionItem(2, 0, rel, MAV_CMD_DO_CHANGE_SPEED, 1, speed_ms, -1, 0, 0.0, 0.0, 0.0))
    for lat, lon in grid_points(corner_lat, corner_lon, heading_deg, length_m, width_m, spacing):
        items.append(MissionItem(len(items), 0, rel, MAV_CMD_NAV_WAYPOINT,
                                 0, 0, 0, 0, lat, lon, height_m))
    items.append(MissionItem(len(items), 0, rel, MAV_CMD_NAV_RETURN_TO_LAUNCH,
                             0, 0, 0, 0, 0.0, 0.0, 0.0))
    return items


def to_wpl(items: list[MissionItem]) -> str:
    return "QGC WPL 110\n" + "\n".join(i.to_row() for i in items) + "\n"


def path_length_m(items: list[MissionItem]) -> float:
    """Ground distance from home through every waypoint and back to home."""
    home = items[0]
    pts = [(home.lat, home.lon)]
    pts += [(i.lat, i.lon) for i in items[1:] if i.command == MAV_CMD_NAV_WAYPOINT]
    pts.append((home.lat, home.lon))
    return sum(distance_m(*a, *b) for a, b in zip(pts, pts[1:]))


def estimate_flight_time_s(items: list[MissionItem], speed_ms: float, height_m: float,
                           climb_ms: float = 2.5, descend_ms: float = 1.0,
                           seconds_per_turn: float = 4.0) -> float:
    """Rough flight time. The climb, descent and turn numbers are guesses.

    TODO(learner): replace climb_ms, descend_ms and seconds_per_turn with the
    values you measure in SITL in Build Session A. Done looks like: this
    estimate is within 10% of the SITL flight time for the 6 hectare mission.
    """
    turns = sum(1 for i in items if i.command == MAV_CMD_NAV_WAYPOINT) - 1
    return (path_length_m(items) / speed_ms + height_m / climb_ms
            + height_m / descend_ms + turns * seconds_per_turn)


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--home", nargs=2, type=float, metavar=("LAT", "LON"), required=True,
                   help="takeoff point. MR-10: dry open ground, never in the marsh")
    p.add_argument("--corner", nargs=2, type=float, metavar=("LAT", "LON"), required=True)
    p.add_argument("--heading", type=float, required=True, help="direction of first line, degrees true")
    p.add_argument("--length", type=float, required=True, help="meters along the lines")
    p.add_argument("--width", type=float, required=True, help="meters across the lines")
    p.add_argument("--height", type=float, default=SURVEY_HEIGHT_M)
    p.add_argument("--footprint-across", type=float, default=FOOTPRINT_ACROSS_M)
    p.add_argument("--footprint-along", type=float, default=FOOTPRINT_ALONG_M)
    p.add_argument("--side-overlap", type=float, default=SIDE_OVERLAP)
    p.add_argument("--front-overlap", type=float, default=FRONT_OVERLAP)
    p.add_argument("--speed", type=float, default=SURVEY_SPEED_MS)
    p.add_argument("--min-height", type=float, default=MIN_HEIGHT_M,
                   help="lower only for the tarp test field, never for the marsh")
    p.add_argument("-o", "--output", default="survey.waypoints")
    a = p.parse_args(argv)

    items = build_mission(a.home[0], a.home[1], a.corner[0], a.corner[1], a.heading,
                          a.length, a.width, a.height, a.footprint_across,
                          a.side_overlap, a.speed, a.min_height)
    with open(a.output, "w", encoding="ascii") as f:
        f.write(to_wpl(items))

    spacing = line_spacing(a.footprint_across, a.side_overlap)
    n = line_count(a.width, spacing)
    t = estimate_flight_time_s(items, a.speed, a.height)
    print(f"area              {a.length * a.width / 10000:.2f} hectares")
    print(f"line spacing      {spacing:.1f} m maximum, {a.width / max(n - 1, 1):.1f} m used")
    print(f"lines             {n}")
    print(f"photo every       {photo_interval(a.footprint_along, a.front_overlap):.1f} m "
          f"({photo_interval(a.footprint_along, a.front_overlap) / a.speed:.1f} s at {a.speed} m/s)")
    print(f"path length       {path_length_m(items):.0f} m")
    print(f"estimated time    {t / 60:.1f} min (MR-7 limit is 12 min)")
    if t > 12 * 60:
        print("WARNING: estimate is over the MR-7 limit. Split the site into two flights.")
    print(f"wrote {len(items)} items to {a.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
