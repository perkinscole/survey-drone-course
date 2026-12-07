#!/usr/bin/env python3
"""Plant faults in a COPY of a survey dataset for Build Session B.

It never touches the folder you give it. It writes a new folder with the same
files plus faults, and an answer key you open only after you have written down
what you found.

Faults it can plant:

    time_offset     the logger clock runs N seconds off the camera clock
    dropped_line    every photo row of one transect is gone
    duplicate_rows  a block of rows is written twice
    swap_latlon     latitude and longitude are swapped on a run of rows
    miscount        one reed patch gets an extra mark too far away to merge

Usage:
    python3 plant_faults.py synthetic-data fault-hunt            (all five)
    python3 plant_faults.py my-survey-copy fault-hunt --faults dropped_line miscount --seed 7

The source folder needs flight.csv and annotations.csv. A photos/ folder is
copied if it is there.
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import random
import shutil
import sys
from datetime import timedelta

import surveylib as sl

FAULTS = ("time_offset", "dropped_line", "duplicate_rows", "swap_latlon", "miscount")
ANSWER_KEY = "ANSWER_KEY_open_after_you_write_your_findings.json"


def read_rows(path: str) -> tuple[list[str], list[dict]]:
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader.fieldnames or []), list(reader)


def write_rows(path: str, fieldnames: list[str], rows: list[dict]) -> None:
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def plant_time_offset(rows: list[dict], rng: random.Random) -> dict:
    seconds = rng.choice([-9, -6, -4, 4, 6, 9])
    for row in rows:
        row["time_utc"] = sl.format_time(sl.parse_time(row["time_utc"]) + timedelta(seconds=seconds))
    return {"fault": "time_offset", "file": "flight.csv", "seconds": seconds,
            "found_by": "check_coverage.py --photos: camera clock against logger time",
            "effect": f"positions matched by time land about {abs(seconds) * 5} m along the line at 5 m/s"}


def plant_dropped_line(rows: list[dict], csv_path_for_split: str, rng: random.Random) -> dict:
    photos, _ = sl.read_logger_csv(csv_path_for_split)
    sl.to_local(photos)
    transects, _ = sl.split_transects(photos)
    if len(transects) < 3:
        return {"fault": "dropped_line", "skipped": "fewer than 3 transects found"}
    ordered = sorted(transects, key=lambda t: t.cross_m)
    victim = rng.choice(ordered[1:-1])            # an interior line, so a hole is left
    names = {p.filename for p in victim.photos}
    before = len(rows)
    rows[:] = [r for r in rows if r["filename"] not in names]
    return {"fault": "dropped_line", "file": "flight.csv",
            "rows_removed": before - len(rows),
            "first_file": victim.photos[0].filename, "last_file": victim.photos[-1].filename,
            "found_by": "check_coverage.py: cross-track overlap and line count against the plan"}


def plant_duplicate_rows(rows: list[dict], rng: random.Random) -> dict:
    n = rng.randint(3, 6)
    start = rng.randint(5, max(6, len(rows) - n - 5))
    block = [dict(r) for r in rows[start:start + n]]
    rows[start + n:start + n] = block
    return {"fault": "duplicate_rows", "file": "flight.csv", "rows_duplicated": n,
            "first_file": block[0]["filename"],
            "found_by": "check_coverage.py: duplicated rows"}


def plant_swap_latlon(rows: list[dict], rng: random.Random) -> dict:
    n = rng.randint(4, 10)
    start = rng.randint(5, max(6, len(rows) - n - 5))
    for row in rows[start:start + n]:
        row["lat"], row["lon"] = row["lon"], row["lat"]
    return {"fault": "swap_latlon", "file": "flight.csv", "rows_swapped": n,
            "first_file": rows[start]["filename"],
            "found_by": "check_coverage.py --bbox: positions outside the site box, and the jump check"}


def plant_miscount(marks: list[dict], rng: random.Random) -> dict:
    reeds = [m for m in marks if m["plant"].strip().lower() == "phragmites"]
    if not reeds:
        return {"fault": "miscount", "skipped": "no phragmites marks"}
    victim = rng.choice(reeds)
    lat, lon = float(victim["lat"]), float(victim["lon"])
    east, north = rng.choice([(16.0, 0.0), (0.0, 17.0), (-12.0, 12.0), (13.0, -11.0)])
    new_lat, new_lon = sl.latlon_from_offset(lat, lon, east, north)
    extra = dict(victim)
    extra["lat"], extra["lon"] = f"{new_lat:.7f}", f"{new_lon:.7f}"
    if "source" in extra:
        extra["source"] = "single photo"
    if "ground_check" in extra:
        extra["ground_check"] = ""
    marks.append(extra)
    return {"fault": "miscount", "file": "annotations.csv", "observer": victim.get("observer", ""),
            "extra_mark_lat": extra["lat"], "extra_mark_lon": extra["lon"],
            "extra_area_m2": round(float(extra["length_m"]) * float(extra["width_m"])),
            "found_by": "count_table.py: close pairs that did not merge, and the observer comparison"}


def plant(src_dir: str, out_dir: str, faults=FAULTS, seed: int | None = None) -> list[dict]:
    if os.path.exists(out_dir) and os.listdir(out_dir):
        raise ValueError(f"{out_dir} is not empty. Give a new folder.")
    if os.path.abspath(src_dir) == os.path.abspath(out_dir):
        raise ValueError("Source and output must be different folders.")
    rng = random.Random(seed)
    shutil.copytree(src_dir, out_dir, dirs_exist_ok=True,
                    ignore=shutil.ignore_patterns("truth.json", "ANSWER_KEY*"))
    flight = os.path.join(out_dir, "flight.csv")
    notes = os.path.join(out_dir, "annotations.csv")
    fields, rows = read_rows(flight)
    note_fields, marks = read_rows(notes)
    key = []
    # Order matters: drop the line while the file is still clean enough to split.
    if "dropped_line" in faults:
        key.append(plant_dropped_line(rows, flight, rng))
    if "duplicate_rows" in faults:
        key.append(plant_duplicate_rows(rows, rng))
    if "swap_latlon" in faults:
        key.append(plant_swap_latlon(rows, rng))
    if "time_offset" in faults:
        key.append(plant_time_offset(rows, rng))
    if "miscount" in faults:
        key.append(plant_miscount(marks, rng))
    write_rows(flight, fields, rows)
    write_rows(notes, note_fields, marks)
    with open(os.path.join(out_dir, ANSWER_KEY), "w", encoding="utf-8") as f:
        json.dump({"seed": seed, "faults": key}, f, indent=2)
    with open(os.path.join(out_dir, "FAULTS_PLANTED.txt"), "w", encoding="utf-8") as f:
        f.write("This folder is a copy with faults planted by plant_faults.py.\n"
                "Do not use it for the field report.\n")
    return key


def main() -> int:
    parser = argparse.ArgumentParser(description="Plant faults in a copy of a survey dataset.")
    parser.add_argument("src_dir")
    parser.add_argument("out_dir")
    parser.add_argument("--faults", nargs="+", choices=FAULTS, default=list(FAULTS))
    parser.add_argument("--seed", type=int, default=None,
                        help="leave out for faults you cannot predict")
    args = parser.parse_args()
    key = plant(args.src_dir, args.out_dir, args.faults, args.seed)
    print(f"{len(key)} fault(s) planted in {args.out_dir}. "
          f"The answer key is in that folder. Open it last.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
