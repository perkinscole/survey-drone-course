import csv
import os

import numpy as np
import pytest

from detect.evaluate import (load_labeled_tiles, location_split_score, main,
                             precision_recall, random_split_score)
from detect.features import FEATURE_NAMES, features, tile_features
from detect.make_synthetic import KINDS, make_tiles
from detect.tiny_forest import TinyForest, Tree


def test_precision_and_recall_from_counts():
    y_true = [1, 1, 1, 1, 0, 0, 0, 0, 0, 0]
    y_pred = [1, 1, 1, 0, 1, 0, 0, 0, 0, 0]
    p, r, tp, fp, fn = precision_recall(y_true, y_pred)
    assert (tp, fp, fn) == (3, 1, 1)
    assert p == 0.75 and r == 0.75
    p, r, *_ = precision_recall([0, 0], [0, 0])
    assert np.isnan(p) and np.isnan(r)


def test_features_have_names_and_ignore_light_level_where_they_should():
    rng = np.random.default_rng(0)
    tile = rng.integers(60, 120, (24, 24, 3)).astype(np.uint8)
    a, b = tile_features(tile), tile_features((tile * 1.5).astype(np.uint8))
    assert len(a) == len(FEATURE_NAMES)
    i = FEATURE_NAMES.index
    assert b[i("brightness")] > a[i("brightness")] * 1.4
    for name in ("red_share", "excess_green", "texture", "edges_across"):
        assert abs(a[i(name)] - b[i(name)]) < 0.03, name


def test_reed_is_streakier_than_flat_grass_and_same_color():
    tiles, y, blocks, patches, kinds = make_tiles()
    X = features(tiles)
    reed, flat, water = (X[kinds == KINDS.index(k)] for k in ("reed", "flat_grass", "water"))
    i = FEATURE_NAMES.index
    assert reed[:, i("edges_across")].mean() > 1.5 * flat[:, i("edges_across")].mean()
    assert abs(reed[:, i("red_blue_index")].mean() - flat[:, i("red_blue_index")].mean()) < 0.08
    assert water[:, i("red_blue_index")].mean() < 0.0


def test_tree_and_forest_learn_a_simple_rule():
    rng = np.random.default_rng(1)
    X = rng.uniform(0, 1, (300, 4))
    y = (X[:, 2] > 0.6).astype(int)
    assert (Tree(n_try=4).fit(X, y.astype(float)).predict_proba(X).round() == y).mean() > 0.97
    model = TinyForest(n_trees=15).fit(X[:200], y[:200])
    assert (model.predict(X[200:]) == y[200:]).mean() > 0.9


def test_random_split_flatters_and_location_split_does_not():
    tiles, y, blocks, _, _ = make_tiles()
    X = features(tiles)
    pr, rr, *_ = random_split_score(X, y)
    (pl, rl, *_), per, pred = location_split_score(X, y, blocks)
    assert pr > 0.95 and rr > 0.95
    assert pl < pr - 0.08
    assert rl < rr - 0.08
    assert len(per) == 8 and len(pred) == len(y)


def test_location_split_needs_two_places():
    tiles, y, blocks, _, _ = make_tiles(n_blocks=1)
    with pytest.raises(ValueError):
        location_split_score(features(tiles), y, blocks)


def test_photo_path_end_to_end(tmp_path, capsys):
    pytest.importorskip("PIL")
    from detect.make_demo_photos import make
    from detect.predict import mark
    from detect.tile_photos import cut

    make(str(tmp_path / "demo"))
    work = tmp_path / "work"
    made, labels = cut(str(tmp_path / "demo" / "photos"), str(work), tile=24, every=1)
    assert made == 4 * 80
    # A second run adds nothing: photos already in the file are skipped.
    assert cut(str(tmp_path / "demo" / "photos"), str(work), tile=24, every=1)[0] == 0
    truth = dict(csv.reader(open(tmp_path / "demo" / "truth.csv")))
    rows = list(csv.DictReader(open(labels)))
    assert all(r["label"] == "" for r in rows)
    for k, r in enumerate(rows):
        r["label"] = truth[os.path.basename(r["tile"])]
        if k % 40 == 0:
            r["label"] = ""          # an unsure tile, left empty
        if k % 25 == 1:
            r["source"] = "ground"
    with open(labels, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    tiles, y, blocks, names, sources = load_labeled_tiles(labels)
    assert len(y) == 320 - 8 and names == ["site0", "site1", "site2", "site3"]
    assert (sources == "ground").sum() >= 10
    assert main(["--labels", labels]) == 0
    out = capsys.readouterr().out
    assert "LOCATION SPLIT" in out and "GROUND CHECK" in out
    hits, n, area = mark(labels, str(tmp_path / "demo" / "photos" / "site0.png"), str(tmp_path / "m.png"), tile=24)
    assert n == 80 and 10 <= hits <= 30          # truth is 20 reed tiles
    assert os.path.exists(tmp_path / "m.png")
