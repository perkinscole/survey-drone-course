#!/usr/bin/env python3
"""Make a SYNTHETIC survey dataset so the Module 6 scripts run without hardware.

Nothing this script writes is a real flight, a real site or a real stand of
plants. The origin is an arbitrary point chosen for round numbers. Every file
it writes is labeled synthetic.

Output folder layout:

    flight.csv        payload logger CSV (same columns the real logger writes)
    photos/           tiny JPEG stand-ins, one per row, with a camera time in EXIF
    annotations.csv   marked reed and water chestnut stands from two made-up observers
    truth.json        the made-up stands and settings the data was built from
    SYNTHETIC.txt     a label

Usage:
    python3 make_synthetic.py synthetic-data
    python3 make_synthetic.py synthetic-data --no-photos --seed 3
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import random
from datetime import datetime, timedelta, timezone

import surveylib as sl

ORIGIN_LAT = 42.5000      # arbitrary point, not a survey site
ORIGIN_LON = -72.5000
START_TIME = datetime(2027, 3, 6, 14, 0, 0, tzinfo=timezone.utc)

# Made-up stands: (plant, east m, north m, length m, width m, confidence).
# The first one is 2 m x 2 m, the size of the brown tarp used at the rehearsal.
TRUTH_PATCHES = [
    ("phragmites", 60.0, 40.0, 2.0, 2.0, "sure"),
    ("phragmites", 210.0, 150.0, 18.0, 9.0, "unsure"),
    ("phragmites", 140.0, 95.0, 12.0, 6.0, "sure"),
    ("water_chestnut", 30.0, 120.0, 15.0, 8.0, "sure"),
    ("water_chestnut", 255.0, 60.0, 5.0, 3.0, "unsure"),
]
# Made-up ground check by observer A: patch index to what the visit found.
TRUTH_GROUND_CHECK = {0: "confirmed", 1: "not_confirmed", 2: "confirmed"}


def build_rows(seed: int = 1, length_m: float = 300.0, width_m: float = 200.0,
               height_m: float = 60.0, speed_ms: float = 5.0,
               position_noise_m: float = 0.4, height_noise_m: float = 0.8) -> list[dict]:
    """Rows for a lawnmower survey over a length x width box at MR-3 to MR-5."""
    rng = random.Random(seed)
    along_fp, cross_fp = sl.footprint_m(height_m)
    photo_spacing = along_fp * (1.0 - sl.MR5_ALONG_OVERLAP) * 0.96   # a little margin
    line_spacing = cross_fp * (1.0 - sl.MR5_CROSS_OVERLAP) * 0.96
    n_lines = int(width_m // line_spacing) + 1
    n_photos = int(length_m // photo_spacing) + 1
    rows = []
    t = START_TIME
    index = 0
    for line in range(n_lines):
        north = line * line_spacing
        order = range(n_photos) if line % 2 == 0 else range(n_photos - 1, -1, -1)
        for k in order:
            east = k * photo_spacing
            lat, lon = sl.latlon_from_offset(
                ORIGIN_LAT, ORIGIN_LON,
                east + rng.gauss(0, position_noise_m),
                north + rng.gauss(0, position_noise_m),
            )
            index += 1
            rows.append({
                "time_utc": sl.format_time(t),
                "lat": f"{lat:.7f}",
                "lon": f"{lon:.7f}",
                "alt_m": f"{height_m + rng.gauss(0, height_noise_m):.2f}",
                "filename": f"synthetic_{index:04d}.jpg",
            })
            t += timedelta(seconds=photo_spacing / speed_ms)
        t += timedelta(seconds=8.0)   # the turn onto the next line
    return rows


def write_flight_csv(path: str, rows: list[dict]) -> None:
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(sl.REQUIRED_COLUMNS))
        writer.writeheader()
        writer.writerows(rows)


def build_annotations(seed: int = 1) -> list[dict]:
    """Marks from two made-up observers. Some stands are marked twice."""
    rng = random.Random(seed + 100)
    marks = []
    for observer in ("observer_a", "observer_b"):
        for n, (plant, east, north, length, width, confidence) in enumerate(TRUTH_PATCHES):
            if observer == "observer_b" and n == 4:
                continue    # observer B misses the small water chestnut patch
            repeats = 2 if n in (0, 2) else 1     # seen in two overlapping photos
            for r in range(repeats):
                lat, lon = sl.latlon_from_offset(
                    ORIGIN_LAT, ORIGIN_LON,
                    east + rng.gauss(0, 1.5), north + rng.gauss(0, 1.5))
                ground = TRUTH_GROUND_CHECK.get(n, "") if observer == "observer_a" and r == 0 else ""
                marks.append({
                    "plant": plant,
                    "lat": f"{lat:.7f}",
                    "lon": f"{lon:.7f}",
                    "length_m": f"{length * rng.uniform(0.9, 1.1):.1f}",
                    "width_m": f"{width * rng.uniform(0.9, 1.1):.1f}",
                    "confidence": confidence,
                    "observer": observer,
                    "ground_check": ground,
                    "source": "orthomosaic" if r == 0 else "single photo",
                    "notes": "SYNTHETIC",
                })
    return marks


ANNOTATION_COLUMNS = ["plant", "lat", "lon", "length_m", "width_m", "confidence",
                      "observer", "ground_check", "source", "notes"]


def write_annotations(path: str, marks: list[dict]) -> None:
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=ANNOTATION_COLUMNS)
        writer.writeheader()
        writer.writerows(marks)


def write_photos(folder: str, rows: list[dict]) -> int:
    """Write one tiny gray JPEG per row with DateTimeOriginal set to the row time.

    Needs Pillow. Returns the number written, or 0 if Pillow is missing.
    """
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        return 0
    os.makedirs(folder, exist_ok=True)
    for row in rows:
        img = Image.new("RGB", (96, 54), (120, 110, 95))
        ImageDraw.Draw(img).text((4, 20), "SYNTHETIC", fill=(255, 255, 255))
        exif = Image.Exif()
        exif[0x010E] = "SYNTHETIC TEST IMAGE, not a survey photo"   # ImageDescription
        when = sl.parse_time(row["time_utc"]).strftime("%Y:%m:%d %H:%M:%S")
        exif[0x0132] = when                                          # DateTime
        exif.get_ifd(0x8769)[0x9003] = when                          # DateTimeOriginal
        img.save(os.path.join(folder, row["filename"]), "JPEG", quality=70, exif=exif)
    return len(rows)


def make_dataset(out_dir: str, seed: int = 1, photos: bool = True) -> dict:
    os.makedirs(out_dir, exist_ok=True)
    rows = build_rows(seed)
    write_flight_csv(os.path.join(out_dir, "flight.csv"), rows)
    write_annotations(os.path.join(out_dir, "annotations.csv"), build_annotations(seed))
    n_photos = write_photos(os.path.join(out_dir, "photos"), rows) if photos else 0
    truth = {
        "label": "SYNTHETIC DATA. Not a real flight, site or plant stand.",
        "origin_lat": ORIGIN_LAT,
        "origin_lon": ORIGIN_LON,
        "patches": [
            dict(zip(("plant", "east_m", "north_m", "length_m", "width_m", "confidence"), p))
            for p in TRUTH_PATCHES
        ],
        "ground_check": {str(k): v for k, v in TRUTH_GROUND_CHECK.items()},
        "rows": len(rows),
        "photos_written": n_photos,
        "seed": seed,
    }
    with open(os.path.join(out_dir, "truth.json"), "w", encoding="utf-8") as f:
        json.dump(truth, f, indent=2)
    with open(os.path.join(out_dir, "SYNTHETIC.txt"), "w", encoding="utf-8") as f:
        f.write("Everything in this folder was generated by make_synthetic.py.\n"
                "It is not a real flight, a real site or real survey data.\n")
    return truth


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("out_dir")
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--no-photos", action="store_true")
    args = parser.parse_args()
    truth = make_dataset(args.out_dir, args.seed, photos=not args.no_photos)
    print(f"SYNTHETIC dataset written to {args.out_dir}: "
          f"{truth['rows']} rows, {truth['photos_written']} photos")


if __name__ == "__main__":
    main()
