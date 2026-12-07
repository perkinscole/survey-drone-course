"""Train on every labeled tile, then mark the reed in one photo.

    python3 -m detect.predict labels.csv PHOTO.jpg marked.png --tile 128

Writes a copy of the photo with a box on every tile the classifier calls
reed, and prints the tile count and the ground area it stands for.
Needs Pillow.
"""

import argparse
import sys

import numpy as np

from .evaluate import load_labeled_tiles
from .features import features
from .tiny_forest import TinyForest


def mark(labels_csv, photo, out_png, tile=128, threshold=0.5, gsd_m=0.018):
    from PIL import Image, ImageDraw

    tiles, y, _, _, _ = load_labeled_tiles(labels_csv)
    model = TinyForest().fit(features(tiles), y)
    img = Image.open(photo).convert("RGB")
    arr = np.array(img)
    h, w = arr.shape[:2]
    cells = [(r, c) for r in range(h // tile) for c in range(w // tile)]
    X = features([arr[r * tile:(r + 1) * tile, c * tile:(c + 1) * tile] for r, c in cells])
    votes = model.predict_proba(X)
    draw = ImageDraw.Draw(img)
    hits = 0
    for (r, c), v in zip(cells, votes):
        if v >= threshold:
            hits += 1
            draw.rectangle([c * tile + 2, r * tile + 2, (c + 1) * tile - 3, (r + 1) * tile - 3],
                           outline=(255, 0, 255), width=3)
    img.save(out_png)
    area = hits * (tile * gsd_m) ** 2
    return hits, len(cells), area


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("labels")
    ap.add_argument("photo")
    ap.add_argument("out")
    ap.add_argument("--tile", type=int, default=128)
    ap.add_argument("--threshold", type=float, default=0.5, help="share of tree votes needed to call a tile reed")
    ap.add_argument("--gsd", type=float, default=0.018, help="ground width of one pixel, m (1.8 cm at 60 m)")
    a = ap.parse_args(argv)
    hits, n, area = mark(a.labels, a.photo, a.out, a.tile, a.threshold, a.gsd)
    print(f"{hits} of {n} tiles called reed, about {area:.0f} square meters at {a.gsd * 100:.1f} cm per pixel")
    print(f"wrote {a.out}. Look at it: every box is a claim you can check on the ground.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
