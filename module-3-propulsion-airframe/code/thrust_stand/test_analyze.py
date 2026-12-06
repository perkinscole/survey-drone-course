"""Tests for the thrust stand code. No hardware needed.

Run from this folder:  python3 -m unittest -v

The HX711 test uses a fake chip that behaves like the real one on the two
signal pins. The analyzer test uses the SYNTHETIC sample files.
"""

import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "pico"))

import analyze  # noqa: E402
import scale_math  # noqa: E402
from hx711 import HX711, twos_complement_24  # noqa: E402

STREAM = os.path.join(HERE, "sample_stream_SYNTHETIC.csv")
METER = os.path.join(HERE, "sample_meter_SYNTHETIC.csv")


class FakeChip:
    """Stands in for an HX711. Shifts out a 24-bit value, most significant bit first."""

    def __init__(self, value):
        self.bits = [(value >> i) & 1 for i in range(23, -1, -1)]
        self.pulses = 0
        self.data_level = 0  # low means ready

    def rising_edge(self):
        self.pulses += 1
        if self.pulses <= 24:
            self.data_level = self.bits[self.pulses - 1]
        else:
            self.data_level = 1  # after the 25th pulse the line goes high until the next reading


class FakeData:
    def __init__(self, chip):
        self.chip = chip

    def value(self):
        return self.chip.data_level


class FakeClock:
    def __init__(self, chip):
        self.chip = chip
        self.level = 0

    def value(self, level):
        if level == 1 and self.level == 0:
            self.chip.rising_edge()
        self.level = level


class HX711Test(unittest.TestCase):
    def read(self, raw24):
        chip = FakeChip(raw24)
        value = HX711(FakeData(chip), FakeClock(chip)).read_raw()
        return value, chip.pulses

    def test_positive_reading_and_25_pulses(self):
        value, pulses = self.read(0x0149A5)
        self.assertEqual(value, 0x0149A5)
        self.assertEqual(pulses, 25)

    def test_negative_reading(self):
        value, _ = self.read(0xFFFFFE)
        self.assertEqual(value, -2)

    def test_twos_complement_limits(self):
        self.assertEqual(twos_complement_24(0x7FFFFF), 8388607)
        self.assertEqual(twos_complement_24(0x800000), -8388608)

    def test_silent_chip_raises(self):
        chip = FakeChip(0)
        chip.data_level = 1  # never ready
        with self.assertRaises(OSError):
            HX711(FakeData(chip), FakeClock(chip)).read_raw(timeout_ms=5)


class ScaleMathTest(unittest.TestCase):
    def test_calibration_round_trip(self):
        cpg = scale_math.counts_per_gram(raw_loaded=189213, raw_empty=84213, known_grams=500)
        self.assertEqual(cpg, 210.0)
        self.assertAlmostEqual(scale_math.to_grams(84213 + 210 * 730, 84213, cpg), 730.0)

    def test_load_cell_wired_backwards_still_calibrates(self):
        cpg = scale_math.counts_per_gram(raw_loaded=-20000, raw_empty=1000, known_grams=100)
        self.assertLess(cpg, 0)
        self.assertAlmostEqual(scale_math.to_grams(-41000, 1000, cpg), 200.0)

    def test_bad_calibration_is_refused(self):
        with self.assertRaises(ValueError):
            scale_math.counts_per_gram(5, 5, 500)
        with self.assertRaises(ValueError):
            scale_math.counts_per_gram(5, 0, 0)

    def test_parse_command(self):
        self.assertEqual(scale_math.parse_command("tare\r\n"), ("tare", None))
        self.assertEqual(scale_math.parse_command("cal 500"), ("cal", 500.0))
        self.assertEqual(scale_math.parse_command("MARK 30"), ("mark", 30.0))
        self.assertEqual(scale_math.parse_command("cal lots"), (None, None))
        self.assertEqual(scale_math.parse_command(""), (None, None))


class AnalyzeTest(unittest.TestCase):
    def setUp(self):
        self.table = analyze.build_table(analyze.read_stream(STREAM), analyze.read_meter(METER))

    def test_steady_thrust_ignores_spin_up_and_idle(self):
        samples = [0, 0, 1, 120, 300, 498, 502, 500, 499, 501, 310, 100, 0, 0]
        self.assertEqual(analyze.steady_thrust(samples), 500)

    def test_table_has_nine_steps_in_order(self):
        throttles = [r["throttle_pct"] for r in self.table]
        self.assertEqual(throttles, [10, 20, 30, 40, 50, 60, 70, 85, 100])

    def test_thrust_rises_and_efficiency_falls(self):
        thrusts = [r["thrust_g"] for r in self.table]
        self.assertEqual(thrusts, sorted(thrusts))
        self.assertGreater(self.table[2]["g_per_w"], self.table[-1]["g_per_w"])

    def test_idle_power_is_subtracted(self):
        for row in self.table:
            self.assertLess(row["motor_watts"], row["watts"])
            self.assertAlmostEqual(row["watts"], row["volts"] * row["amps"])

    def test_interpolate(self):
        table = [{"a": 0.0, "b": 0.0}, {"a": 10.0, "b": 100.0}]
        self.assertEqual(analyze.interpolate(table, "a", 2.5, "b"), 25.0)
        with self.assertRaises(ValueError):
            analyze.interpolate(table, "a", 11, "b")

    def test_hover_point_is_inside_the_table(self):
        hover = analyze.hover_point(self.table, 1847)
        self.assertEqual(hover["thrust_g"], 461.75)
        self.assertTrue(60 < hover["throttle_pct"] < 70)
        self.assertTrue(5 < hover["g_per_w"] < 10)

    def test_thrust_to_weight(self):
        table = [{"thrust_g": 500.0}, {"thrust_g": 1000.0}]
        self.assertEqual(analyze.thrust_to_weight(table, 2000), 2.0)

    def test_mission_verdict(self):
        """Passes on the starter code, and checks your version once you write it."""
        try:
            verdict = analyze.mission_verdict(self.table, 1847)
        except NotImplementedError:
            return  # TODO(learner) not done yet
        self.assertIs(verdict["thrust_to_weight_ok"], True)   # the synthetic motor gives about 2.4 to 1
        self.assertIn("hover_throttle_ok", verdict)

    def test_cli_runs_on_sample(self):
        self.assertEqual(analyze.main(["table", "--stream", STREAM, "--meter", METER, "--takeoff-g", "1847"]), 0)


if __name__ == "__main__":
    unittest.main()
