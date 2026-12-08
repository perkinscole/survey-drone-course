"""Where you are in the capstone's five gates, and what your own ignition record supports.

    python3 tools/progression.py
"""
import argparse

import _path  # noqa: F401
from rocketlab import my_capstone, progression


def main(argv=None, flights=None):
    argparse.ArgumentParser(description=__doc__.splitlines()[0]).parse_args(argv)
    flights = my_capstone.FLIGHTS if flights is None else flights
    rows = progression.status(flights)
    for n, name, good, need, state in rows:
        print("Gate %d  %-7s %d of %d flights  %s" % (n, state.upper(), good, need, name))
    nxt = [r for r in rows if r[4] == "open"]
    print("Next: gate %d." % nxt[0][0] if nxt else "All five gates are closed.")
    pad, pad_fail, stg, stg_fail = progression.ignition_record(flights)
    for label, tried, failed in (("pad ignitions", pad, pad_fail), ("staging ignitions", stg, stg_fail)):
        p = progression.planning_reliability(tried, failed)
        if p is None:
            print("Your %s: none logged yet." % label)
        else:
            print("Your %s: %d tried, %d failed. Plan with %.3f per motor." % (label, tried, failed, p))
    return rows


if __name__ == "__main__":
    main()
