"""Build Session B: when does a satellite pass over you, and can you see it?

The orbit itself comes from the sgp4 package, the standard model that TLEs are
made for (pip install sgp4). Everything after that is in this file: turning
the Earth under the orbit, your place on the Earth, the direction from you to
the satellite, and where the Sun is.

Accuracy: the angles agree with the Skyfield library to better than 0.05
degrees (see code/README.md). The Sun's position is a short formula good to
about 0.01 degrees, which is far more than a pass prediction needs.
"""
import datetime
import math

from .constants import AU, R_EARTH

WGS84_F = 1.0 / 298.257223563     # how much the Earth is flattened at the poles
UTC = datetime.timezone.utc


def have_sgp4():
    try:
        import sgp4.api  # noqa: F401
        return True
    except ImportError:
        return False


def julian_date(when):
    """Julian date (days, with fraction) of a timezone-aware datetime."""
    when = when.astimezone(UTC)
    y, m = when.year, when.month
    d = when.day + (when.hour + (when.minute + (when.second + when.microsecond / 1e6) / 60.0) / 60.0) / 24.0
    if m <= 2:
        y, m = y - 1, m + 12
    a = y // 100
    b = 2 - a + a // 4
    return math.floor(365.25 * (y + 4716)) + math.floor(30.6001 * (m + 1)) + d + b - 1524.5


def gmst_rad(jd):
    """Greenwich mean sidereal time: the angle the Earth has turned against the stars."""
    t = (jd - 2451545.0) / 36525.0
    seconds = 67310.54841 + (876600.0 * 3600.0 + 8640184.812866) * t + 0.093104 * t * t - 6.2e-6 * t ** 3
    return math.radians((seconds % 86400.0) / 240.0)


def inertial_to_earth_fixed(r, jd):
    """Turn a position in the frame sgp4 uses (TEME) into one fixed to the turning Earth."""
    g = gmst_rad(jd)
    c, s = math.cos(g), math.sin(g)
    return (c * r[0] + s * r[1], -s * r[0] + c * r[1], r[2])


def observer_position(lat_deg, lon_deg, height_m=0.0):
    """Your position in the Earth-fixed frame, in meters, on the WGS84 ellipsoid."""
    lat, lon = math.radians(lat_deg), math.radians(lon_deg)
    e2 = WGS84_F * (2.0 - WGS84_F)
    n = R_EARTH / math.sqrt(1.0 - e2 * math.sin(lat) ** 2)
    return ((n + height_m) * math.cos(lat) * math.cos(lon),
            (n + height_m) * math.cos(lat) * math.sin(lon),
            (n * (1.0 - e2) + height_m) * math.sin(lat))


def look_angles(target, observer, lat_deg, lon_deg):
    """Direction from observer to target, both Earth-fixed in meters.

    Returns (azimuth in degrees clockwise from north, elevation in degrees above
    the horizon, distance in meters).
    """
    lat, lon = math.radians(lat_deg), math.radians(lon_deg)
    dx, dy, dz = (target[i] - observer[i] for i in range(3))
    east = -math.sin(lon) * dx + math.cos(lon) * dy
    north = -math.sin(lat) * math.cos(lon) * dx - math.sin(lat) * math.sin(lon) * dy + math.cos(lat) * dz
    up = math.cos(lat) * math.cos(lon) * dx + math.cos(lat) * math.sin(lon) * dy + math.sin(lat) * dz
    dist = math.sqrt(dx * dx + dy * dy + dz * dz)
    return math.degrees(math.atan2(east, north)) % 360.0, math.degrees(math.asin(up / dist)), dist


def sun_position(jd):
    """The Sun's position from the Earth's center, meters, in the same inertial frame.

    The low precision formula printed in the Astronomical Almanac.
    """
    n = jd - 2451545.0
    mean_long = math.radians((280.460 + 0.9856474 * n) % 360.0)
    g = math.radians((357.528 + 0.9856003 * n) % 360.0)
    lam = mean_long + math.radians(1.915) * math.sin(g) + math.radians(0.020) * math.sin(2.0 * g)
    eps = math.radians(23.439 - 0.0000004 * n)
    dist = (1.00014 - 0.01671 * math.cos(g) - 0.00014 * math.cos(2.0 * g)) * AU
    return (dist * math.cos(lam), dist * math.cos(eps) * math.sin(lam), dist * math.sin(eps) * math.sin(lam))


def sun_declination_deg(jd):
    x, y, z = sun_position(jd)
    return math.degrees(math.asin(z / math.sqrt(x * x + y * y + z * z)))


def in_sunlight(sat_inertial, sun_inertial):
    """True if the satellite is outside the Earth's shadow (taken as a cylinder)."""
    sd = math.sqrt(sum(c * c for c in sun_inertial))
    s_hat = tuple(c / sd for c in sun_inertial)
    along = sum(a * b for a, b in zip(sat_inertial, s_hat))
    if along > 0.0:
        return True
    perp2 = sum(c * c for c in sat_inertial) - along * along
    return perp2 > R_EARTH * R_EARTH


class Tracker:
    """One satellite seen from one place."""

    def __init__(self, line1, line2, lat_deg, lon_deg, height_m=0.0):
        from sgp4.api import Satrec
        self.sat = Satrec.twoline2rv(line1, line2)
        self.lat, self.lon = lat_deg, lon_deg
        self.obs = observer_position(lat_deg, lon_deg, height_m)

    def at(self, when):
        """Returns a dict for a timezone-aware datetime: az, el, range_km, sunlit, sun_el."""
        jd = julian_date(when)
        whole = math.floor(jd)
        err, r_km, _v = self.sat.sgp4(whole, jd - whole)
        if err != 0:
            raise ValueError("sgp4 could not compute this time (error code %d). Is the TLE very old?" % err)
        r = tuple(c * 1000.0 for c in r_km)
        az, el, dist = look_angles(inertial_to_earth_fixed(r, jd), self.obs, self.lat, self.lon)
        sun = sun_position(jd)
        _saz, sun_el, _sd = look_angles(inertial_to_earth_fixed(sun, jd), self.obs, self.lat, self.lon)
        return {"az": az, "el": el, "range_km": dist / 1000.0, "sunlit": in_sunlight(r, sun), "sun_el": sun_el}


def _refine(tracker, t_low, t_high, above_at_high):
    """Find the horizon crossing between two times, to about a tenth of a second."""
    for _ in range(12):
        mid = t_low + (t_high - t_low) / 2
        if (tracker.at(mid)["el"] > 0.0) == above_at_high:
            t_high = mid
        else:
            t_low = mid
    return t_low + (t_high - t_low) / 2


def find_passes(tracker, start, hours, min_el=10.0, step_s=20.0, sun_below=-6.0):
    """List every pass that climbs above min_el degrees in the hours after start.

    Each pass is a dict: rise, peak, set (datetimes, UTC), max_el, rise_az,
    peak_az, set_az, and visible_s: the seconds during which the satellite was
    more than 10 degrees up, lit by the Sun, while the Sun was more than 6
    degrees below your horizon. A pass you can see has visible_s above zero,
    and then also visible_from, visible_to, and fades_in_shadow (True if it
    goes dark in mid sky by entering the Earth's shadow, at fade_el, fade_az).
    """
    passes = []
    step = datetime.timedelta(seconds=step_s)
    t = start.astimezone(UTC)
    end = t + datetime.timedelta(hours=hours)
    prev_t, prev = t, tracker.at(t)
    current = None
    while t < end or current is not None:
        t = t + step
        now = tracker.at(t)
        if current is None and prev["el"] <= 0.0 < now["el"]:
            rise = _refine(tracker, prev_t, t, True)
            current = {"rise": rise, "rise_az": tracker.at(rise)["az"], "max_el": -90.0, "visible_s": 0.0}
        if current is not None:
            if now["el"] > current["max_el"]:
                current["max_el"], current["peak"], current["peak_az"] = now["el"], t, now["az"]
            if now["el"] <= 0.0:
                current["set"] = _refine(tracker, prev_t, t, False)
                current["set_az"] = tracker.at(current["set"])["az"]
                current = _polish_peak(tracker, current, sun_below)
                if current["max_el"] >= min_el:
                    passes.append(current)
                current = None
        prev_t, prev = t, now
        if t > end + datetime.timedelta(hours=1):
            break
    return passes


def _polish_peak(tracker, p, sun_below=-6.0):
    """Go through the pass in 1 second steps: find the true peak and the seconds you can see it."""
    best_t, best = p["peak"], tracker.at(p["peak"])
    seconds = int((p["set"] - p["rise"]).total_seconds())
    last_visible = None
    for i in range(seconds + 1):
        t = p["rise"] + datetime.timedelta(seconds=i)
        s = tracker.at(t)
        if s["el"] > best["el"]:
            best_t, best = t, s
        if s["el"] > 10.0 and s["sunlit"] and s["sun_el"] < sun_below:
            p["visible_s"] += 1.0
            p.setdefault("visible_from", t)
            p["visible_to"] = t
            last_visible = s
    p["peak"], p["max_el"], p["peak_az"] = best_t, best["el"], best["az"]
    p["fades_in_shadow"] = False
    if last_visible is not None:
        after = tracker.at(p["visible_to"] + datetime.timedelta(seconds=2))
        p["fades_in_shadow"] = after["el"] > 10.0 and not after["sunlit"]
        p["fade_el"], p["fade_az"] = last_visible["el"], last_visible["az"]
    return p


COMPASS = ["N", "NNE", "NE", "ENE", "E", "ESE", "SE", "SSE", "S", "SSW", "SW", "WSW", "W", "WNW", "NW", "NNW"]


def compass(az_deg):
    """Compass letters for an azimuth: 0 is N, 90 is E."""
    return COMPASS[int((az_deg % 360.0) / 22.5 + 0.5) % 16]
