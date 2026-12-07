from datetime import date

import pytest

from jungle_reqs import rates as r


def test_months_between_full_year():
    assert r.months_between(date(2024, 1, 1), date(2024, 12, 31)) == pytest.approx(12.0, abs=0.05)


def test_months_between_rejects_reversed():
    with pytest.raises(ValueError):
        r.months_between(date(2025, 2, 1), date(2025, 1, 1))


def test_per_month():
    assert r.per_month(119, 12) == pytest.approx(9.92, abs=0.01)
    assert r.per_month(252, 7) == pytest.approx(36.0)


def test_ratio():
    assert r.ratio(36, 9) == 4


def test_percent_increase_and_factor():
    assert r.percent_increase(100, 545) == pytest.approx(445)
    assert r.factor_from_percent_increase(445) == pytest.approx(5.45)
    assert r.factor_from_percent_increase(100) == 2


def test_bad_inputs():
    with pytest.raises(ValueError):
        r.per_month(10, 0)
    with pytest.raises(ValueError):
        r.percent_increase(0, 5)
