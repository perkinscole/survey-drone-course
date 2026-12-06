"""Tests for study_summary.py. Run: python3 -m unittest -v (in this folder)."""
import os
import tempfile
import unittest

import study_summary as ss

HERE = os.path.dirname(os.path.abspath(__file__))
EXAMPLE = os.path.join(HERE, "example_study_synthetic.csv")


class TestSummary(unittest.TestCase):
    def test_known_numbers(self):
        groups = {"a": [1.0, 2.0, 3.0], "b": [10.0, 14.0]}
        s = ss.summarize(groups)
        self.assertEqual(s[0]["n"], 3)
        self.assertAlmostEqual(s[0]["mean"], 2.0)
        self.assertAlmostEqual(s[0]["range"], 2.0)
        self.assertAlmostEqual(s[1]["mean"], 12.0)
        self.assertAlmostEqual(s[1]["min"], 10.0)
        self.assertAlmostEqual(s[1]["max"], 14.0)

    def test_overlap(self):
        a = {"min": 1, "max": 5}
        b = {"min": 5, "max": 9}
        c = {"min": 6, "max": 9}
        self.assertTrue(ss.ranges_overlap(a, b))
        self.assertFalse(ss.ranges_overlap(a, c))

    def test_example_file(self):
        rows = ss.load_rows(EXAMPLE)
        self.assertEqual(len(rows), 16)
        groups = ss.group_values(rows)
        self.assertEqual(list(groups.keys()), ["ratchet crimp tool", "pliers"])
        s = ss.summarize(groups)
        self.assertEqual([x["n"] for x in s], [8, 8])
        self.assertAlmostEqual(s[0]["mean"], 60.9, places=1)
        self.assertAlmostEqual(s[1]["mean"], 45.675, places=2)
        self.assertTrue(ss.ranges_overlap(s[0], s[1]))  # 57.3..64.0 and 29.7..58.9
        self.assertTrue(ss.is_synthetic(EXAMPLE))

    def test_custom_derive(self):
        rows = [{"sample_id": "1", "group": "g", "value": "10", "mass_g": "4"}]
        groups = ss.group_values(rows, lambda r: float(r["value"]) / float(r["mass_g"]))
        self.assertAlmostEqual(groups["g"][0], 2.5)

    def test_missing_column(self):
        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False) as f:
            f.write("sample_id,value\n1,2\n")
        try:
            with self.assertRaises(ValueError):
                ss.load_rows(f.name)
        finally:
            os.unlink(f.name)

    def test_text_plot_and_table(self):
        groups = ss.group_values(ss.load_rows(EXAMPLE))
        plot = ss.text_plot(groups)
        self.assertIn("pliers", plot)
        self.assertIn("o", plot)
        self.assertIn("mean", ss.format_table(ss.summarize(groups)))

    def test_main_runs_and_png(self):
        with tempfile.TemporaryDirectory() as d:
            png = os.path.join(d, "out.png")
            self.assertEqual(ss.main([EXAMPLE, "--png", png]), 0)
            try:
                import matplotlib  # noqa: F401
            except ImportError:
                self.assertFalse(os.path.exists(png))
            else:
                self.assertGreater(os.path.getsize(png), 1000)


if __name__ == "__main__":
    unittest.main()
