"""Build Session B: make a training mission sheet with four planted errors.

  python3 tools/mission_sheet.py make            writes mission-sheet.md and a sealed answer file
  python3 tools/mission_sheet.py make --seed 7   the same sheet every time
  python3 tools/mission_sheet.py reveal          prints what was planted and the correct values
"""
import argparse
import os
import random

import _path  # noqa: F401
from orbitlab import sheet

SEALED = "mission-sheet.sealed"


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("command", choices=["make", "reveal"])
    p.add_argument("--seed", type=int, help="pick the sheet. Left out, one is chosen at random")
    p.add_argument("--dir", default=".", help="folder to write to or read from")
    a = p.parse_args(argv)
    md = os.path.join(a.dir, "mission-sheet.md")
    sealed = os.path.join(a.dir, SEALED)
    if a.command == "make":
        seed = a.seed if a.seed is not None else random.randrange(1000, 9999)
        result = sheet.make_sheet(seed)
        with open(md, "w") as f:
            f.write(sheet.to_markdown(result["sheet"], seed))
        with open(sealed, "w") as f:
            f.write(sheet.seal(result) + "\n")
        print("wrote %s (sheet %d) and %s. Do not open the sealed file." % (md, seed, sealed))
        return 0
    key = sheet.unseal(open(sealed).read())
    labels = {c: label for c, label, _u, _p in sheet.CELLS}
    print("Sheet %s. Planted:" % key["seed"])
    for item in key["planted"]:
        print()
        print("%s" % item["fault"])
        print("  %s" % sheet.FAULTS[item["fault"]])
        for cell in item["cells"]:
            print("  wrong cell: %s. Correct value: %s" % (labels[cell], key["correct"][cell]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
