"""Print the design sheet for a clustered or staged rocket and list every check it fails.

    python3 tools/stack_sheet.py data/stacks/example-two-stage.json
    python3 tools/stack_sheet.py data/stacks/ten-a-7-3.json --no-checks
"""
import argparse

import _path  # noqa: F401
from rocketlab import stackdesign, staging


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file")
    ap.add_argument("--no-checks", action="store_true", help="print the numbers only")
    a = ap.parse_args(argv)
    r = stackdesign.evaluate(staging.load(a.file))
    print("\n".join(stackdesign.sheet(r)))
    if not a.no_checks:
        bad = stackdesign.findings(r)
        print("Checks failed: %d" % len(bad))
        for check, text in bad:
            print("  [%s] %s" % (check, text))
    return r


if __name__ == "__main__":
    main()
