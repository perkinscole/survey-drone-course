import csv
import os
import tempfile
import unittest

from compare_logs import distance_m, main, nearest_offsets_m, read_positions, summarize

M_PER_DEG = 6371000.0 * 3.141592653589793 / 180.0


def line(spacing_m: float, count: int, start_m: float = 0.0):
    return [(42.0 + (start_m + i * spacing_m) / M_PER_DEG, -71.0) for i in range(count)]


class CompareLogsTest(unittest.TestCase):
    def test_distance_matches_hand_arithmetic(self):
        self.assertAlmostEqual(distance_m(42.0, -71.0, 42.001, -71.0), 111.19, places=1)
        self.assertAlmostEqual(distance_m(60.0, 10.0, 60.0, 10.001), 55.60, places=1)

    def test_summary_of_even_line(self):
        s = summarize(line(11.5, 10))
        self.assertEqual(s["photos"], 10)
        self.assertAlmostEqual(s["mean_m"], 11.5, places=3)
        self.assertAlmostEqual(s["min_m"], 11.5, places=3)
        self.assertAlmostEqual(s["max_m"], 11.5, places=3)

    def test_summary_of_one_photo(self):
        self.assertEqual(summarize(line(11.5, 1))["mean_m"], 0.0)

    def test_nearest_offsets(self):
        offsets = nearest_offsets_m(line(10.0, 5), line(10.0, 5, start_m=2.0))
        self.assertEqual(len(offsets), 5)
        for value in offsets:
            self.assertAlmostEqual(value, 2.0, places=3)

    def test_reads_payload_logger_columns_and_runs(self):
        with tempfile.TemporaryDirectory() as tmp:
            paths = []
            for name, points in (("a.csv", line(10.0, 5)), ("b.csv", line(10.0, 4, start_m=1.0))):
                path = os.path.join(tmp, name)
                with open(path, "w", newline="", encoding="utf-8") as f:
                    w = csv.writer(f)
                    w.writerow(["seq", "time_utc", "lat", "lon", "alt_m", "filename"])
                    for i, (lat, lon) in enumerate(points, 1):
                        w.writerow([i, "", f"{lat:.7f}", f"{lon:.7f}", "60.0", f"{i:05d}.jpg"])
                paths.append(path)
            self.assertEqual(len(read_positions(paths[0])), 5)
            self.assertEqual(main([paths[0], paths[1], "--same-flight"]), 0)

    def test_missing_columns(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "bad.csv")
            with open(path, "w", encoding="utf-8") as f:
                f.write("a,b\n1,2\n")
            with self.assertRaises(ValueError):
                read_positions(path)


if __name__ == "__main__":
    unittest.main()
