"""Train the reed classifier and score it two ways.

    python3 -m detect.evaluate                      synthetic tile set
    python3 -m detect.evaluate --labels labels.csv  your own labeled tiles

Two scores are printed:

  RANDOM SPLIT    tiles are shuffled and 30% held back for the test. Tiles
                  from the same patch of ground land on both sides.
  LOCATION SPLIT  whole sites (blocks) are held back, one at a time. Every
                  test tile comes from ground the classifier never saw.

The location split is the honest one. The gap between the two is how much
the random split flattered you.

Precision: of the tiles called reed, the share that are reed.
Recall:    of the tiles that are reed, the share that were called reed.
"""

import argparse
import csv
import os
import sys

import numpy as np

from .features import FEATURE_NAMES, features
from .make_synthetic import make_tiles
from .tiny_forest import TinyForest


def precision_recall(y_true, y_pred):
    """Returns (precision, recall, tp, fp, fn). A ratio with nothing to
    divide by is reported as nan."""
    y_true, y_pred = np.asarray(y_true), np.asarray(y_pred)
    tp = int(np.sum((y_pred == 1) & (y_true == 1)))
    fp = int(np.sum((y_pred == 1) & (y_true == 0)))
    fn = int(np.sum((y_pred == 0) & (y_true == 1)))
    precision = tp / (tp + fp) if tp + fp else float("nan")
    recall = tp / (tp + fn) if tp + fn else float("nan")
    return precision, recall, tp, fp, fn


def random_split_score(X, y, test_fraction=0.3, seed=0, drop=None):
    rng = np.random.default_rng(seed)
    order = rng.permutation(len(y))
    n_test = int(round(test_fraction * len(y)))
    test, train = order[:n_test], order[n_test:]
    cols = [i for i in range(X.shape[1]) if drop is None or i not in drop]
    model = TinyForest(seed=seed).fit(X[train][:, cols], y[train])
    return precision_recall(y[test], model.predict(X[test][:, cols]))


def location_split_score(X, y, blocks, seed=0, drop=None):
    """Leave one block out, in turn. Returns the pooled score and a per
    block list of (block, precision, recall, tiles)."""
    cols = [i for i in range(X.shape[1]) if drop is None or i not in drop]
    pred = np.zeros(len(y), dtype=int)
    per = []
    for b in sorted(set(blocks.tolist())):
        test = blocks == b
        if test.all():
            raise ValueError("only one block: a location split needs tiles from at least two places")
        model = TinyForest(seed=seed).fit(X[~test][:, cols], y[~test])
        pred[test] = model.predict(X[test][:, cols])
        p, r, *_ = precision_recall(y[test], pred[test])
        per.append((b, p, r, int(test.sum())))
    return precision_recall(y, pred), per, pred


def load_labeled_tiles(labels_csv):
    """Read the labels file written by detect.tile_photos and filled in by
    you. Rows with an empty label are skipped. Returns tiles, labels,
    blocks (as integers), block names, sources."""
    from PIL import Image  # only needed for real photos

    base = os.path.dirname(os.path.abspath(labels_csv))
    tiles, labels, block_names, sources = [], [], [], []
    with open(labels_csv, newline="") as f:
        for r in csv.DictReader(f):
            lab = (r.get("label") or "").strip()
            if lab not in ("0", "1"):
                continue
            tiles.append(np.array(Image.open(os.path.join(base, r["tile"])).convert("RGB")))
            labels.append(int(lab))
            block_names.append(r["block"])
            sources.append((r.get("source") or "map").strip() or "map")
    if not tiles:
        raise ValueError(f"{labels_csv}: no rows with label 0 or 1")
    names = sorted(set(block_names))
    blocks = np.array([names.index(b) for b in block_names])
    return tiles, np.array(labels), blocks, names, np.array(sources)


def _line(name, score):
    p, r, tp, fp, fn = score
    return f"{name:<16} precision {p:5.2f}   recall {r:5.2f}   (hits {tp}, false alarms {fp}, misses {fn})"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--labels", help="labels.csv from detect.tile_photos, with the label column filled in")
    ap.add_argument("--no-brightness", action="store_true", help="leave the brightness feature out")
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args(argv)

    if a.labels:
        tiles, y, blocks, names, sources = load_labeled_tiles(a.labels)
        print(f"{a.labels}: {len(y)} labeled tiles, {int(y.sum())} reed, {len(names)} blocks")
    else:
        tiles, y, blocks, _, _ = make_tiles()
        names = [f"site {b}" for b in sorted(set(blocks.tolist()))]
        sources = np.array(["map"] * len(y))
        print(f"SYNTHETIC tile set: {len(y)} tiles, {int(y.sum())} reed, {len(names)} sites")
    X = features(tiles)
    drop = {FEATURE_NAMES.index("brightness")} if a.no_brightness else None

    print(_line("RANDOM SPLIT", random_split_score(X, y, seed=a.seed, drop=drop)))
    pooled, per, pred = location_split_score(X, y, blocks, seed=a.seed, drop=drop)
    print(_line("LOCATION SPLIT", pooled))
    print("\nBy held-out block:")
    for b, p, r, n in per:
        print(f"  {names[b]:<24} tiles {n:4d}   precision {p:5.2f}   recall {r:5.2f}")
    ground = sources == "ground"
    if ground.any():
        print("\nAgainst the ground check only (the tiles you confirmed standing on the bank):")
        print(_line("GROUND CHECK", precision_recall(y[ground], pred[ground])))
        print(f"  {int(ground.sum())} tiles. With so few, one tile moves the score a long way. Report the counts.")
    else:
        print("\nNo rows marked source=ground. Labels made by looking at the map are an observer's opinion.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
