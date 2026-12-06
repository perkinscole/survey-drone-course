"""Tests for weight_budget.py and fault_picker.py. No hardware needed.

Run from this folder:  python3 -m unittest -v
"""

import os
import random
import unittest

import fault_picker
import weight_budget as wb

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = os.path.join(HERE, "weight_budget_template.csv")


class WeightBudgetTest(unittest.TestCase):
    def setUp(self):
        self.rows = wb.read_budget(TEMPLATE)

    def test_template_total_is_under_mr8(self):
        total = wb.total_weight(self.rows)
        self.assertEqual(total, 1847.0)
        self.assertLessEqual(total, wb.MR8_MAX_TAKEOFF_G)

    def test_template_has_nothing_measured_yet(self):
        self.assertEqual(wb.measured_fraction(self.rows), 0.0)

    def test_measured_value_replaces_estimate(self):
        rows = [{"item": "motor", "group": "propulsion", "qty": 4, "estimate_g": 64.0, "measured_g": 70.0}]
        self.assertEqual(wb.total_weight(rows), 280.0)
        self.assertEqual(wb.measured_fraction(rows), 1.0)

    def test_groups_add_up_to_total(self):
        self.assertAlmostEqual(sum(wb.group_totals(self.rows).values()), wb.total_weight(self.rows))

    def test_thrust_arithmetic(self):
        self.assertEqual(wb.hover_thrust_per_motor(2000), 500)
        self.assertEqual(wb.required_max_thrust_per_motor(2000), 1000)

    def test_battery_energy(self):
        self.assertAlmostEqual(wb.battery_energy_wh(), 74.0)

    def test_endurance_worked_example(self):
        # 2000 g at 8 g/W is 250 W, plus 9 W of electronics is 259 W.
        # 70% of 74 Wh is 51.8 Wh. 51.8 / 259 = 0.2 h = 12 min.
        self.assertAlmostEqual(wb.endurance_min(2000, 8.0, 9.0), 12.0)

    def test_report_runs(self):
        text = wb.report(self.rows, 7.0, 10.0, max_thrust_g=1000)
        self.assertIn("TOTAL", text)
        self.assertIn("MR-8", text)
        self.assertIn("MR-7", text)


class FaultPickerTest(unittest.TestCase):
    def test_pick_adds_one_decoy_and_fills_motor_numbers(self):
        ids = [f["id"] for f in fault_picker.FAULTS]
        cards = fault_picker.pick(random.Random(1), ids, 3)
        self.assertEqual(len(cards), 4)
        self.assertEqual(sum(1 for c in cards if c["id"] == "decoy"), 1)
        for card in cards:
            self.assertNotIn("{", card["plant"])
            self.assertNotIn("{", card["restore"])

    def test_unavailable_faults_are_never_picked(self):
        ids = ["loose-arm", "loose-gear", "gps-arrow"]
        for seed in range(20):
            cards = fault_picker.pick(random.Random(seed), ids, 2)
            for card in cards:
                self.assertIn(card["id"], ids + ["decoy"])

    def test_seal_round_trip(self):
        cards = fault_picker.pick(random.Random(2), ["loose-arm", "signal-swap"], 2)
        self.assertEqual(fault_picker.unseal(fault_picker.seal(cards)), cards)

    def test_every_fault_has_a_restore_step(self):
        for fault in fault_picker.FAULTS + [fault_picker.DECOY]:
            self.assertTrue(fault["restore"])


if __name__ == "__main__":
    unittest.main()
