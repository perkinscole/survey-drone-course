import pytest

from jungle_reqs import detect as d


def test_pixel_area():
    assert d.pixel_area_ha(250) == pytest.approx(6.25)
    assert d.pixel_area_ha(30) == pytest.approx(0.09)
    assert d.pixel_area_ha(100) == pytest.approx(1.0)


def test_side_of_square():
    assert d.side_of_square_m(1) == pytest.approx(100)
    assert d.side_of_square_m(25) == pytest.approx(500)


def test_pixels_across():
    assert d.pixels_across(100, 250) == pytest.approx(0.4)
    assert d.pixels_across(500, 250) == pytest.approx(2.0)
    assert d.pixels_across(2, 0.0177) == pytest.approx(113, abs=0.5)


def test_smallest_clearing():
    # two coarse pixels across is a 25 ha square
    assert d.smallest_square_clearing_ha(250, 2) == pytest.approx(25)


def test_stack_table_order_and_values():
    rows = d.stack_table({"coarse": 250, "medium": 30, "aircraft": 0.0177}, 1)
    assert [r[0] for r in rows] == ["coarse", "medium", "aircraft"]
    assert rows[1][2] == pytest.approx(3.33, abs=0.01)


def test_bad_inputs():
    with pytest.raises(ValueError):
        d.pixel_area_ha(0)
    with pytest.raises(ValueError):
        d.smallest_square_clearing_ha(30, 0)
