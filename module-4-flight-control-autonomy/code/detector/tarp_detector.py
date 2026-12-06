#!/usr/bin/env python3
"""Find the 2 m x 2 m brown tarp test target in a downward photo.

The method is simple on purpose, so you can explain every step:

1. Shrink the photo (the Pi does not need 12 megapixels to find a 2 m object).
2. Mark each pixel "brown" or "not brown" with fixed limits on hue, saturation
   and brightness.
3. Group the brown pixels into coarse cells, then into connected blobs.
4. Keep a blob only if its real size on the ground, worked out from the ground
   sample distance at the logged height, is close to the tarp's 4 square
   meters, and its shape is compact.

What it cannot do: tell the tarp from any other brown thing of the same size.
Bare soil, a pile of leaves, a brown car roof, a wet log pile and a beaver
lodge can all pass. A tarp in deep shadow or under glare can fail. That is why
the response in state_machine.py is only "pause and take more photos at the
same height", which costs seconds of battery when the detector is wrong.

    python3 -m detector.tarp_detector detector/samples/pos_grass.jpg --height 60 --shrink 1
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass

import numpy as np
from PIL import Image

# Camera Module 3 numbers from AIRCRAFT.md
PIXEL_PITCH_M = 1.4e-6
FOCAL_LENGTH_M = 4.74e-3
FULL_WIDTH_PX = 4608


@dataclass(frozen=True)
class Thresholds:
    """Limits for "brown". Hue in degrees, the others 0 to 1.

    TODO(learner): these values were chosen for the synthetic images made by
    make_synthetic_images.py. Tune them on photos of YOUR tarp. Take at least
    20 photos of the tarp from the aircraft or a pole in sun, cloud and low
    light, plus 20 photos of the same ground with no tarp. Use
    `python3 -m detector.tarp_detector --stats photo.jpg --box x0 y0 x1 y1`
    to read the tarp's hue, saturation and value ranges, set the limits to
    cover them, then run `--evaluate folder`. Done looks like: the tarp is
    found in at least 18 of 20 tarp photos, and you have written down how many
    of the 20 empty photos gave a false candidate and what caused each one.
    """
    hue_min: float = 15.0
    hue_max: float = 42.0
    sat_min: float = 0.35
    sat_max: float = 0.85
    val_min: float = 0.20
    val_max: float = 0.62


@dataclass(frozen=True)
class SizeLimits:
    target_side_m: float = 2.0
    min_area_m2: float = 2.0      # half the tarp: allows a folded corner or a missed edge
    max_area_m2: float = 7.0
    max_aspect: float = 1.8       # long side over short side of the bounding box
    min_fill: float = 0.45        # blob area over bounding box area. A square turned 45 degrees is 0.5


@dataclass(frozen=True)
class Candidate:
    x_px: float          # center, in pixels of the image passed in
    y_px: float
    area_m2: float
    aspect: float
    fill: float


def ground_sample_distance(height_m: float, shrink: float = 1.0) -> float:
    """Meters of ground per pixel. shrink is how many camera pixels make one
    image pixel (1 for a full 4608 pixel wide frame)."""
    return height_m * PIXEL_PITCH_M / FOCAL_LENGTH_M * shrink


def rgb_to_hsv(rgb: np.ndarray):
    """rgb is uint8, shape (h, w, 3). Returns hue in degrees, sat and val 0 to 1."""
    a = rgb.astype(np.float32) / 255.0
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    mx = a.max(axis=-1)
    mn = a.min(axis=-1)
    d = mx - mn
    safe = np.where(d == 0, 1, d)
    hue = np.where(mx == r, ((g - b) / safe) % 6, np.where(mx == g, (b - r) / safe + 2, (r - g) / safe + 4))
    hue = np.where(d == 0, 0, hue * 60.0)
    sat = np.where(mx == 0, 0, d / np.where(mx == 0, 1, mx))
    return hue, sat, mx


def brown_mask(rgb: np.ndarray, th: Thresholds = Thresholds()) -> np.ndarray:
    hue, sat, val = rgb_to_hsv(rgb)
    return ((hue >= th.hue_min) & (hue <= th.hue_max) & (sat >= th.sat_min) & (sat <= th.sat_max)
            & (val >= th.val_min) & (val <= th.val_max))


def to_cells(mask: np.ndarray, cell: int) -> np.ndarray:
    """Fraction of brown pixels in each cell x cell block."""
    h, w = mask.shape
    h2, w2 = h // cell, w // cell
    return mask[:h2 * cell, :w2 * cell].reshape(h2, cell, w2, cell).mean(axis=(1, 3))


def blobs(grid: np.ndarray) -> list[list[tuple[int, int]]]:
    """Connected groups of True cells (4-connected). Plain flood fill."""
    seen = np.zeros(grid.shape, dtype=bool)
    out = []
    h, w = grid.shape
    for y0, x0 in zip(*np.nonzero(grid)):
        if seen[y0, x0]:
            continue
        stack, group = [(int(y0), int(x0))], []
        seen[y0, x0] = True
        while stack:
            y, x = stack.pop()
            group.append((y, x))
            for ny, nx in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)):
                if 0 <= ny < h and 0 <= nx < w and grid[ny, nx] and not seen[ny, nx]:
                    seen[ny, nx] = True
                    stack.append((ny, nx))
        out.append(group)
    return out


def detect(rgb: np.ndarray, height_m: float, shrink: float = 1.0,
           th: Thresholds = Thresholds(), size: SizeLimits = SizeLimits()) -> list[Candidate]:
    """Return tarp candidates in one image.

    height_m must be the logged height above ground for this photo. If the
    height is wrong the size filter is wrong by the same ratio, squared.
    """
    if height_m <= 0:
        return []
    gsd = ground_sample_distance(height_m, shrink)
    # about 8 cells across the tarp, at least 1 pixel
    cell = max(1, int(round(size.target_side_m / gsd / 8)))
    frac = to_cells(brown_mask(rgb, th), cell)
    grid = frac >= 0.5
    cell_area_m2 = (cell * gsd) ** 2
    found = []
    for group in blobs(grid):
        ys = [g[0] for g in group]
        xs = [g[1] for g in group]
        area = sum(float(frac[y, x]) for y, x in group) * cell_area_m2
        bh = max(ys) - min(ys) + 1
        bw = max(xs) - min(xs) + 1
        aspect = max(bh, bw) / min(bh, bw)
        fill = len(group) / (bh * bw)
        if (size.min_area_m2 <= area <= size.max_area_m2 and aspect <= size.max_aspect
                and fill >= size.min_fill):
            found.append(Candidate((sum(xs) / len(xs) + 0.5) * cell, (sum(ys) / len(ys) + 0.5) * cell,
                                   area, aspect, fill))
    return found


def load(path: str, shrink_to_width: int | None = 1152):
    """Open an image file. Returns (rgb array, shrink factor relative to the
    camera's full frame). Assumes the file is a full, uncropped camera frame or
    a shrunk copy of one."""
    img = Image.open(path).convert("RGB")
    if shrink_to_width and img.width > shrink_to_width:
        img = img.resize((shrink_to_width, round(img.height * shrink_to_width / img.width)),
                         Image.BILINEAR)
    return np.asarray(img), FULL_WIDTH_PX / img.width


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("image", nargs="+")
    ap.add_argument("--height", type=float, default=60.0, help="height above ground, m")
    ap.add_argument("--stats", action="store_true", help="print hue, sat, value ranges of --box")
    ap.add_argument("--box", nargs=4, type=int, metavar=("X0", "Y0", "X1", "Y1"))
    a = ap.parse_args(argv)
    for path in a.image:
        rgb, shrink = load(path)
        if a.stats:
            x0, y0, x1, y1 = a.box or (0, 0, rgb.shape[1], rgb.shape[0])
            hue, sat, val = rgb_to_hsv(rgb[y0:y1, x0:x1])
            for name, ch in (("hue", hue), ("sat", sat), ("val", val)):
                lo, mid, hi = np.percentile(ch, [5, 50, 95])
                print(f"{path} {name}: 5% {lo:.2f}  median {mid:.2f}  95% {hi:.2f}")
            continue
        cands = detect(rgb, a.height, shrink)
        print(f"{path}: {len(cands)} candidate(s)")
        for c in cands:
            print(f"   at ({c.x_px:.0f}, {c.y_px:.0f}) px, {c.area_m2:.1f} m2, "
                  f"aspect {c.aspect:.2f}, fill {c.fill:.2f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
