"""Tests for check_sheet.py. Run: python3 -m unittest -v (from this folder)."""
import contextlib
import io
import os
import unittest

import check_sheet

HERE = os.path.dirname(os.path.abspath(__file__))

GOOD = """# comment line
wire_id,conductor,from_conn,from_pin,to_conn,to_pin,color,awg,net
W3,pixhawk tx,W3-P1,2,P-PI,4,yellow,28,PI_RXD
W3,pixhawk rx,W3-P1,3,P-PI,3,green,28,PI_TXD
W3,ground,W3-P1,6,P-PI,6,black,28,GND
W2,load plus,BEC,VOUT,P-PI,1,red,22,PI_5V
W2,load minus,BEC,GND-OUT,P-PI,2,black,22,GND
""".splitlines(keepends=True)


class ReadTests(unittest.TestCase):
    def test_good_list_has_no_warnings(self):
        rows, warnings = check_sheet.read_wire_list(GOOD)
        self.assertEqual(len(rows), 5)
        self.assertEqual(warnings, [])

    def test_todo_and_empty_fields_warn(self):
        lines = GOOD + ["W8,power,W8-P1,1,RX,TODO,red,28,RC_5V\n",
                        "W8,ground,W8-P1,6,RX,GND,,28,GND\n"]
        _, warnings = check_sheet.read_wire_list(lines)
        self.assertTrue(any("still TODO" in w for w in warnings))
        self.assertTrue(any("'color' is empty" in w for w in warnings))

    def test_pin_used_twice_warns(self):
        lines = GOOD + ["W9,extra,X1,1,P-PI,4,blue,28,OTHER\n"]
        _, warnings = check_sheet.read_wire_list(lines)
        self.assertTrue(any("P-PI pin 4 is used twice" in w for w in warnings))

    def test_missing_column_reported(self):
        rows, warnings = check_sheet.read_wire_list(["wire_id,conductor\n", "W1,a\n"])
        self.assertEqual(rows, [])
        self.assertIn("missing column", warnings[0])


class SheetTests(unittest.TestCase):
    def setUp(self):
        self.rows, _ = check_sheet.read_wire_list(GOOD)

    def test_one_continuity_row_per_conductor(self):
        cont = check_sheet.continuity_rows(self.rows)
        self.assertEqual(len(cont), 5)
        self.assertEqual(cont[0]["a"], "W3-P1 pin 2")
        self.assertEqual(cont[0]["b"], "P-PI pin 4")

    def test_tx_rx_cross_is_in_the_sheet(self):
        text = check_sheet.render(self.rows)
        self.assertIn("| W3-P1 pin 2 | P-PI pin 4 |", text)
        self.assertIn("| W3-P1 pin 3 | P-PI pin 3 |", text)

    def test_shorts_skip_same_net_and_skipped_connectors(self):
        shorts = check_sheet.short_rows(self.rows, skip=["BEC"])
        conns = {s["conn"] for s in shorts}
        self.assertNotIn("BEC", conns)
        # P-PI has pins 1,2,3,4,6. Ten pairs, minus the one GND to GND pair.
        self.assertEqual(sum(1 for s in shorts if s["conn"] == "P-PI"), 9)
        # W3-P1 has three pins on three nets: three pairs.
        self.assertEqual(sum(1 for s in shorts if s["conn"] == "W3-P1"), 3)

    def test_pins_sort_numerically(self):
        self.assertLess(check_sheet.pin_sort_key("2"), check_sheet.pin_sort_key("10"))
        self.assertLess(check_sheet.pin_sort_key("6"), check_sheet.pin_sort_key("VIN"))


class StarterFileTests(unittest.TestCase):
    def test_starter_csv_reads_and_flags_the_learner_todos(self):
        path = os.path.join(HERE, "wire_list.csv")
        with open(path, newline="") as f:
            rows, warnings = check_sheet.read_wire_list(f.readlines())
        self.assertEqual(len(rows), 12)
        self.assertEqual(sum("still TODO" in w for w in warnings), 6)
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(check_sheet.main([path, "--out", os.devnull]), 1)


if __name__ == "__main__":
    unittest.main()
