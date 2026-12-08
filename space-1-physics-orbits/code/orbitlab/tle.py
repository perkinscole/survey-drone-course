"""Lesson 3: read a two line element set (TLE) field by field.

A TLE is a fixed-width text record from the punched card era. Every field
lives at fixed column numbers. Columns below count from 1, as the format's
documentation does.
"""
import datetime
import math

from .constants import DAY, MU_EARTH, R_EARTH, TWO_PI

# (name, line, first column, last column, meaning)
FIELDS = [
    ("line_number_1", 1, 1, 1, "always 1"),
    ("catalog_number", 1, 3, 7, "the object's number in the US satellite catalog"),
    ("classification", 1, 8, 8, "U means unclassified"),
    ("launch_year", 1, 10, 11, "last two digits of the launch year"),
    ("launch_number", 1, 12, 14, "which launch of that year"),
    ("launch_piece", 1, 15, 17, "which piece of that launch"),
    ("epoch_year", 1, 19, 20, "last two digits of the year the numbers are valid at"),
    ("epoch_day", 1, 21, 32, "day of that year with a fraction. 1.5 is noon UTC on 1 January"),
    ("mean_motion_dot", 1, 34, 43, "half the rate of change of mean motion, rev/day^2"),
    ("mean_motion_ddot", 1, 45, 52, "one sixth of the second rate of change, decimal point assumed"),
    ("bstar", 1, 54, 61, "drag term, decimal point assumed, then a power of ten"),
    ("ephemeris_type", 1, 63, 63, "0 in published sets"),
    ("element_set_number", 1, 65, 68, "counts up when a new set is issued"),
    ("checksum_1", 1, 69, 69, "last digit of the sum of the digits on the line, a minus sign counting 1"),
    ("line_number_2", 2, 1, 1, "always 2"),
    ("catalog_number_2", 2, 3, 7, "the same catalog number again"),
    ("inclination_deg", 2, 9, 16, "tilt of the orbit against the equator, degrees"),
    ("raan_deg", 2, 18, 25, "right ascension of the ascending node: which way the orbit's plane is turned, degrees"),
    ("eccentricity", 2, 27, 33, "decimal point assumed in front: 0006703 means 0.0006703"),
    ("arg_perigee_deg", 2, 35, 42, "where in the plane the lowest point lies, degrees"),
    ("mean_anomaly_deg", 2, 44, 51, "where along the orbit the satellite was at the epoch, degrees"),
    ("mean_motion_rev_per_day", 2, 53, 63, "orbits per day"),
    ("rev_number", 2, 64, 68, "orbits completed since launch, at the epoch"),
    ("checksum_2", 2, 69, 69, "checksum of line 2"),
]


def checksum(line):
    """Checksum of the first 68 characters: digits add their value, a minus sign adds 1."""
    total = 0
    for ch in line[:68]:
        if ch.isdigit():
            total += int(ch)
        elif ch == "-":
            total += 1
    return total % 10


def _assumed_decimal(text):
    """' 12345-4' means 0.12345e-4. '-11606-4' means -0.11606e-4."""
    text = text.strip()
    if not text or set(text) <= set("0+- "):
        return 0.0
    sign = -1.0 if text[0] == "-" else 1.0
    text = text.lstrip("+-")
    mantissa, exponent = text[:-2], text[-2:]
    return sign * float("0." + mantissa) * 10.0 ** int(exponent)


def split_lines(text):
    """Take TLE text with or without a name line. Returns (name, line1, line2)."""
    lines = [ln.rstrip("\r\n") for ln in text.splitlines() if ln.strip()]
    name = ""
    if len(lines) >= 3 and not lines[0].startswith("1 "):
        name = lines[0].strip()
        lines = lines[1:]
    if len(lines) < 2 or not lines[0].startswith("1 ") or not lines[1].startswith("2 "):
        raise ValueError("expected a line starting '1 ' and a line starting '2 '")
    return name, lines[0], lines[1]


def raw_fields(line1, line2):
    """Every field as the text found at its columns. Returns a list of (name, text, meaning)."""
    out = []
    for name, line, first, last, meaning in FIELDS:
        src = line1 if line == 1 else line2
        out.append((name, src[first - 1:last], meaning))
    return out


def parse(text):
    """Parse TLE text into a dict of numbers. Raises ValueError on a bad length or checksum."""
    name, l1, l2 = split_lines(text)
    for n, line in ((1, l1), (2, l2)):
        if len(line) != 69:
            raise ValueError("line %d has %d characters, expected 69" % (n, len(line)))
        if checksum(line) != int(line[68]):
            raise ValueError("line %d checksum is %s but the digits add to %d" % (n, line[68], checksum(line)))
    if l1[2:7] != l2[2:7]:
        raise ValueError("the two lines carry different catalog numbers")
    yy = int(l1[18:20])
    year = 1900 + yy if yy >= 57 else 2000 + yy
    day = float(l1[20:32])
    epoch = datetime.datetime(year, 1, 1, tzinfo=datetime.timezone.utc) + datetime.timedelta(days=day - 1.0)
    return {
        "name": name,
        "catalog_number": int(l1[2:7]),
        "classification": l1[7],
        "international_designator": l1[9:17].strip(),
        "epoch_year": year,
        "epoch_day": day,
        "epoch": epoch,
        "mean_motion_dot": float(l1[33:43]),
        "mean_motion_ddot": _assumed_decimal(l1[44:52]),
        "bstar": _assumed_decimal(l1[53:61]),
        "element_set_number": int(l1[64:68]),
        "inclination_deg": float(l2[8:16]),
        "raan_deg": float(l2[17:25]),
        "eccentricity": float("0." + l2[26:33].strip()),
        "arg_perigee_deg": float(l2[34:42]),
        "mean_anomaly_deg": float(l2[43:51]),
        "mean_motion_rev_per_day": float(l2[52:63]),
        "rev_number": int(l2[63:68]),
        "line1": l1,
        "line2": l2,
    }


def derived(elements, mu=MU_EARTH, body_radius=R_EARTH):
    """What Lesson 3's equations make of the mean motion and eccentricity.

    The altitudes are heights above the equatorial radius. They are good to a
    few kilometers: a TLE's mean motion is an averaged value made for the SGP4
    model, and the Earth is not a perfect sphere.
    """
    n = elements["mean_motion_rev_per_day"]
    period_s = DAY / n
    a = (mu * period_s ** 2 / TWO_PI ** 2) ** (1.0 / 3.0)
    e = elements["eccentricity"]
    return {
        "period_min": period_s / 60.0,
        "semi_major_axis_km": a / 1000.0,
        "perigee_altitude_km": (a * (1.0 - e) - body_radius) / 1000.0,
        "apogee_altitude_km": (a * (1.0 + e) - body_radius) / 1000.0,
        "mean_altitude_km": (a - body_radius) / 1000.0,
        "mean_speed_km_s": math.sqrt(mu / a) / 1000.0,
    }


def age_days(elements, now=None):
    """Days between the TLE's epoch and now. Predictions get worse as this grows."""
    now = now or datetime.datetime.now(datetime.timezone.utc)
    return (now - elements["epoch"]).total_seconds() / DAY
