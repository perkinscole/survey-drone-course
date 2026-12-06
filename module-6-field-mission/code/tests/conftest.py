import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import make_synthetic  # noqa: E402

SITE_BBOX = (42.49, 42.51, -72.51, -72.49)


@pytest.fixture(scope="session")
def dataset(tmp_path_factory):
    """One SYNTHETIC dataset, with photos, shared by the tests."""
    out = tmp_path_factory.mktemp("synthetic")
    make_synthetic.make_dataset(str(out), seed=1, photos=True)
    return str(out)
