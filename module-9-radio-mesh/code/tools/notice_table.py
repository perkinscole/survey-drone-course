#!/usr/bin/env python3
"""List the photo notices in a mesh_logger CSV (Lesson 4 and Build Session B).

Example:
  python3 tools/notice_table.py heard.csv
"""
import argparse

import _path  # noqa: F401
from meshlab.notify import decode_photo
from meshlab.packets import read_rows


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("heard_csv")
    args = ap.parse_args(argv)
    found = 0
    print("time_utc              from_id     seq  lat        lon         alt_m  rssi  snr  hops")
    for row in read_rows(args.heard_csv):
        n = decode_photo(row.get("text", ""))
        if n is None:
            continue
        found += 1
        print(f"{row['time_utc']}  {row['from_id']:<10}  {n['seq']:>3}  {n['lat']:.5f}  {n['lon']:.5f}  {n['alt_m']:>5.0f}  "
              f"{row['rx_rssi_dbm']:>4}  {row['rx_snr_db']:>4}  {row['hops']}")
    print(f"{found} photo notices")
    return 0 if found else 1


if __name__ == "__main__":
    raise SystemExit(main())
