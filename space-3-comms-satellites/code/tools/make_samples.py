#!/usr/bin/env python3
"""Writes the made-up probe logs in data/. They let the reports and tests run with no radio.

The numbers come from the flat ground model plus random scatter. They are
not measurements and must never be copied into your build record.
"""
import csv
import os
import random

import _path  # noqa: F401
from commslab import linkbudget as lb
from commslab.packets import iso_utc
from commslab.probe import PROBE_COLUMNS

DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
NOISE_FLOOR_DBM = -117.0
SENSITIVITY_DBM = -131.0


def probe_rows(rng, label, count, level_dbm, hops, start_seq, t0, relay=""):
    rows = []
    for i in range(count):
        level = level_dbm + rng.gauss(0, 3)
        ok = level > SENSITIVITY_DBM + rng.gauss(0, 2)
        rows.append({
            "seq": start_seq + i, "label": label, "sent_utc": iso_utc(t0 + 20 * i), "packet_id": 1000 + start_seq + i,
            "result": "ack" if ok else "timeout", "seconds": round(rng.uniform(2, 9), 1) if ok else "",
            "ack_rssi_dbm": round(level) if ok else "", "ack_snr_db": round(min(level - NOISE_FLOOR_DBM, 12.0) * 4) / 4 if ok else "",
            "ack_hops": hops if ok else "", "ack_relay_node": relay if ok else "",
        })
    return rows


def write(name, rows):
    with open(os.path.join(DATA, name), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=PROBE_COLUMNS)
        w.writeheader()
        w.writerows(rows)


def main():
    rng = random.Random(9)
    t0 = 1_804_341_600
    rows, seq = [], 1
    for d in (25, 50, 100, 200, 400, 800):
        # 1 dBm transmit power, 2.0 m and 1.3 m antennas, 8 dB of extra loss for the site
        level = 1.0 - lb.path_loss_db(d, 915.0, 2.0, 1.3) - 8.0
        rows += probe_rows(rng, str(d), 6, level, 0, seq, t0 + 300 * seq)
        seq += 6
    write("sample_range_probes.csv", rows)

    # Three node line. Node B sits low behind a wall, which costs the direct path 60 dB.
    # Node M, placed high between them, hears both.
    rows, seq = [], 1
    near = 1.0 - lb.fspl_db(4, 915.0) - 20.0
    blocked = near - 85.0
    for label, level, hops, relay in (("near", near, 0, ""), ("direct", blocked, 0, ""),
                                      ("relay", -60.0, 1, "7e"), ("mute", blocked, 0, "")):
        rows += probe_rows(rng, label, 6, level, hops, seq, t0 + 20 * seq, relay=relay)
        seq += 6
    write("sample_relay_probes.csv", rows)


if __name__ == "__main__":
    main()
