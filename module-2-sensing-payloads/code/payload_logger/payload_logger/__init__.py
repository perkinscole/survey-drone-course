"""Payload logger for the survey quadcopter (Module 2).

Reads position from the autopilot over MAVLink, takes a photo every time the
aircraft has moved a set distance, and writes one CSV row per photo.
"""

__version__ = "0.1.0"
