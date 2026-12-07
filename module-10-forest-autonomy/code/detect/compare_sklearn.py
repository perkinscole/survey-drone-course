"""Optional. Score scikit-learn's RandomForestClassifier with the same two
splits as detect.evaluate, to see that the teaching forest is not the reason
for the gap between them.

    pip install scikit-learn
    python3 -m detect.compare_sklearn                 synthetic set
    python3 -m detect.compare_sklearn --labels labels.csv
"""

import argparse
import sys

import numpy as np

from .evaluate import load_labeled_tiles, precision_recall
from .features import features
from .make_synthetic import make_tiles


def scores(X, y, blocks, seed=0):
    from sklearn.ensemble import RandomForestClassifier

    rng = np.random.default_rng(seed)
    order = rng.permutation(len(y))
    n_test = int(round(0.3 * len(y)))
    test, train = order[:n_test], order[n_test:]
    m = RandomForestClassifier(n_estimators=100, random_state=seed).fit(X[train], y[train])
    rand = precision_recall(y[test], m.predict(X[test]))
    pred = np.zeros(len(y), dtype=int)
    for b in sorted(set(blocks.tolist())):
        t = blocks == b
        pred[t] = RandomForestClassifier(n_estimators=100, random_state=seed).fit(X[~t], y[~t]).predict(X[t])
    return rand, precision_recall(y, pred)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--labels")
    a = ap.parse_args(argv)
    try:
        import sklearn  # noqa: F401
    except ImportError:
        print("scikit-learn is not installed. Run: pip install scikit-learn")
        return 2
    if a.labels:
        tiles, y, blocks, _, _ = load_labeled_tiles(a.labels)
    else:
        tiles, y, blocks, _, _ = make_tiles()
    rand, loc = scores(features(tiles), y, blocks)
    print(f"scikit-learn random forest, 100 trees, {len(y)} tiles")
    print(f"RANDOM SPLIT     precision {rand[0]:.2f}   recall {rand[1]:.2f}")
    print(f"LOCATION SPLIT   precision {loc[0]:.2f}   recall {loc[1]:.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
