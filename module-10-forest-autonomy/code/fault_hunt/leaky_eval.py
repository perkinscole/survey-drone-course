"""Build Session B, fault 3. A scoring script that reports a wonderful
result. One line is wrong. Find it, fix it, and run:

    python3 -m fault_hunt.leaky_eval
    LEARNER=1 python3 -m pytest tests/test_fault_hunt.py -q
"""

import numpy as np

from detect.evaluate import precision_recall
from detect.features import features
from detect.make_synthetic import make_tiles
from detect.tiny_forest import TinyForest


def score(seed=0):
    tiles, y, blocks, _, _ = make_tiles()
    X = features(tiles)
    pred = np.zeros(len(y), dtype=int)
    for b in sorted(set(blocks.tolist())):
        test = blocks == b
        train = ~test
        model = TinyForest(seed=seed).fit(X, y)
        pred[test] = model.predict(X[test])
    return precision_recall(y, pred)


if __name__ == "__main__":
    p, r, tp, fp, fn = score()
    print(f"Held-out sites: precision {p:.2f}, recall {r:.2f} (hits {tp}, false alarms {fp}, misses {fn})")
