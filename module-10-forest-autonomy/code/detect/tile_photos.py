"""Cut survey photos (or an orthomosaic exported as an image) into square
tiles and start a labels file. Needs Pillow (pip install pillow), which
Module 6 already uses.

    python3 -m detect.tile_photos PHOTO_FOLDER OUT_FOLDER --tile 128 --every 4

Writes OUT_FOLDER/tiles/<photo>_r<row>_c<col>.png and OUT_FOLDER/labels.csv
with columns:

    tile    path of the tile, relative to labels.csv
    block   the photo the tile came from. This is the LOCATION used for the
            honest train and test split. Edit it if several photos show the
            same ground: photos of one stand must share one block name
    label   EMPTY. You type 1 (reed) or 0 (not reed). Leave unsure tiles empty
    source  map, or ground if you confirmed that spot on the Module 6 ground check

At 60 m the course camera gives about 1.8 cm per pixel, so a 128 pixel tile
is about 2.3 m across: close to the 2 m stand size in MR-1.
--every 4 keeps one tile in four in a checkerboard-like pattern, so you are
not asked to label thousands. A photo already in the labels file is skipped.
"""

import argparse
import csv
import os
import sys

EXTS = (".jpg", ".jpeg", ".png", ".tif", ".tiff")


def cut(photo_dir, out_dir, tile=128, every=1):
    from PIL import Image

    Image.MAX_IMAGE_PIXELS = None  # orthomosaics are large on purpose
    tiles_dir = os.path.join(out_dir, "tiles")
    os.makedirs(tiles_dir, exist_ok=True)
    labels_path = os.path.join(out_dir, "labels.csv")
    rows, done = [], set()
    if os.path.exists(labels_path):
        with open(labels_path, newline="") as f:
            rows = list(csv.DictReader(f))
        done = {r["block"] for r in rows}
    made = 0
    for name in sorted(os.listdir(photo_dir)):
        stem, ext = os.path.splitext(name)
        if ext.lower() not in EXTS or stem in done:
            continue
        img = Image.open(os.path.join(photo_dir, name)).convert("RGB")
        w, h = img.size
        k = 0
        for r in range(h // tile):
            for c in range(w // tile):
                k += 1
                if (r * 7 + c) % every:
                    continue
                rel = os.path.join("tiles", f"{stem}_r{r:03d}_c{c:03d}.png")
                img.crop((c * tile, r * tile, (c + 1) * tile, (r + 1) * tile)).save(os.path.join(out_dir, rel))
                rows.append({"tile": rel, "block": stem, "label": "", "source": "map"})
                made += 1
    with open(labels_path, "w", newline="") as f:
        w_ = csv.DictWriter(f, fieldnames=["tile", "block", "label", "source"])
        w_.writeheader()
        w_.writerows(rows)
    return made, labels_path


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("photo_dir")
    ap.add_argument("out_dir")
    ap.add_argument("--tile", type=int, default=128, help="tile size in pixels")
    ap.add_argument("--every", type=int, default=4, help="keep one tile in this many")
    a = ap.parse_args(argv)
    made, path = cut(a.photo_dir, a.out_dir, a.tile, a.every)
    print(f"wrote {made} new tiles. Now open {path} and fill in the label column.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
