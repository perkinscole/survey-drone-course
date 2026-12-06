#!/usr/bin/env python3
"""Make the synthetic test images in samples/. Fixed random seeds, so the
images are the same every time.

    python3 -m detector.make_synthetic_images

Images are 1152 x 648, which is the camera's 4608 x 2592 frame shrunk by 4.
At 60 m that is 60 m x 1.4 um / 4.74 mm x 4 = 7.1 cm per pixel, so the
2 m x 2 m tarp is about 28 pixels across.

These are drawings, not photos. They test the code path. They do not tell you
how the detector does on a real tarp. That is your TODO in tarp_detector.py.
"""
from __future__ import annotations

import math
import os

import numpy as np
from PIL import Image, ImageDraw

W, H = 1152, 648
GSD_M = 60.0 * 1.4e-6 / 4.74e-3 * 4      # meters per pixel at 60 m, shrunk by 4
TARP_BROWN = (112, 78, 46)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples")


def ground(seed: int, base, spread: int = 18) -> np.ndarray:
    """Blotchy ground texture around a base color."""
    rng = np.random.default_rng(seed)
    coarse = rng.normal(0, 1, (H // 24 + 2, W // 24 + 2))
    coarse = np.asarray(Image.fromarray(coarse.astype(np.float32)).resize((W, H), Image.BICUBIC))
    fine = rng.normal(0, 0.5, (H, W))
    shade = (coarse + fine)[..., None] * spread
    return np.clip(np.array(base, dtype=np.float32) + shade, 0, 255).astype(np.uint8)


def add_square(img: np.ndarray, cx: float, cy: float, side_m: float, angle_deg: float,
               color, seed: int = 0) -> np.ndarray:
    side = side_m / GSD_M
    a = math.radians(angle_deg)
    corners = []
    for dx, dy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        x, y = dx * side / 2, dy * side / 2
        corners.append((cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a)))
    pil = Image.fromarray(img)
    ImageDraw.Draw(pil).polygon(corners, fill=tuple(color))
    out = np.asarray(pil).astype(np.float32)
    rng = np.random.default_rng(seed + 1000)
    out += rng.normal(0, 4, out.shape)        # wrinkles and sensor noise
    return np.clip(out, 0, 255).astype(np.uint8)


def add_blob(img: np.ndarray, cx: int, cy: int, rx: int, ry: int, color) -> np.ndarray:
    pil = Image.fromarray(img)
    ImageDraw.Draw(pil).ellipse((cx - rx, cy - ry, cx + rx, cy + ry), fill=tuple(color))
    return np.asarray(pil)


GRASS = (88, 118, 62)
DRY_GRASS = (168, 158, 104)
SNOW = (226, 228, 232)
WATER = (52, 66, 72)


def build() -> dict:
    """Returns {file name: image}. Names starting pos_ contain one tarp."""
    out = {}
    out["pos_grass.jpg"] = add_square(ground(1, GRASS), 400, 300, 2.0, 0, TARP_BROWN, 1)
    out["pos_dry_grass_rotated.jpg"] = add_square(ground(2, DRY_GRASS), 800, 200, 2.0, 30, TARP_BROWN, 2)
    out["pos_snow_patches.jpg"] = add_square(
        add_blob(ground(3, SNOW, 6), 300, 400, 160, 90, DRY_GRASS), 760, 420, 2.0, 12, TARP_BROWN, 3)
    out["neg_grass.jpg"] = ground(4, GRASS)
    out["neg_dry_grass.jpg"] = ground(5, DRY_GRASS)
    out["neg_water_and_grass.jpg"] = add_blob(ground(6, GRASS), 600, 300, 300, 140, WATER)
    # Brown, but the wrong size. A 12 m x 7 m patch of bare soil and a 0.5 m brown box.
    out["neg_bare_soil_patch.jpg"] = add_blob(ground(7, GRASS), 500, 330, 85, 50, (118, 84, 52))
    out["neg_small_brown_box.jpg"] = add_square(ground(8, GRASS), 640, 320, 0.5, 0, TARP_BROWN, 8)
    # Honest failure case: a brown shape of the tarp's size that is not the tarp.
    # The detector cannot tell this from the tarp. See the README.
    out["hard_brown_mound_tarp_sized.jpg"] = add_blob(ground(9, GRASS), 520, 300, 15, 14, (108, 80, 50))
    return out


def main() -> None:
    os.makedirs(OUT, exist_ok=True)
    for name, img in build().items():
        Image.fromarray(img).save(os.path.join(OUT, name), quality=88)
        print("wrote", name)


if __name__ == "__main__":
    main()
