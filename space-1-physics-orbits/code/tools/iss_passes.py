"""Build Session B: list the passes of a satellite over your location.

Needs the sgp4 package:  pip install sgp4

Example:
  python3 tools/iss_passes.py data/iss_sample.tle --lat 42.36 --lon -71.06 --start 2008-09-20T13:00 --hours 72 --tz -4

Times print in UTC and in your local time (--tz is hours from UTC: -5 for
Eastern Standard Time, -4 for Eastern Daylight Time).
"""
import argparse
import datetime

import _path  # noqa: F401
from orbitlab import passes, tle


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("file", help="text file with one TLE")
    p.add_argument("--lat", type=float, required=True, help="degrees, north positive")
    p.add_argument("--lon", type=float, required=True, help="degrees, east positive. Massachusetts is about -71")
    p.add_argument("--height", type=float, default=0.0, help="your height above sea level, m")
    p.add_argument("--start", help="UTC start as YYYY-MM-DDTHH:MM. Default: now")
    p.add_argument("--hours", type=float, default=72.0)
    p.add_argument("--min-el", type=float, default=10.0, help="list passes that climb above this, degrees")
    p.add_argument("--tz", type=float, default=-5.0, help="local time, hours from UTC")
    p.add_argument("--all", action="store_true", help="list daytime and shadowed passes too (naked eye needs 30 s or more of lit, dark-sky time)")
    a = p.parse_args(argv)
    if not passes.have_sgp4():
        print("The sgp4 package is not installed. Run: pip install sgp4")
        return 2
    el = tle.parse(open(a.file).read())
    if a.start:
        start = datetime.datetime.strptime(a.start, "%Y-%m-%dT%H:%M").replace(tzinfo=passes.UTC)
    else:
        start = datetime.datetime.now(passes.UTC)
    age = tle.age_days(el, start)
    print("%s, TLE epoch %s UTC, %.1f days before the start of the search" % (
        el["name"] or el["catalog_number"], el["epoch"].strftime("%Y-%m-%d %H:%M"), age))
    if abs(age) > 3.0:
        print("WARNING: this TLE is more than 3 days from the search time. Expect times to be off. Get a fresh one.")
    tracker = passes.Tracker(el["line1"], el["line2"], a.lat, a.lon, a.height)
    found = passes.find_passes(tracker, start, a.hours, a.min_el)
    local = datetime.timezone(datetime.timedelta(hours=a.tz))
    shown = 0
    print("%-20s %-9s %-9s %-9s %6s  %-4s %-4s %-4s  %s" % (
        "rise (UTC)", "rise loc", "peak loc", "set loc", "max el", "from", "peak", "to", "naked eye"))
    for ps in found:
        if ps["visible_s"] < 30 and not a.all:
            continue
        shown += 1
        if ps["visible_s"] >= 30:
            vis = "%s to %s" % (ps["visible_from"].astimezone(local).strftime("%H:%M:%S"),
                                ps["visible_to"].astimezone(local).strftime("%H:%M:%S"))
            if ps["fades_in_shadow"]:
                vis += ", fades into shadow %.0f deg up in the %s" % (ps["fade_el"], passes.compass(ps["fade_az"]))
        else:
            vis = "no (daylight or in shadow)"
        print("%-20s %-9s %-9s %-9s %5.0f   %-4s %-4s %-4s  %s" % (
            ps["rise"].strftime("%Y-%m-%d %H:%M:%S"),
            ps["rise"].astimezone(local).strftime("%H:%M:%S"),
            ps["peak"].astimezone(local).strftime("%H:%M:%S"),
            ps["set"].astimezone(local).strftime("%H:%M:%S"),
            ps["max_el"], passes.compass(ps["rise_az"]), passes.compass(ps["peak_az"]), passes.compass(ps["set_az"]), vis))
    print("%d passes above %.0f degrees, %d listed" % (len(found), a.min_el, shown))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
