import os
import unittest

from fault_draw import card, draw, read_fmea, has_proving_test

TEMPLATE = os.path.join(os.path.dirname(__file__), "..", "..", "templates", "fmea.csv")


class FaultDrawTest(unittest.TestCase):
    def setUp(self):
        self.rows = read_fmea(TEMPLATE)

    def test_template_has_worked_and_unfinished_rows(self):
        self.assertEqual(len(self.rows), 8)
        self.assertEqual([r["id"] for r in self.rows if not has_proving_test(r)], ["F-05", "F-07", "F-08"])

    def test_worked_rows_multiply_correctly(self):
        for r in self.rows:
            if r["severity"]:
                self.assertEqual(int(r["severity"]) * int(r["likelihood"]), int(r["risk"]), r["id"])

    def test_draw_never_returns_untestable_rows(self):
        for seed in range(20):
            for r in draw(self.rows, 10, None, seed):
                self.assertTrue(has_proving_test(r))

    def test_draw_is_repeatable_and_filtered(self):
        a = [r["id"] for r in draw(self.rows, 3, "sitl", 1)]
        b = [r["id"] for r in draw(self.rows, 3, "sitl", 1)]
        self.assertEqual(a, b)
        for r in draw(self.rows, 10, "bench", 1):
            self.assertIn("bench", r["proving_test"].lower())

    def test_card_hides_the_detection_claim(self):
        row = self.rows[1]
        text = card(1, row)
        self.assertIn(row["proving_test"], text)
        self.assertNotIn(row["detection"], text)


if __name__ == "__main__":
    unittest.main()
