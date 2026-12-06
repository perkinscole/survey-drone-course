"""Plain data types passed from a position source to the logger.

Nothing here knows about MAVLink. `mono_s` is the reading of the logger's
monotonic clock when the message arrived.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Position:
    """From MAVLink GLOBAL_POSITION_INT (the autopilot's fused position)."""

    mono_s: float
    lat: float            # degrees
    lon: float            # degrees
    alt_msl_m: float      # height above mean sea level
    alt_rel_m: float      # height above the takeoff point
    vx_m_s: float = 0.0   # north speed
    vy_m_s: float = 0.0   # east speed
    heading_deg: float | None = None

    @property
    def groundspeed_m_s(self) -> float:
        return (self.vx_m_s ** 2 + self.vy_m_s ** 2) ** 0.5


@dataclass(frozen=True)
class GpsStatus:
    """From MAVLink GPS_RAW_INT (the GPS receiver's own report)."""

    mono_s: float
    fix_type: int             # 0 or 1 none, 2 is 2D, 3 is 3D, higher is better
    satellites: int
    hdop: float | None = None


@dataclass(frozen=True)
class SystemTime:
    """From MAVLink SYSTEM_TIME. unix_usec is UTC from the GPS, in microseconds."""

    mono_s: float
    unix_usec: int


Event = Position | GpsStatus | SystemTime
