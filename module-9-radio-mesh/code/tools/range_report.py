#!/usr/bin/env python3
"""Range walk report (Build Session A): delivery and signal against distance.

Each probe's label is the distance in meters of the mark it was sent from.

Example:
  python3 tools/range_report.py probes.csv --h-base 2.0 --h-walker 1.3 --tx-dbm 22
"""
import argparse

import _path  # noqa: F401
from meshlab import analysis, linkbudget as lb
from meshlab.packets import read_rows


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("probes_csv")
    ap.add_argument("--freq", type=float, default=915.0)
    ap.add_argument("--tx-dbm", type=float, default=22.0, help="transmit power of the far node in dBm")
    ap.add_argument("--h-base", type=float, help="height of the node on the pole, meters")
    ap.add_argument("--h-walker", type=float, help="height of the node you carry, meters")
    args = ap.parse_args(argv)
    table = analysis.range_table(read_rows(args.probes_csv))
    if not table:
        print("no probes with a distance label found")
        return 1
    model = [args.tx_dbm - lb.path_loss_db(t["distance_m"], args.freq, args.h_base, args.h_walker) for t in table]
    print(analysis.format_range_report(table, model))
    print("model_dbm is the best case from Lesson 1 with 0 dBi antennas. The gap to mean_rssi_dbm is what the site costs you.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
