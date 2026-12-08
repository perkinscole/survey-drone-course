"""Print the design sheet for a design file and list every check it fails.

    python3 tools/design_sheet.py data/example_rocket.json
"""
import argparse

import _path  # noqa: F401
from rocketlab import design


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file")
    ap.add_argument("--no-checks", action="store_true", help="print the numbers only")
    a = ap.parse_args(argv)
    r = design.evaluate(design.load(a.file))
    print("\n".join(design.sheet(r)))
    if not a.no_checks:
        bad = design.findings(r)
        print("Checks failed: %d" % len(bad))
        for check, text in bad:
            print("  [%s] %s" % (check, text))
    return r


if __name__ == "__main__":
    main()
