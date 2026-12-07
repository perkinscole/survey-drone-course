"""Paint a few SYNTHETIC 'photos' from the synthetic tile recipe, so that
tile_photos, evaluate --labels and predict can be tried end to end before
you have survey photos. Also writes the true labels, which real photos
never come with.

    python3 -m detect.make_demo_photos demo        (writes demo/photos/*.png, demo/truth.csv)
"""

import csv
import os
import sys

import numpy as np

from .make_synthetic import KINDS, TILE, _tile


def make(out_dir, n_photos=4, rows=8, cols=10, seed=20):
    from PIL import Image

    rng = np.random.default_rng(seed)
    os.makedirs(os.path.join(out_dir, "photos"), exist_ok=True)
    truth = []
    for n in range(n_photos):
        gain = rng.uniform(0.7, 1.3)
        cast = np.array([rng.uniform(0.94, 1.06), 1.0, rng.uniform(0.94, 1.06)])
        img = np.zeros((rows * TILE, cols * TILE, 3), dtype=np.uint8)
        # Four quadrant-like regions, one kind each, in a different order per photo.
        order = rng.permutation(len(KINDS))
        shifts = rng.normal(0.0, 9.0, (len(KINDS), 3))
        stems = rng.uniform(0.6, 1.5, len(KINDS))
        for r in range(rows):
            for c in range(cols):
                q = (0 if r < rows // 2 else 2) + (0 if c < cols // 2 else 1)
                k = int(order[q])
                img[r * TILE:(r + 1) * TILE, c * TILE:(c + 1) * TILE] = _tile(
                    rng, KINDS[k], shifts[k], gain, cast, stems[k])
                truth.append((f"site{n}_r{r:03d}_c{c:03d}.png", 1 if KINDS[k] == "reed" else 0))
        Image.fromarray(img).save(os.path.join(out_dir, "photos", f"site{n}.png"))
    with open(os.path.join(out_dir, "truth.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["tile_file", "label"])
        w.writerows(truth)
    return n_photos


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "demo"
    print(f"wrote {make(out)} synthetic photos to {out}/photos and the answers to {out}/truth.csv")
