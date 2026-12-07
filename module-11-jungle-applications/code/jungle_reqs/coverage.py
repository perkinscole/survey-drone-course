"""Coverage and endurance arithmetic for a river corridor survey.

Module 11, Build Session A. Standard library only.

The camera numbers are the ones in AIRCRAFT.md (Raspberry Pi Camera Module 3,
long side across the flight line). The overlap numbers are MR-5. The line and
photo counts use the same rule as Module 6 Lesson 1: divide, round up, add 1.

Every function takes plain numbers and returns plain numbers, so you can check
each one by hand. Nothing here knows about a real aircraft. Put in your own
measured values from the build record.
"""

from __future__ import annotations

import math

# AIRCRAFT.md
PIXEL_UM = 1.4
FOCAL_MM = 4.74
PIXELS_ACROSS = 4608
PIXELS_ALONG = 2592

# MISSION.md
MR5_FORWARD_OVERLAP = 0.75
MR5_SIDE_OVERLAP = 0.65
MR3_HEIGHT_M = 60.0
MR7_FLIGHT_MIN = 12.0
SURVEY_SPEED_MPS = 5.0


def gsd_m(height_m: float, pixel_um: float = PIXEL_UM, focal_mm: float = FOCAL_MM) -> float:
    """Ground sample distance in meters: height x pixel width / focal length."""
    if height_m <= 0:
        raise ValueError("height must be positive")
    return height_m * (pixel_um * 1e-6) / (focal_mm * 1e-3)


def footprint_m(height_m: float) -> tuple[float, float]:
    """Ground covered by one photo: (across the flight line, along it), in meters."""
    g = gsd_m(height_m)
    return g * PIXELS_ACROSS, g * PIXELS_ALONG


def line_spacing_m(height_m: float, side_overlap: float = MR5_SIDE_OVERLAP) -> float:
    """Distance between neighboring flight lines for the given side overlap."""
    _check_fraction(side_overlap)
    return footprint_m(height_m)[0] * (1.0 - side_overlap)


def photo_spacing_m(height_m: float, forward_overlap: float = MR5_FORWARD_OVERLAP) -> float:
    """Distance between photos along a line for the given forward overlap."""
    _check_fraction(forward_overlap)
    return footprint_m(height_m)[1] * (1.0 - forward_overlap)


def lines_for_width(corridor_width_m: float, spacing_m: float) -> int:
    """Number of parallel lines to cover a corridor: width / spacing, rounded up, plus 1."""
    if corridor_width_m < 0 or spacing_m <= 0:
        raise ValueError("width must be zero or more and spacing positive")
    return math.ceil(corridor_width_m / spacing_m) + 1


def survey_distance_m(reach_m: float, lines: int, spacing_m: float) -> float:
    """Distance flown on the lines plus the short turns between them."""
    if reach_m < 0 or lines < 1:
        raise ValueError("reach must be zero or more and lines 1 or more")
    return lines * reach_m + (lines - 1) * spacing_m


def flight_time_min(distance_m: float, speed_mps: float) -> float:
    """Minutes to fly a distance at a steady speed. Ignores climb, turns and wind."""
    if speed_mps <= 0:
        raise ValueError("speed must be positive")
    return distance_m / speed_mps / 60.0


def reach_per_flight_m(flight_min: float, speed_mps: float, lines: int, spacing_m: float,
                       transit_m: float = 0.0) -> float:
    """Longest stretch of corridor one flight can photograph.

    flight_min is the time you allow for the survey (MR-7 says 12 minutes or
    less, landing with 30% left). transit_m is the total distance flown that
    takes no photos: out to the first line and back from the last.
    Returns 0 if the time is not even enough for the transit and the turns.
    """
    if lines < 1:
        raise ValueError("lines must be 1 or more")
    budget_m = flight_min * 60.0 * speed_mps - transit_m - (lines - 1) * spacing_m
    return max(0.0, budget_m / lines)


def flights_needed(reach_m: float, per_flight_m: float) -> int:
    """Flights to cover a reach when one flight covers per_flight_m of it."""
    if per_flight_m <= 0:
        raise ValueError("one flight covers no ground: nothing can be planned")
    return math.ceil(reach_m / per_flight_m)


def area_ha(reach_m: float, corridor_width_m: float) -> float:
    """Corridor area in hectares. One hectare is 10,000 square meters."""
    return reach_m * corridor_width_m / 10000.0


def still_air_range_km(cruise_mps: float, endurance_min: float, reserve_fraction: float = 0.30) -> float:
    """Distance an aircraft can fly on the part of its endurance you allow yourself to use.

    Use your own cruise speed and endurance: measured for the quadcopter
    (Modules 3 and 5), calculated for the Module 8 fixed wing design.
    The default reserve is the 30% in MR-7.
    """
    _check_fraction(reserve_fraction)
    if cruise_mps <= 0 or endurance_min <= 0:
        raise ValueError("speed and endurance must be positive")
    return cruise_mps * endurance_min * 60.0 * (1.0 - reserve_fraction) / 1000.0


def days_to_cover(reach_km: float, km_per_day: float) -> int:
    """Field days to cover a reach once at a given daily rate."""
    if km_per_day <= 0:
        raise ValueError("daily rate must be positive")
    return math.ceil(reach_km / km_per_day)


def launch_points_vlos(reach_m: float, vlos_radius_m: float) -> int:
    """Launch points needed along a reach when the aircraft must stay in sight.

    TODO(learner): Build Session A, Step 4.
    From one launch point on the bank you can fly upstream and downstream, so
    one point serves a stretch 2 x vlos_radius_m long. Return the number of
    launch points, rounded up. Raise ValueError if vlos_radius_m is not positive.

    vlos_radius_m is YOUR number: the greatest distance at which you could
    still see which way the aircraft was pointing on your Module 5 and Module 6
    flights. It is not a legal constant.

    Done looks like: `LEARNER=1 python3 -m pytest -q` passes.
    """
    raise NotImplementedError("TODO(learner): see Build Session A, Step 4")


def _check_fraction(x: float) -> None:
    if not 0.0 <= x < 1.0:
        raise ValueError("a fraction must be at least 0 and less than 1")
