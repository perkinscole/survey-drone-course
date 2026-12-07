#!/usr/bin/env python3
"""Writes the made-up probe logs in data/. They let the reports and tests run with no radio.

The numbers come from the flat ground model plus random scatter. They are
not measurements and must never be copied into your build record.
"""
import csv
import os
import random

import _path  # noqa: F401
from meshlab import linkbudget as lb
from meshlab.packets import iso_utc
from meshlab.probe import PROBE_COLUMNS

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

    # Relay test. Node B sits low behind a bank 600 m away, which costs the direct path 38 dB.
    # A 3 m mast still looks through the top of the bank (34 dB). A hover at 30 m looks over it (8 dB).
    rows, seq = [], 1
    direct = 1.0 - lb.path_loss_db(600, 915.0, 1.5, 1.5) - 38.0
    for label, relay_height, extra in (("down", None, 0.0), ("mast", 3.0, 34.0), ("up", 30.0, 8.0)):
        for i in range(15):
            got_direct = probe_rows(rng, label, 1, direct, 0, seq, t0 + 20 * seq)
            if got_direct[0]["result"] == "ack" or relay_height is None:
                rows += got_direct
            else:
                level = 1.0 - lb.path_loss_db(600, 915.0, relay_height, 1.5) - extra
                via = probe_rows(rng, label, 1, level, 1, seq, t0 + 20 * seq, relay="7e")
                # the ACK that reaches the laptop was sent by the relay a few meters away, so it is strong
                if via[0]["result"] == "ack":
                    via[0]["ack_rssi_dbm"], via[0]["ack_snr_db"] = -38, 12.0
                rows += via
            seq += 1
    write("sample_relay_probes.csv", rows)

    with open(os.path.join(DATA, "sample_photos.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["seq", "time_utc", "lat", "lon", "alt_m", "filename"])
        for i in range(1, 13):
            w.writerow([i, iso_utc(t0 + 2.3 * i), f"{42.2301234 + i * 0.0001035:.7f}", "-71.3401234", "60.00", f"IMG_{i:05d}.jpg"])


if __name__ == "__main__":
    main()
