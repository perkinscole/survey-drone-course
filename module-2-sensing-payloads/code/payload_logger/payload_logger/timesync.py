"""GPS time for the log, without touching the Pi's system clock.

The Pi 4 has no battery clock. Away from a network its clock starts from the
last time it saved, so it can be wrong by hours or days. The autopilot knows
UTC from the GPS and sends it in SYSTEM_TIME. We remember the newest
SYSTEM_TIME and the monotonic clock reading when it arrived, and work out UTC
for any later moment from the two.
"""

from __future__ import annotations

from datetime import datetime, timezone

from .messages import SystemTime

# Any time before this is "the GPS has not told the autopilot the time yet".
MIN_VALID_UNIX_S = 1577836800.0  # 2020-01-01T00:00:00Z


class TimeSync:
    def __init__(self) -> None:
        self._unix_s: float | None = None
        self._mono_s: float | None = None

    def update(self, msg: SystemTime) -> None:
        unix_s = msg.unix_usec / 1e6
        if unix_s >= MIN_VALID_UNIX_S:
            self._unix_s = unix_s
            self._mono_s = msg.mono_s

    @property
    def valid(self) -> bool:
        return self._unix_s is not None

    def utc_at(self, mono_s: float) -> float | None:
        """UTC (seconds since 1970) at a monotonic clock reading, or None if unknown."""
        if self._unix_s is None or self._mono_s is None:
            return None
        return self._unix_s + (mono_s - self._mono_s)

    def offset_s(self, mono_s: float, pi_wall_s: float) -> float | None:
        """GPS time minus Pi clock. Positive means the Pi clock is behind."""
        utc = self.utc_at(mono_s)
        return None if utc is None else utc - pi_wall_s


def format_utc(unix_s: float) -> str:
    """ISO 8601 UTC with milliseconds, for example 2027-03-06T14:00:02.300Z."""
    dt = datetime.fromtimestamp(round(unix_s, 3), tz=timezone.utc)
    return dt.strftime("%Y-%m-%dT%H:%M:%S.") + f"{dt.microsecond // 1000:03d}Z"


def parse_utc(text: str) -> float:
    t = text.strip()
    if t.endswith("Z"):
        t = t[:-1] + "+00:00"
    dt = datetime.fromisoformat(t)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.timestamp()
