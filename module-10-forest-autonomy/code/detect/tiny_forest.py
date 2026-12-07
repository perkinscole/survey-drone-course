"""A small random forest classifier in plain numpy, for two classes (0, 1).

A decision tree asks a chain of yes or no questions ("is texture above
0.21?") chosen to split the training tiles into purer groups. A random
forest trains many trees, each on a random resample of the tiles and a
random subset of the features, and lets them vote. It is the method several
published reed mapping studies used alongside object-based methods.

This is a teaching implementation: short and slow. scikit-learn's
RandomForestClassifier does the same job faster. See detect/README notes in
the module's code/README.md.
"""

import numpy as np


def _gini(y):
    if len(y) == 0:
        return 0.0
    p = y.mean()
    return 2.0 * p * (1.0 - p)


class Tree:
    def __init__(self, max_depth=6, min_leaf=3, n_try=None, rng=None):
        self.max_depth, self.min_leaf, self.n_try = max_depth, min_leaf, n_try
        self.rng = rng or np.random.default_rng(0)

    def fit(self, X, y):
        self.root = self._grow(X, y, 0)
        return self

    def _grow(self, X, y, depth):
        if depth >= self.max_depth or len(y) < 2 * self.min_leaf or y.min() == y.max():
            return float(y.mean())
        n_feat = X.shape[1]
        k = self.n_try or max(1, int(np.sqrt(n_feat)))
        best = None
        for f in self.rng.choice(n_feat, size=k, replace=False):
            for thr in np.unique(np.quantile(X[:, f], np.linspace(0.1, 0.9, 9))):
                left = X[:, f] <= thr
                nl = int(left.sum())
                if nl < self.min_leaf or len(y) - nl < self.min_leaf:
                    continue
                score = (nl * _gini(y[left]) + (len(y) - nl) * _gini(y[~left])) / len(y)
                if best is None or score < best[0]:
                    best = (score, f, thr, left)
        if best is None:
            return float(y.mean())
        _, f, thr, left = best
        return (int(f), float(thr), self._grow(X[left], y[left], depth + 1),
                self._grow(X[~left], y[~left], depth + 1))

    def _one(self, node, x):
        while not isinstance(node, float):
            node = node[2] if x[node[0]] <= node[1] else node[3]
        return node

    def predict_proba(self, X):
        return np.array([self._one(self.root, x) for x in X])


class TinyForest:
    def __init__(self, n_trees=25, max_depth=6, min_leaf=3, seed=0):
        self.n_trees, self.max_depth, self.min_leaf, self.seed = n_trees, max_depth, min_leaf, seed

    def fit(self, X, y):
        X = np.asarray(X, dtype=float)
        y = np.asarray(y, dtype=float)
        rng = np.random.default_rng(self.seed)
        self.trees = []
        for _ in range(self.n_trees):
            idx = rng.integers(0, len(y), len(y))
            self.trees.append(Tree(self.max_depth, self.min_leaf, rng=rng).fit(X[idx], y[idx]))
        return self

    def predict_proba(self, X):
        """Share of trees' votes for class 1 (reed), 0 to 1."""
        X = np.asarray(X, dtype=float)
        return np.mean([t.predict_proba(X) for t in self.trees], axis=0)

    def predict(self, X, threshold=0.5):
        return (self.predict_proba(X) >= threshold).astype(int)
