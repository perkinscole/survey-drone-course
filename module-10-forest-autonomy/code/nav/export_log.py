"""Pull IMU or rangefinder rows out of an ArduPilot onboard log (.bin) into
the CSV layout this module's scripts read. Needs pymavlink, which the course
already uses.

    python3 -m nav.export_log flight.bin IMU  my_imu.csv
    python3 -m nav.export_log flight.bin RFND my_range.csv
    python3 -m nav.export_log flight.bin PRX  my_prx.csv

IMU rows keep instance 0 only. Columns are the log's own field names
(TimeUS, AccX, AccY, GyrZ and so on for IMU. TimeUS, Instance, Dist, Stat,
Orient for RFND. PRX is the proximity picture: D0 is the nearest object in
the forward sector).
"""

import csv
import sys

WANTED = {
    "IMU": ["TimeUS", "I", "GyrX", "GyrY", "GyrZ", "AccX", "AccY", "AccZ"],
    "RFND": ["TimeUS", "Instance", "Dist", "Stat", "Orient"],
    "PRX": ["TimeUS", "Layer", "He", "D0", "D45", "D90", "D135", "D180", "D225", "D270", "D315", "CDis"],
}


def export(bin_path, msg_type, csv_path):
    from pymavlink import DFReader  # imported here so the rest of the module runs without it

    if msg_type not in WANTED:
        raise ValueError(f"message type must be one of {sorted(WANTED)}")
    log = DFReader.DFReader_binary(bin_path)
    n = 0
    with open(csv_path, "w", newline="") as f:
        w = None
        while True:
            m = log.recv_match(type=msg_type)
            if m is None:
                break
            d = m.to_dict()
            if msg_type == "IMU" and int(d.get("I", 0)) != 0:
                continue
            if w is None:
                cols = [c for c in WANTED[msg_type] if c in d]
                w = csv.writer(f)
                w.writerow(cols)
            w.writerow([d[c] for c in cols])
            n += 1
    return n


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 3:
        print(__doc__)
        return 2
    n = export(*argv)
    print(f"wrote {n} {argv[1]} rows to {argv[2]}")
    if n == 0:
        print("No rows. Was logging on? LOG_DISARMED = 1 logs with the aircraft disarmed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
