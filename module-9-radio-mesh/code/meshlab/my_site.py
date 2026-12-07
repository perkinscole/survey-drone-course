"""Your numbers. Lessons 1, 2 and 4 each have you fill in part of this file.

Run the checks with:   LEARNER=1 python3 -m pytest tests/test_learner_exercises.py
"""

# --- Lesson 1 -------------------------------------------------------------
# Heights above the ground of the two antennas in your Module 2 Lesson 3
# range test (the aircraft on its box, and the laptop radio in your hand).
# TODO(learner): replace None with your measured heights in meters.
SIK_HEIGHT_AIRCRAFT_M = None
SIK_HEIGHT_LAPTOP_M = None

# Your SiK rssi readings at 1, 2, 4, 8, 16 and 32 m, from
# build-record/test-cards/sik-range-table.md.
# TODO(learner): replace the empty list. Leave it empty if you have no table.
SIK_RSSI_TABLE = []

# --- Lesson 2 -------------------------------------------------------------
# The modem preset all three of your nodes use.
# TODO(learner): write it here after you have set it on the nodes.
PRESET = None

# --- Lesson 4 -------------------------------------------------------------
# Shortest time between two photo notices sent from the Pi, in seconds.
# TODO(learner): work it out with tools/airtime.py so that your notices,
# counting one relay repeat of each, use 5 percent of the airtime or less.
# Done looks like: the learner test passes and the number is in your log.
NOTIFY_MIN_INTERVAL_S = None

# Length in bytes of the longest photo notice you could send, for example
# len("PH,9999,-42.23012,-171.34012,120") which is 32.
NOTIFY_TEXT_BYTES = 32
