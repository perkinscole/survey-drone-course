"""Clocks. The logger never calls time.time() directly, so tests can fake time."""

from __future__ import annotations

import time


class SystemClock:
    def monotonic(self) -> float:
        return time.monotonic()

    def time(self) -> float:
        """Pi wall clock, seconds since 1970 UTC. May be wrong: the Pi 4 has no clock battery."""
        return time.time()


class SimClock:
    """A clock that only moves when told to. Used with replay and synthetic sources."""

    def __init__(self, mono_s: float = 0.0, wall_s: float = 0.0):
        self._mono = mono_s
        self._wall_minus_mono = wall_s - mono_s

    def monotonic(self) -> float:
        return self._mono

    def time(self) -> float:
        return self._mono + self._wall_minus_mono

    def set(self, mono_s: float) -> None:
        if mono_s > self._mono:
            self._mono = mono_s

    def advance(self, seconds: float) -> None:
        self._mono += seconds
