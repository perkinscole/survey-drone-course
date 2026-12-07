#!/usr/bin/env python3
"""Relay test report (Build Session B): one probe CSV, grouped by label.

Run the probes with --label down, --label mast and --label up, all into the
same probes.csv, then:

  python3 tools/relay_compare.py probes.csv
"""
import argparse
from collections import defaultdict

import _path  # noqa: F401
from meshlab import analysis
from meshlab.packets import read_rows


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("probes_csv")
    args = ap.parse_args(argv)
    groups = defaultdict(list)
    for row in read_rows(args.probes_csv):
        groups[row.get("label", "")].append(row)
    if not groups:
        print("no probes found")
        return 1
    print(analysis.compare(dict(groups)))
    print("direct: the ACK reached you with no relay. relayed: it was repeated at least once on the way back.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
