#!/usr/bin/env python3
"""Print a design sheet, the numbers that follow from it, and the design review checks.

    python3 tools/check_sheet.py designs/my_fixed_wing.json
    python3 tools/check_sheet.py designs/my_hybrid.json --markdown > my_hybrid.md
    python3 tools/check_sheet.py faulted_sheet.json --stated-only

Exit code 0 if no check fails, 1 if one does, 2 if the sheet still has empty fields.
"""

import argparse
import sys

from _common import CODE  # noqa: F401
from sizing import sheet


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("sheet_json")
    parser.add_argument("--stated-only", action="store_true",
                        help="print only what the author wrote. Used for the fault hunt")
    parser.add_argument("--markdown", action="store_true", help="one page: stated, worked out and checks")
    args = parser.parse_args(argv)
    design = sheet.load(args.sheet_json)
    if args.stated_only:
        print(sheet.format_stated(design))
        return 0
    try:
        results = sheet.check(design)
    except sheet.NotFilled as err:
        print("NOT READY: %s" % err)
        return 2
    if args.markdown:
        print(sheet.format_stated(design))
        print()
        print(sheet.format_derived(design))
        print()
        print("| Check | Result | Detail |")
        print("| --- | --- | --- |")
        for row in results:
            print("| %s | %s | %s |" % row)
        print()
        print("**Result: %s**" % ("PASS" if sheet.passed(results) else "FAIL"))
    else:
        print(sheet.format_derived(design))
        print()
        print(sheet.format_results(results))
    return 0 if sheet.passed(results) else 1


if __name__ == "__main__":
    sys.exit(main())
