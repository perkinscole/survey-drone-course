"""Decides when to take a photo: every `distance_m` meters over the ground."""

from __future__ import annotations

from .geo import distance_m
from .messages import GpsStatus, Position

MIN_FIX_TYPE = 3  # 3D fix


class DistanceTrigger:
    def __init__(
        self,
        distance_m: float,
        min_interval_s: float = 0.0,
        min_height_m: float | None = None,
        max_position_age_s: float = 0.3,
    ):
        if distance_m <= 0:
            raise ValueError("trigger distance must be more than 0 m")
        self.distance_m = distance_m
        self.min_interval_s = min_interval_s
        self.min_height_m = min_height_m
        self.max_position_age_s = max_position_age_s
        self._last: Position | None = None

    def distance_since_last(self, pos: Position) -> float | None:
        if self._last is None:
            return None
        return distance_m(self._last.lat, self._last.lon, pos.lat, pos.lon)

    def should_fire(self, pos: Position, gps: GpsStatus | None, now_mono_s: float) -> bool:
        """True if a photo is due at this position."""
        if gps is None or gps.fix_type < MIN_FIX_TYPE:
            return False
        if now_mono_s - pos.mono_s > self.max_position_age_s:
            return False  # an old message from the backlog, not where we are now
        if self.min_height_m is not None and pos.alt_rel_m < self.min_height_m:
            return False
        if self._last is None:
            return True
        if pos.mono_s - self._last.mono_s < self.min_interval_s:
            return False
        return distance_m(self._last.lat, self._last.lon, pos.lat, pos.lon) >= self.distance_m

    def fired(self, pos: Position) -> None:
        """Tell the trigger a photo was taken at this position."""
        self._last = pos
