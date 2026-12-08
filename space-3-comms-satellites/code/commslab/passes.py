"""Real pass predictions from two line elements (Lesson 3).

Needs the skyfield package (pip install skyfield), which brings the sgp4
orbit model with it. Nothing here goes on the network: you download the
two line element file yourself and pass its text in.

A two line element set (TLE) is three lines: a name, then two lines of
numbers that describe one satellite's orbit at one moment (its epoch).
Predictions drift as the elements age. Use a file less than a week old.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta, timezone

SPEED_OF_LIGHT_KM_S = 299_792.458


@dataclass(frozen=True)
class Pass:
    rise_utc: datetime
    peak_utc: datetime
    set_utc: datetime
    max_elevation_deg: float
    rise_azimuth_deg: float
    set_azimuth_deg: float

    @property
    def duration_s(self) -> float:
        return (self.set_utc - self.rise_utc).total_seconds()


@dataclass(frozen=True)
class TrackPoint:
    utc: datetime
    elevation_deg: float
    azimuth_deg: float
    range_km: float
    range_rate_km_s: float
    doppler_hz: float


def find_tle(text: str, name_or_number: str) -> tuple[str, str, str]:
    """Pick one satellite out of a TLE file by part of its name or by catalog number."""
    lines = [ln.rstrip() for ln in text.splitlines() if ln.strip()]
    want = name_or_number.strip().upper()
    for i, ln in enumerate(lines):
        if ln.startswith("1 ") and i + 1 < len(lines) and lines[i + 1].startswith("2 "):
            name = lines[i - 1].strip() if i > 0 and not lines[i - 1].startswith(("1 ", "2 ")) else ""
            number = ln[2:7].strip()
            if want == number or (name and want in name.upper()):
                return name, ln, lines[i + 1]
    raise ValueError(f"no satellite matching {name_or_number!r} in the TLE text")


def _load(name: str, line1: str, line2: str):
    from skyfield.api import EarthSatellite, load
    ts = load.timescale(builtin=True)      # built-in time tables, no download
    return ts, EarthSatellite(line1, line2, name, ts)


def tle_epoch_utc(line1: str, line2: str) -> datetime:
    ts, sat = _load("", line1, line2)
    return sat.epoch.utc_datetime()


def mean_altitude_km(line2: str) -> float:
    """Height of a circular orbit with the TLE's period. Field 8 of line 2 is orbits per day."""
    import math
    revs_per_day = float(line2[52:63])
    period_s = 86400.0 / revs_per_day
    a = (398_600.4418 * (period_s / (2.0 * math.pi)) ** 2) ** (1.0 / 3.0)
    return a - 6371.0


def next_passes(name: str, line1: str, line2: str, lat_deg: float, lon_deg: float, height_m: float,
                start_utc: datetime, hours: float = 48.0, min_elevation_deg: float = 10.0) -> list[Pass]:
    """Passes that rise above min_elevation_deg, in time order."""
    from skyfield.api import wgs84
    ts, sat = _load(name, line1, line2)
    site = wgs84.latlon(lat_deg, lon_deg, elevation_m=height_m)
    if start_utc.tzinfo is None:
        start_utc = start_utc.replace(tzinfo=timezone.utc)
    t0, t1 = ts.from_datetime(start_utc), ts.from_datetime(start_utc + timedelta(hours=hours))
    times, events = sat.find_events(site, t0, t1, altitude_degrees=min_elevation_deg)
    diff = sat - site
    out, rise, peak = [], None, None
    for t, e in zip(times, events):
        if e == 0:
            rise, peak = t, None
        elif e == 1 and rise is not None:
            peak = t
        elif e == 2 and rise is not None and peak is not None:
            el, _, _ = diff.at(peak).altaz()
            _, az_r, _ = diff.at(rise).altaz()
            _, az_s, _ = diff.at(t).altaz()
            out.append(Pass(rise.utc_datetime(), peak.utc_datetime(), t.utc_datetime(),
                            float(el.degrees), float(az_r.degrees), float(az_s.degrees)))
            rise = peak = None
    return out


def track(name: str, line1: str, line2: str, lat_deg: float, lon_deg: float, height_m: float,
          start_utc: datetime, end_utc: datetime, freq_hz: float, step_s: float = 10.0) -> list[TrackPoint]:
    """Where to point and where to tune, every step_s seconds between two times."""
    from skyfield.api import wgs84
    ts, sat = _load(name, line1, line2)
    site = wgs84.latlon(lat_deg, lon_deg, elevation_m=height_m)
    diff = sat - site
    out = []
    t = start_utc
    while t <= end_utc:
        pos = diff.at(ts.from_datetime(t))
        el, az, dist, _, _, rate = pos.frame_latlon_and_rates(site)
        rr = float(rate.km_per_s)
        out.append(TrackPoint(t, float(el.degrees), float(az.degrees), float(dist.km), rr,
                              -rr / SPEED_OF_LIGHT_KM_S * freq_hz))
        t = t + timedelta(seconds=step_s)
    return out
