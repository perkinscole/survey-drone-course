"""Tests for log_summary.py. Run: python3 -m unittest -v (in this folder).

There is no real flight log in this repository. These tests use:
  1. plain dicts, to test the summary and check logic, and
  2. a synthetic .bin file written here byte by byte in the dataflash format,
     read back through pymavlink, to test the reader. Skipped without pymavlink.
The message format strings are copied from the ArduPilot source (LogStructure.h
files and ArduCopter/Log.cpp, master branch, read 2026-12-06).
"""
import os
import struct
import tempfile
import unittest

import log_summary as ls

FORMATS = {  # name: (id, dataflash format, labels)
    "VIBE": (130, "QBfffI", "TimeUS,IMU,VibeX,VibeY,VibeZ,Clip"),
    "BAT": (131, "QBfffffcfBBB",
            "TimeUS,Inst,Volt,VoltR,Curr,CurrTot,EnrgTot,Temp,Res,RemPct,H,SH"),
    "CTUN": (132, "Qffffffffffff",
             "TimeUS,ThI,ABst,ThO,ThH,DAlt,Alt,BAlt,DSAlt,SAlt,TAlt,DCRt,CRt"),
    "GPS": (133, "QBBIHBcLLeffffB",
            "TimeUS,I,Status,GMS,GWk,NSats,HDop,Lat,Lng,Alt,Spd,GCrs,VZ,Yaw,U"),
    "POWR": (134, "QffHHB", "TimeUS,Vcc,VServo,Flags,AccFlags,Safety"),
}
DF_TO_STRUCT = {"Q": "Q", "B": "B", "f": "f", "I": "I", "c": "h", "H": "H",
                "L": "i", "e": "i"}
HEAD = b"\xa3\x95"


def _pack(name, values):
    mid, fmt, _ = FORMATS[name]
    return HEAD + bytes([mid]) + struct.pack("<" + "".join(DF_TO_STRUCT[c] for c in fmt), *values)


def _fmt_record(mid, name, fmt, labels):
    if name == "FMT":
        length = 89  # fixed size of the FMT record itself
    else:
        length = 3 + struct.calcsize("<" + "".join(DF_TO_STRUCT[c] for c in fmt))
    return HEAD + bytes([128]) + struct.pack(
        "<BB4s16s64s", mid, length, name.encode(), fmt.encode(), labels.encode())


def synthetic_messages():
    """A made-up 60 second flight: 10 s on the ground, 40 s hover at 2 m, 10 s down."""
    msgs = {k: [] for k in FORMATS}
    for i in range(61):
        t = i * 1_000_000
        flying = 10 <= i <= 50
        alt = 2.0 if flying else 0.0
        tho = 0.42 if flying else 0.0
        msgs["CTUN"].append(dict(TimeUS=t, ThI=tho, ABst=0.0, ThO=tho, ThH=0.42, DAlt=alt,
                                 Alt=alt, BAlt=alt, DSAlt=0.0, SAlt=0.0, TAlt=0.0,
                                 DCRt=0.0, CRt=0.0))
        msgs["VIBE"].append(dict(TimeUS=t, IMU=0, VibeX=8.0 if flying else 0.5,
                                 VibeY=9.0 if flying else 0.5,
                                 VibeZ=14.0 if flying else 0.5, Clip=0))
        msgs["BAT"].append(dict(TimeUS=t, Inst=0, Volt=15.6 if flying else 16.6,
                                VoltR=16.5, Curr=15.0 if flying else 0.5,
                                CurrTot=max(0, min(i, 50) - 10) * 15.0 / 3.6,
                                EnrgTot=0.0, Temp=0.0, Res=0.02, RemPct=90, H=1, SH=0))
        msgs["GPS"].append(dict(TimeUS=t, I=0, Status=3, GMS=0, GWk=2400, NSats=17,
                                HDop=0.8, Lat=42.2, Lng=-71.4, Alt=60.0, Spd=0.0,
                                GCrs=0.0, VZ=0.0, Yaw=0.0, U=1))
        msgs["POWR"].append(dict(TimeUS=t, Vcc=5.05 if flying else 5.10, VServo=0.0,
                                 Flags=0, AccFlags=0, Safety=1))
    return msgs


def write_bin(path, msgs):
    scale = {"c": 100.0, "e": 100.0, "L": 1e7}
    with open(path, "wb") as f:
        f.write(_fmt_record(128, "FMT", "BBnNZ", "Type,Length,Name,Format,Columns"))
        for name, (mid, fmt, labels) in FORMATS.items():
            f.write(_fmt_record(mid, name, fmt, labels))
        for i in range(len(msgs["CTUN"])):
            for name, (mid, fmt, labels) in FORMATS.items():
                row = msgs[name][i]
                vals = []
                for c, label in zip(fmt, labels.split(",")):
                    v = row[label]
                    if c in scale:
                        v = int(round(v * scale[c]))
                    elif c != "f":
                        v = int(v)
                    vals.append(v)
                f.write(_pack(name, vals))


class TestSummaryLogic(unittest.TestCase):
    def setUp(self):
        self.msgs = synthetic_messages()
        self.s = ls.summarize(self.msgs)

    def test_flight_window(self):
        self.assertTrue(self.s["airborne"])
        self.assertAlmostEqual(self.s["flight_time_s"], 40.0)
        self.assertAlmostEqual(self.s["max_alt_m"], 2.0)

    def test_numbers(self):
        self.assertAlmostEqual(self.s["hover_throttle_median"], 0.42)
        self.assertAlmostEqual(self.s["VibeZ_max"], 14.0)
        self.assertEqual(self.s["clip_total"], 0)
        self.assertAlmostEqual(self.s["volt_start"], 16.6)
        self.assertAlmostEqual(self.s["volt_min"], 15.6)
        self.assertAlmostEqual(self.s["volt_sag"], 1.0)
        self.assertAlmostEqual(self.s["curr_mean_a"], 15.0)
        self.assertAlmostEqual(self.s["used_mah"], 40 * 15.0 / 3.6)
        self.assertEqual(self.s["nsats_min"], 17)
        self.assertAlmostEqual(self.s["vcc_swing"], 0.05, places=3)

    def test_all_ok(self):
        verdicts = {name: v for name, v, _ in ls.check(self.s)}
        self.assertTrue(all(v == "OK" for v in verdicts.values()), verdicts)

    def test_bad_flight_flags(self):
        for r in self.msgs["VIBE"]:
            if r["VibeZ"] > 1:
                r["VibeZ"] = 65.0
            r["Clip"] = 12
        for r in self.msgs["CTUN"]:
            if r["ThO"] > 0:
                r["ThO"] = 0.62
        for r in self.msgs["BAT"]:
            if r["Curr"] > 1:
                r["Volt"] = 13.8
        self.msgs["GPS"][30]["NSats"] = 9
        self.msgs["GPS"][30]["HDop"] = 2.4
        self.msgs["POWR"][30]["Vcc"] = 4.7
        v = {name: verdict for name, verdict, _ in ls.check(ls.summarize(self.msgs))}
        self.assertEqual(v["vibration"], "STOP")
        self.assertEqual(v["clipping"], "STOP")
        self.assertEqual(v["hover throttle"], "LOOK")
        self.assertEqual(v["battery minimum"], "STOP")
        self.assertEqual(v["GPS satellites"], "LOOK")
        self.assertEqual(v["GPS HDop"], "STOP")
        self.assertEqual(v["board voltage"], "LOOK")

    def test_ground_run_log(self):
        for r in self.msgs["CTUN"]:
            r["Alt"] = 0.0
            r["ThO"] = 0.0
        s = ls.summarize(self.msgs)
        self.assertFalse(s["airborne"])
        self.assertIsNone(s["hover_throttle_median"])
        self.assertIn("No airborne segment", ls.format_report(s, ls.check(s)))

    def test_empty_log(self):
        s = ls.summarize({})
        self.assertFalse(s["airborne"])
        self.assertEqual(ls.check(s)[0][1], "LOOK")

    def test_mr7_check(self):
        try:
            verdict, _ = ls.check_mr7({"used_mah": 3000.0}, 5000.0)
        except NotImplementedError:
            self.skipTest("check_mr7 is still TODO(learner)")
        self.assertEqual(verdict, "OK")       # 40% left
        verdict, _ = ls.check_mr7({"used_mah": 3800.0}, 5000.0)
        self.assertEqual(verdict, "STOP")     # 24% left


class TestSyntheticBin(unittest.TestCase):
    def test_read_synthetic_bin_with_pymavlink(self):
        try:
            import pymavlink  # noqa: F401
        except ImportError:
            self.skipTest("pymavlink not installed")
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "synthetic.bin")
            write_bin(path, synthetic_messages())
            msgs = ls.read_bin(path)
            self.assertEqual(len(msgs["CTUN"]), 61)
            s = ls.summarize(msgs)
            self.assertAlmostEqual(s["flight_time_s"], 40.0)
            self.assertAlmostEqual(s["hover_throttle_median"], 0.42, places=3)
            self.assertAlmostEqual(s["VibeZ_max"], 14.0, places=3)
            self.assertAlmostEqual(s["volt_min"], 15.6, places=3)
            self.assertAlmostEqual(s["hdop_max"], 0.8, places=3)
            self.assertEqual(s["nsats_min"], 17)
            self.assertEqual(ls.main([path]), 0)


if __name__ == "__main__":
    unittest.main()
