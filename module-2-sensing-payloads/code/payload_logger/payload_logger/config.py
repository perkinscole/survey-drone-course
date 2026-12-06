"""Mission numbers for the payload logger.

Fixed numbers come from AIRCRAFT.md and MISSION.md. The three items marked
TODO(learner) are yours. Lesson 2 gives you the exposure and focus values,
Lesson 4 gives you the trigger distance.

The logger runs without them if you pass the values on the command line
(--trigger-distance, --exposure-us, --gain, --lens-position). The service on
the aircraft should not need command line values: finish the TODOs.

Check your work with:

    LEARNER=1 python -m pytest tests/test_learner_exercises.py
"""

from __future__ import annotations

# Camera Module 3 (AIRCRAFT.md).
PIXEL_PITCH_M = 1.4e-6
FOCAL_LENGTH_M = 4.74e-3
IMAGE_WIDTH_PX = 4608
IMAGE_HEIGHT_PX = 2592

# The camera is mounted with its long side across the flight direction, so
# the short side of the image lies along the survey line. Build Session A
# checks this. If you mount it the other way, change this number.
ALONG_TRACK_PX = IMAGE_HEIGHT_PX

# Mission (MISSION.md and AIRCRAFT.md).
SURVEY_HEIGHT_M = 60.0       # MR-3
SURVEY_SPEED_M_S = 5.0       # AIRCRAFT.md
FORWARD_OVERLAP = 0.75       # MR-5, along the line
MAX_POSITION_ERROR_M = 5.0   # MR-6

# Rate the logger asks the autopilot for position messages.
POSITION_RATE_HZ = 10.0


def trigger_distance_m() -> float:
    """Distance flown between photos, in meters.

    TODO(learner), Lesson 4 build task.

    Done looks like: a number that gives MR-5 forward overlap (75%) at 60 m
    in the worst case, not the average case. The trigger fires on the first
    position message at or past this distance, so the real spacing is always
    a little longer than the number you return. Work out how much longer at
    5 m/s and 10 position messages a second, and take it off.

    Return the number, and write the arithmetic in a comment here so the
    next reader can check it.
    """
    raise NotImplementedError("TODO(learner): trigger distance from the MR-5 overlap math")


def max_exposure_us() -> int:
    """Longest exposure time, in microseconds, with under one pixel of motion blur.

    TODO(learner), Lesson 2 build task.

    Done looks like: the time it takes the aircraft to move one ground
    sample distance at survey speed and survey height, rounded down.
    """
    raise NotImplementedError("TODO(learner): exposure limit from the motion blur math")


# TODO(learner), Build Session A. The values you locked on the bench.
# EXPOSURE_US must not be larger than max_exposure_us().
EXPOSURE_US: int | None = None       # microseconds
ANALOGUE_GAIN: float | None = None   # 1.0 or more
LENS_POSITION: float | None = None   # dioptres: 1 / (focus distance in meters)
