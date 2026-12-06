"""Run with: python3 -m unittest discover -s . -p "test_*.py" """

import os
import unittest

from check_matrix import check_matrix, main, read_rows

TEMPLATES = os.path.join(os.path.dirname(__file__), "..", "..", "templates")


def row(**kw):
    base = {"req_id": "MR-8", "method": "test", "evidence": "", "result": "", "status": "open", "notes": ""}
    base.update(kw)
    return base


class CheckMatrixTest(unittest.TestCase):
    def test_open_row_is_listed_not_an_error(self):
        errors, open_ids = check_matrix([row()])
        self.assertEqual(errors, [])
        self.assertEqual(open_ids, ["MR-8"])

    def test_missing_method(self):
        errors, _ = check_matrix([row(method="")])
        self.assertEqual(errors, ["MR-8: no method"])

    def test_unknown_method(self):
        errors, _ = check_matrix([row(method="review")])
        self.assertEqual(len(errors), 1)
        self.assertIn("not one of", errors[0])

    def test_pass_needs_evidence_and_result(self):
        errors, open_ids = check_matrix([row(status="pass")])
        self.assertEqual(len(errors), 2)
        self.assertEqual(open_ids, [])
        errors, _ = check_matrix([row(status="pass", evidence="build-record/weight.md", result="1.87 kg")])
        self.assertEqual(errors, [])

    def test_waiver_needs_a_note(self):
        errors, _ = check_matrix([row(status="waived")])
        self.assertEqual(len(errors), 1)
        errors, _ = check_matrix([row(status="waived", notes="Biologist, 2027-01-10: not needed off the wetland")])
        self.assertEqual(errors, [])

    def test_duplicate_id(self):
        errors, _ = check_matrix([row(), row()])
        self.assertIn("MR-8: appears more than once", errors)

    def test_cross_check_with_requirements(self):
        reqs = [
            {"id": "MR-7", "shall_text": "SPLIT: see MR-7.1"},
            {"id": "MR-7.1", "shall_text": "The aircraft shall ..."},
            {"id": "MR-8", "shall_text": "The aircraft shall ..."},
        ]
        errors, _ = check_matrix([row(), row(req_id="MR-99")], reqs)
        self.assertEqual(
            errors,
            [
                "MR-7.1: in the requirements file but has no matrix row",
                "MR-99: in the matrix but not a requirement that needs verifying",
            ],
        )

    def test_missing_column(self):
        errors, _ = check_matrix([{"req_id": "MR-8"}])
        self.assertIn("missing column", errors[0])

    def test_templates_start_with_gaps_and_no_orphans(self):
        matrix = read_rows(os.path.join(TEMPLATES, "verification-matrix.csv"))
        reqs = read_rows(os.path.join(TEMPLATES, "requirements.csv"))
        errors, open_ids = check_matrix(matrix, reqs)
        # The template is the learner's starting point: every row open, and
        # the only errors are the derived requirements with no method yet.
        self.assertEqual(len(open_ids), len(matrix))
        self.assertEqual(len(errors), 5)
        self.assertTrue(all(e.startswith("SYS-") and e.endswith("no method") for e in errors))

    def test_main_exit_code(self):
        path = os.path.join(TEMPLATES, "verification-matrix.csv")
        self.assertEqual(main([path]), 1)


if __name__ == "__main__":
    unittest.main()
