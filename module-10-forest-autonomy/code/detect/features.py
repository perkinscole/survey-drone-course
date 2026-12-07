"""Turn one image tile into a short list of numbers a classifier can use.

A tile is a numpy array of shape (height, width, 3), red, green, blue,
values 0 to 255. Two kinds of feature:

  color    what share of the light is red, green or blue, and two indices
           built from those shares
  texture  how much the brightness varies inside the tile, and in which
           direction

Standing dead reed is tan and streaky. Flattened marsh grass is tan and
smooth. Water is dark. Color alone cannot split the first two.
"""

import numpy as np

FEATURE_NAMES = [
    "red_share", "green_share", "blue_share",
    "excess_green",      # 2g - r - b on the shares. High for live green plants
    "red_blue_index",    # (R - B) / (R + B). High for tan and brown
    "brightness",        # mean of R, G, B, 0 to 1. Changes with the light!
    "texture",           # standard deviation of brightness, divided by brightness
    "edges_across",      # mean brightness step between side by side pixels
    "edges_along",       # mean brightness step between pixels above and below
]


def tile_features(tile):
    t = np.asarray(tile, dtype=float)
    r, g, b = t[..., 0].mean(), t[..., 1].mean(), t[..., 2].mean()
    total = r + g + b + 1e-9
    rs, gs, bs = r / total, g / total, b / total
    gray = t.mean(axis=2) / 255.0
    bright = float(gray.mean())
    scale = bright + 1e-9
    return np.array([
        rs, gs, bs,
        2 * gs - rs - bs,
        (r - b) / (r + b + 1e-9),
        bright,
        float(gray.std()) / scale,
        float(np.abs(np.diff(gray, axis=1)).mean()) / scale,
        float(np.abs(np.diff(gray, axis=0)).mean()) / scale,
    ])


def features(tiles):
    """Feature table for a stack of tiles, shape (N, len(FEATURE_NAMES))."""
    return np.array([tile_features(t) for t in tiles])
