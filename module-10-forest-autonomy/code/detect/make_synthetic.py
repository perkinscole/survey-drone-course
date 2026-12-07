"""Make the module's SYNTHETIC tile set: small made-up images that stand in
for tiles cut from survey photos, until you have your own.

Nothing here was photographed. The set is built to have the three properties
that make real survey data hard to score honestly:

1. Tiles come from a few SITES (blocks). Each site has its own light:
   brighter or duller, warmer or cooler.
2. Inside a site, tiles come from a few PATCHES. Tiles cut from one patch
   look almost the same as each other.
3. One class is a look-alike: flattened marsh grass has the color of
   standing reed, and only texture separates them. Texture varies from
   patch to patch too: a thin young reed stand is barely streakier than
   rough flattened grass.

Classes: reed (label 1), and three kinds of not reed (label 0): flattened
grass, open water, brush.

    python3 -m detect.make_synthetic out.npz     (optional: save the set)
"""

import sys

import numpy as np

TILE = 24
KINDS = ("reed", "flat_grass", "water", "brush")
BASE = {  # mean color (R, G, B), stripe strength, speckle strength
    "reed": ((176, 150, 104), 20.0, 10.0),
    "flat_grass": ((168, 146, 106), 8.0, 9.0),
    "water": ((62, 74, 84), 2.0, 5.0),
    "brush": ((118, 104, 82), 12.0, 22.0),
}


def _tile(rng, kind, patch_shift, gain, cast, stem_scale):
    color, stripes, speckle = BASE[kind]
    stripes = stripes * stem_scale
    img = np.empty((TILE, TILE, 3))
    cols = rng.normal(0.0, stripes, TILE)        # stems seen from above: streaks along one axis
    noise = rng.normal(0.0, speckle, (TILE, TILE))
    for c in range(3):
        img[..., c] = color[c] + patch_shift[c] + cols[None, :] + noise
    img = img * gain * cast
    return np.clip(img, 0, 255).astype(np.uint8)


def make_tiles(seed=10, n_blocks=8, patches_per_block=8, tiles_per_patch=12):
    """Returns tiles (N, 24, 24, 3) uint8, labels (N,), blocks (N,),
    patches (N,), kinds (N,) as index into KINDS."""
    rng = np.random.default_rng(seed)
    tiles, labels, blocks, patches, kinds = [], [], [], [], []
    patch_id = 0
    for b in range(n_blocks):
        gain = rng.uniform(0.60, 1.35)                      # this site's light level
        cast = np.array([rng.uniform(0.92, 1.08), 1.0, rng.uniform(0.92, 1.08)])  # warm or cool
        for p in range(patches_per_block):
            kind = KINDS[p % len(KINDS)]
            shift = rng.normal(0.0, 9.0, 3)                 # this patch's own shade
            stems = rng.uniform(0.45, 1.6)                  # thin young stand or thick old one
            for _ in range(tiles_per_patch):
                tiles.append(_tile(rng, kind, shift, gain, cast, stems))
                labels.append(1 if kind == "reed" else 0)
                blocks.append(b)
                patches.append(patch_id)
                kinds.append(KINDS.index(kind))
            patch_id += 1
    return (np.array(tiles), np.array(labels), np.array(blocks), np.array(patches), np.array(kinds))


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "synthetic_tiles.npz"
    t, y, b, p, k = make_tiles()
    np.savez_compressed(out, tiles=t, labels=y, blocks=b, patches=p, kinds=k)
    print(f"wrote {out}: {len(y)} tiles, {int(y.sum())} reed, {len(set(b))} sites")
