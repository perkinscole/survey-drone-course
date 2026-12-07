"""Write a tiny ArduPilot DataFlash (.bin) log for tests: one FMT record for
FMT itself, one per message type, then the data rows."""

import struct

HEAD = b"\xa3\x95"
CODES = {"Q": "Q", "B": "B", "f": "f"}


def _fmt(msg_id, name, fmt, cols):
    length = 3 + struct.calcsize("<" + "".join(CODES[c] for c in fmt))
    return HEAD + bytes([0x80]) + struct.pack("<BB4s16s64s", msg_id, length, name.encode(),
                                              fmt.encode(), ",".join(cols).encode())


def write_log(path, imu_rows, rfnd_rows, prx_rows=()):
    with open(path, "wb") as f:
        f.write(HEAD + bytes([0x80]) + struct.pack("<BB4s16s64s", 0x80, 89, b"FMT", b"BBnNZ",
                                                   b"Type,Length,Name,Format,Columns"))
        f.write(_fmt(10, "IMU", "QBffffff", ["TimeUS", "I", "GyrX", "GyrY", "GyrZ", "AccX", "AccY", "AccZ"]))
        f.write(_fmt(11, "RFND", "QBfBB", ["TimeUS", "Instance", "Dist", "Stat", "Orient"]))
        f.write(_fmt(12, "PRX", "QBBfffffffff", ["TimeUS", "Layer", "He", "D0", "D45", "D90", "D135", "D180",
                                                 "D225", "D270", "D315", "CDis"]))
        for r in imu_rows:
            f.write(HEAD + bytes([10]) + struct.pack("<QBffffff", *r))
        for r in rfnd_rows:
            f.write(HEAD + bytes([11]) + struct.pack("<QBfBB", *r))
        for r in prx_rows:
            f.write(HEAD + bytes([12]) + struct.pack("<QBBfffffffff", *r))
