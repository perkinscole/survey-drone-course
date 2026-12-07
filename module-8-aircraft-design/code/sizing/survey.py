"""Survey geometry: what the camera sees, and how much ground one flight covers.

Camera numbers are the Raspberry Pi Camera Module 3 from AIRCRAFT.md.
"""

import math

PIXEL_M = 1.4e-6
FOCAL_M = 4.74e-3
LONG_PX = 4608
SHORT_PX = 2592


def gsd_m(height_m):
    """Ground width of one pixel, in meters."""
    return height_m * PIXEL_M / FOCAL_M


def footprint_m(height_m):
    """(long side, short side) of the ground one photo covers."""
    g = gsd_m(height_m)
    return LONG_PX * g, SHORT_PX * g


def _sides(height_m, long_side):
    long_m, short_m = footprint_m(height_m)
    if long_side == "across":
        return long_m, short_m      # across track, along track
    if long_side == "along":
        return short_m, long_m
    raise ValueError("long_side must be 'across' or 'along'")


def line_spacing_m(height_m, side_overlap=0.65, long_side="across"):
    """Distance between flight lines for the wanted overlap between lines (MR-5)."""
    across, _ = _sides(height_m, long_side)
    return across * (1.0 - side_overlap)


def trigger_distance_m(height_m, forward_overlap=0.75, long_side="across"):
    """Distance flown between photos for the wanted overlap along the line (MR-5)."""
    _, along = _sides(height_m, long_side)
    return along * (1.0 - forward_overlap)


def max_ground_speed_ms(height_m, capture_time_s, forward_overlap=0.75, long_side="across"):
    """Fastest ground speed at which the camera can still keep the forward overlap.

    capture_time_s is the longest time one photo takes, measured in Module 2 Build Session A.
    """
    if capture_time_s <= 0:
        raise ValueError("capture time must be positive")
    return trigger_distance_m(height_m, forward_overlap, long_side) / capture_time_s


def blur_limit_s(height_m, ground_speed_ms):
    """Longest exposure that keeps motion blur to one pixel."""
    if ground_speed_ms <= 0:
        raise ValueError("speed must be positive")
    return gsd_m(height_m) / ground_speed_ms


def survey_time_s(site_ha, speed_ms, spacing_m, turn_s, line_length_m=None):
    """Time on the lines for a rectangular site, turns included.

    With no line length given the site is taken as square.
    Returns (seconds, number of lines).
    """
    if site_ha <= 0 or speed_ms <= 0 or spacing_m <= 0:
        raise ValueError("site, speed and spacing must be positive")
    area = site_ha * 10000.0
    length = line_length_m if line_length_m else math.sqrt(area)
    width = area / length
    lines = max(1, math.ceil(width / spacing_m))
    return lines * length / speed_ms + (lines - 1) * turn_s, lines


def flights_needed(site_ha, speed_ms, spacing_m, turn_s, minutes_to_reserve,
                   overhead_s, line_length_m=None):
    """Whole flights needed to cover the site.

    minutes_to_reserve is the flight time to the battery reserve.
    overhead_s is the part of each flight not spent on lines: climb, the leg to
    the first line, the leg home, descent and landing.
    """
    on_lines = minutes_to_reserve * 60.0 - overhead_s
    if on_lines <= 0:
        raise ValueError("no time left for survey lines after the overhead")
    total, _ = survey_time_s(site_ha, speed_ms, spacing_m, turn_s, line_length_m)
    return max(1, math.ceil(total / on_lines))


def area_per_flight_ha(speed_ms, spacing_m, turn_s, minutes_to_reserve, overhead_s):
    """Largest square site, in hectares, that fits in one flight. Found by stepping up in 0.1 ha."""
    tenths = 0
    while tenths < 100000:
        if flights_needed((tenths + 1) / 10.0, speed_ms, spacing_m, turn_s,
                          minutes_to_reserve, overhead_s) > 1:
            break
        tenths += 1
    return tenths / 10.0
