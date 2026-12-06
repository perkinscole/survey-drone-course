"""Detector tests on the synthetic images. They test the code path only."""
import os

import numpy as np
import pytest

from detector import make_synthetic_images as synth
from detector import tarp_detector as td

SAMPLES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "samples")
IMAGES = synth.build()
SHRINK = 4.0


def test_gsd_matches_aircraft_md():
    assert td.ground_sample_distance(60.0) == pytest.approx(0.0177, abs=0.0002)
    assert td.ground_sample_distance(60.0, 4) == pytest.approx(synth.GSD_M)


def test_hsv_known_colors():
    px = np.array([[[255, 0, 0], [0, 255, 0], [0, 0, 255], [128, 128, 128]]], dtype=np.uint8)
    hue, sat, val = td.rgb_to_hsv(px)
    assert list(np.round(hue[0][:3])) == [0, 120, 240]
    assert sat[0][3] == 0 and val[0][3] == pytest.approx(128 / 255)


@pytest.mark.parametrize("name", [n for n in IMAGES if n.startswith("pos_")])
def test_finds_tarp(name):
    cands = td.detect(IMAGES[name], 60.0, SHRINK)
    assert len(cands) == 1
    assert 3.0 <= cands[0].area_m2 <= 5.0


@pytest.mark.parametrize("name", [n for n in IMAGES if n.startswith("neg_")])
def test_no_candidate_on_negatives(name):
    assert td.detect(IMAGES[name], 60.0, SHRINK) == []


def test_tarp_position():
    c = td.detect(IMAGES["pos_grass.jpg"], 60.0, SHRINK)[0]
    assert abs(c.x_px - 400) < 6 and abs(c.y_px - 300) < 6


def test_known_false_positive_is_documented_not_hidden():
    # A brown mound the size of the tarp passes. This test exists so nobody
    # "fixes" it by accident and then believes the detector knows what a tarp is.
    assert len(td.detect(IMAGES["hard_brown_mound_tarp_sized.jpg"], 60.0, SHRINK)) == 1


def test_wrong_height_breaks_the_size_filter():
    # Same photo, but told it was taken from 120 m: the tarp now measures
    # 4 times the area and is rejected. Height must come from the log.
    assert td.detect(IMAGES["pos_grass.jpg"], 120.0, SHRINK) == []


def test_sample_files_match_generator_and_load():
    for name in IMAGES:
        path = os.path.join(SAMPLES, name)
        assert os.path.exists(path), "run: python3 -m detector.make_synthetic_images"
    rgb, shrink = td.load(os.path.join(SAMPLES, "pos_grass.jpg"))
    assert shrink == pytest.approx(4.0)
    assert len(td.detect(rgb, 60.0, shrink)) == 1      # survives JPEG compression
    rgb, shrink = td.load(os.path.join(SAMPLES, "neg_grass.jpg"))
    assert td.detect(rgb, 60.0, shrink) == []
