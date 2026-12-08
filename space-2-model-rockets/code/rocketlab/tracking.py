"""Altitude from angles measured on the ground."""
import math


def single_station_m(baseline_m, elevation_deg, eye_height_m=0.0):
    """Height from one tracker: baseline * tan(angle) + eye height.

    Correct only if the rocket is straight above the pad at its peak.
    """
    if not 0 < elevation_deg < 90 or baseline_m <= 0:
        raise ValueError("baseline must be positive and the angle between 0 and 90 degrees")
    return baseline_m * math.tan(math.radians(elevation_deg)) + eye_height_m


def two_station_inline_m(baseline_m, elevation_a_deg, elevation_b_deg, eye_height_m=0.0):
    """Height from two trackers on opposite sides of the pad.

    baseline_m is the distance between the two trackers, with the pad on the
    line between them. Correct if the rocket stays in the vertical plane
    through that line: drift along the line no longer matters, drift across
    it still does.

        h = b * tan(A) * tan(B) / (tan(A) + tan(B))
    """
    for e in (elevation_a_deg, elevation_b_deg):
        if not 0 < e < 90:
            raise ValueError("angles must be between 0 and 90 degrees")
    if baseline_m <= 0:
        raise ValueError("baseline must be positive")
    ta, tb = math.tan(math.radians(elevation_a_deg)), math.tan(math.radians(elevation_b_deg))
    return baseline_m * ta * tb / (ta + tb) + eye_height_m


def single_station_error_m(baseline_m, elevation_deg, angle_error_deg=2.0):
    """How much the single station answer moves if the angle is off by angle_error_deg."""
    hi = min(89.9, elevation_deg + angle_error_deg)
    return single_station_m(baseline_m, hi) - single_station_m(baseline_m, elevation_deg)
