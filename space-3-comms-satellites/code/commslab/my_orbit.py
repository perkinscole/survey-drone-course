"""Your Lesson 3 exercise: two functions, written by you.

Write each one from the equation in the lesson, then run:

    LEARNER=1 python3 -m pytest tests/test_learner_exercises.py -k lesson_3

The tests compare your answers with commslab/orbit.py. Do not import that
file here. Done looks like: both tests pass, and you can say aloud what
each symbol in each line is and what its unit is.
"""

import math  # noqa: F401  (you will need it)

EARTH_RADIUS_KM = 6371.0
SPEED_OF_LIGHT_KM_S = 299_792.458


def doppler_shift_hz(freq_hz: float, range_rate_km_s: float) -> float:
    """Shift in hertz of a signal sent at freq_hz.

    range_rate_km_s is how fast the distance to the satellite is changing.
    It is negative while the satellite comes toward you.
    """
    # TODO(learner): one line. A satellite closing at 6.6 km/s on 137.9 MHz
    # should give a little over +3,000 Hz.
    raise NotImplementedError


def slant_range_km(altitude_km: float, elevation_deg: float) -> float:
    """Distance to a satellite at altitude_km when it is elevation_deg above the horizon.

    At 90 degrees it must return the altitude. At 0 degrees and 820 km it
    should return about 3,335 km.
    """
    # TODO(learner): the lesson gives the triangle. Use math.radians().
    raise NotImplementedError
