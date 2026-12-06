#!/usr/bin/env python3
"""Check a verification matrix CSV for gaps.

Usage:
    python3 check_matrix.py verification-matrix.csv
    python3 check_matrix.py verification-matrix.csv --requirements requirements.csv

Errors (exit code 1):
    - a row with no method, or a method that is not one of the four
    - a row marked pass or fail with no evidence or no result
    - a status that is not open, pass, fail or waived
    - a waived row with no note saying who waived it and why
    - a requirement ID that appears twice
    - with --requirements: a requirement with no matrix row, or a matrix row
      for a requirement that does not exist. Rows whose shall_text starts with
      "SPLIT" are parents that were split and need no matrix row.

Open rows are listed but are not errors. An honest matrix has open rows.
"""

from __future__ import annotations

import argparse
import csv
import sys

METHODS = ("test", "analysis", "inspection", "demonstration")
STATUSES = ("open", "pass", "fail", "waived")
MATRIX_COLUMNS = ("req_id", "method", "evidence", "result", "status")


def read_rows(path: str) -> list[dict[str, str]]:
    with open(path, newline="", encoding="utf-8") as f:
        return [{k: (v or "").strip() for k, v in row.items()} for row in csv.DictReader(f)]


def check_matrix(matrix: list[dict[str, str]], requirements: list[dict[str, str]] | None = None):
    """Return (errors, open_ids). Each error is a string that names the row."""
    errors: list[str] = []
    open_ids: list[str] = []
    if matrix:
        missing = [c for c in MATRIX_COLUMNS if c not in matrix[0]]
        if missing:
            return [f"matrix is missing column(s): {', '.join(missing)}"], []

    seen: set[str] = set()
    for row in matrix:
        rid = row["req_id"]
        if not rid:
            errors.append("a row has no req_id")
            continue
        if rid in seen:
            errors.append(f"{rid}: appears more than once")
        seen.add(rid)

        method = row["method"].lower()
        status = row["status"].lower() or "open"
        if not method:
            errors.append(f"{rid}: no method")
        elif method not in METHODS:
            errors.append(f"{rid}: method '{row['method']}' is not one of {', '.join(METHODS)}")
        if status not in STATUSES:
            errors.append(f"{rid}: status '{row['status']}' is not one of {', '.join(STATUSES)}")
        elif status in ("pass", "fail"):
            if not row["evidence"]:
                errors.append(f"{rid}: marked {status} with no evidence")
            if not row["result"]:
                errors.append(f"{rid}: marked {status} with no result")
        elif status == "waived":
            if not row.get("notes", ""):
                errors.append(f"{rid}: waived with no note saying who waived it and why")
        else:
            open_ids.append(rid)

    if requirements is not None:
        need = {
            r["id"]
            for r in requirements
            if r.get("id") and not r.get("shall_text", "").upper().startswith("SPLIT")
        }
        for rid in sorted(need - seen):
            errors.append(f"{rid}: in the requirements file but has no matrix row")
        for rid in sorted(seen - need):
            errors.append(f"{rid}: in the matrix but not a requirement that needs verifying")
    return errors, open_ids


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("matrix")
    parser.add_argument("--requirements")
    args = parser.parse_args(argv)

    matrix = read_rows(args.matrix)
    requirements = read_rows(args.requirements) if args.requirements else None
    errors, open_ids = check_matrix(matrix, requirements)

    closed = len(matrix) - len(open_ids)
    print(f"{len(matrix)} rows, {closed} closed, {len(open_ids)} open, {len(errors)} errors")
    for line in errors:
        print(f"ERROR  {line}")
    for rid in open_ids:
        print(f"OPEN   {rid}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
