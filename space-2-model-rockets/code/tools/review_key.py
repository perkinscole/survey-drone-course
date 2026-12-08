"""Print the answer key for the Build Session B design review.

    python3 tools/review_key.py --i-have-written-my-five-slips
"""
import argparse

import _path  # noqa: F401
from rocketlab import faults

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--i-have-written-my-five-slips", action="store_true", dest="ok")
    a = ap.parse_args()
    if not a.ok:
        print("Write one slip per design first: fault or no fault, the number that shows it, what would happen.")
        print("Then run this again with --i-have-written-my-five-slips")
    else:
        for n in sorted(faults.KEY):
            check, changed, result = faults.KEY[n]
            print("Design %d: %s" % (n, "no fault" if check is None else "fault, check [%s]" % check))
            print("  %s" % changed)
            print("  %s" % result)
