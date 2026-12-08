"""Lesson 3: read a two line element set field by field.

Example:  python3 tools/read_tle.py data/iss_sample.tle
"""
import argparse

import _path  # noqa: F401
from orbitlab import tle


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("file", help="a text file holding one TLE, with or without a name line")
    p.add_argument("--no-fields", action="store_true", help="skip the column by column listing")
    a = p.parse_args(argv)
    text = open(a.file).read()
    name, l1, l2 = tle.split_lines(text)
    print(name or "(no name line)")
    print(l1)
    print(l2)
    if not a.no_fields:
        print()
        print("%-24s %-5s %-8s %-13s %s" % ("field", "line", "columns", "text", "meaning"))
        for (fname, text_at, meaning), (_n, ln, first, last, _m) in zip(tle.raw_fields(l1, l2), tle.FIELDS):
            print("%-24s %-5d %-8s %-13s %s" % (fname, ln, "%d-%d" % (first, last), repr(text_at), meaning))
    el = tle.parse(text)
    d = tle.derived(el)
    print()
    print("epoch               %s UTC  (%.1f days ago)" % (el["epoch"].strftime("%Y-%m-%d %H:%M:%S"), tle.age_days(el)))
    print("inclination         %.4f deg" % el["inclination_deg"])
    print("eccentricity        %.7f" % el["eccentricity"])
    print("mean motion         %.8f rev/day" % el["mean_motion_rev_per_day"])
    print("From Lesson 3's equations:")
    print("  period            %.2f min" % d["period_min"])
    print("  semi-major axis   %.1f km" % d["semi_major_axis_km"])
    print("  mean altitude     %.0f km" % d["mean_altitude_km"])
    print("  perigee, apogee   %.0f km, %.0f km above the equatorial radius" % (d["perigee_altitude_km"], d["apogee_altitude_km"]))
    print("  mean speed        %.3f km/s" % d["mean_speed_km_s"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
