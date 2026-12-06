#!/usr/bin/env python3
"""Draw faults from the FMEA for the fault hunt (Build Session 2B).

Picks rows from fmea.csv at random and writes one card per fault. A card
tells the person planting the fault what to do. It does not say what the
FMEA claims will detect it: you write that prediction yourself before the
fault is planted, then compare.

Usage:
    python3 fault_draw.py fmea.csv --count 6 --where sitl
    python3 fault_draw.py fmea.csv --count 4 --where bench --seed 3

--where keeps rows whose proving_test mentions that word (sitl or bench).
Rows with an empty or TODO proving_test cannot be drawn: a mitigation with
no test is a finding, and the script lists those rows first.
"""

from __future__ import annotations

import argparse
import csv
import random
import sys


def read_fmea(path: str) -> list[dict[str, str]]:
    with open(path, newline="", encoding="utf-8") as f:
        return [{k: (v or "").strip() for k, v in row.items()} for row in csv.DictReader(f)]


def has_proving_test(row: dict[str, str]) -> bool:
    test = row.get("proving_test", "")
    return bool(test) and "TODO" not in test.upper()


def draw(rows: list[dict[str, str]], count: int, where: str | None, seed: int | None) -> list[dict[str, str]]:
    pool = [r for r in rows if has_proving_test(r)]
    if where:
        pool = [r for r in pool if where.lower() in r["proving_test"].lower()]
    rng = random.Random(seed)
    rng.shuffle(pool)
    return pool[:count]


def card(number: int, row: dict[str, str]) -> str:
    return (
        f"FAULT CARD {number}\n"
        f"  FMEA row:  {row['id']} ({row['area']})\n"
        f"  Plant it:  {row['proving_test']}\n"
        f"  Do not tell the learner which row this is until they have named it.\n"
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("fmea")
    parser.add_argument("--count", type=int, default=6)
    parser.add_argument("--where", choices=("sitl", "bench"))
    parser.add_argument("--seed", type=int)
    args = parser.parse_args(argv)

    rows = read_fmea(args.fmea)
    untestable = [r["id"] for r in rows if not has_proving_test(r)]
    if untestable:
        print(f"No proving test yet, cannot be drawn: {', '.join(untestable)}\n")
    drawn = draw(rows, args.count, args.where, args.seed)
    if len(drawn) < args.count:
        print(f"Only {len(drawn)} rows match. Add proving tests to the FMEA.\n")
    for i, row in enumerate(drawn, 1):
        print(card(i, row))
    return 0


if __name__ == "__main__":
    sys.exit(main())
