import pytest

from rocketlab import stability as st

FINS = dict(count=3, root=50, tip=30, span=40, sweep=25, le_from_nose=250)


def test_center_of_gravity_two_masses():
    assert st.center_of_gravity([(10, 0), (10, 100)]) == 50
    assert st.center_of_gravity([(30, 0), (10, 100)]) == 25
    with pytest.raises(ValueError):
        st.center_of_gravity([])


def test_adding_nose_weight_moves_cg_forward():
    base = [(40, 185), (16, 270)]
    assert st.center_of_gravity(base + [(5, 20)]) < st.center_of_gravity(base)


def test_nose_term():
    assert st.nose_term("cone", 90) == (2.0, pytest.approx(60.0))
    assert st.nose_term("ogive", 100) == (2.0, pytest.approx(46.6))
    with pytest.raises(ValueError):
        st.nose_term("blunt", 50)


def test_fin_term_hand_calculation():
    # Rectangular fin: root = tip = 40, span 40, no sweep, body 20.
    # mid chord line = span = 40. plain = 4*3*(40/20)^2 / (1 + sqrt(1 + (80/80)^2)) = 48 / 2.41421
    # interference = 1 + 10/50 = 1.2
    cn, x = st.fin_term(3, 40, 40, 40, 0, 200, 20)
    assert cn == pytest.approx(1.2 * 48 / (1 + 2 ** 0.5))
    # position: 200 + 0 + (80 - 1600/80)/6 = 210: the quarter chord of a rectangle
    assert x == pytest.approx(210.0)


def test_values_quoted_in_the_lessons():
    cn, x = st.fin_term(body_diameter=25, **FINS)
    assert cn == pytest.approx(15.44, abs=0.01) and x == pytest.approx(271.7, abs=0.05)
    cp, total = st.barrowman_cp("ogive", 70, 25, FINS)
    assert cp == pytest.approx(244.3, abs=0.05) and total == pytest.approx(17.44, abs=0.01)
    assert st.margin_calibers(198.2, cp, 25) == pytest.approx(1.84, abs=0.01)
    assert st.cutout_cp("ogive", 70, 230, 25, FINS) == pytest.approx(199.2, abs=0.05)


def test_bigger_fins_move_cp_back():
    small = st.barrowman_cp("ogive", 70, 25, dict(FINS, span=20))[0]
    big = st.barrowman_cp("ogive", 70, 25, dict(FINS, span=60))[0]
    assert small < st.barrowman_cp("ogive", 70, 25, FINS)[0] < big


def test_doubling_span_roughly_quadruples_plain_fin_force():
    a, _ = st.fin_term(3, 40, 40, 5, 0, 200, 200)   # tiny fins on a fat body: interference near 2 for both
    b, _ = st.fin_term(3, 40, 40, 10, 0, 200, 200)
    assert b / a == pytest.approx(4.0, rel=0.06)


def test_four_fins_give_four_thirds_of_three():
    three, x3 = st.fin_term(body_diameter=25, **FINS)
    four, x4 = st.fin_term(body_diameter=25, **dict(FINS, count=4))
    assert four / three == pytest.approx(4 / 3) and x3 == x4


def test_cp_is_scale_free_in_calibers():
    cp1, _ = st.barrowman_cp("ogive", 70, 25, FINS)
    big = {k: (v * 2 if k != "count" else v) for k, v in FINS.items()}
    cp2, _ = st.barrowman_cp("ogive", 140, 50, big)
    assert cp2 == pytest.approx(2 * cp1)


def test_cp_lies_between_nose_and_fin_terms():
    cp, _ = st.barrowman_cp("cone", 80, 25, FINS)
    assert st.nose_term("cone", 80)[1] < cp < st.fin_term(body_diameter=25, **FINS)[1]


def test_margin_sign():
    assert st.margin_calibers(200, 250, 25) == 2.0
    assert st.margin_calibers(250, 200, 25) == -2.0


def test_cutout_is_forward_of_barrowman_for_a_normal_rocket():
    assert st.cutout_cp("ogive", 70, 230, 25, FINS) < st.barrowman_cp("ogive", 70, 25, FINS)[0]


def test_bad_fin_inputs():
    with pytest.raises(ValueError):
        st.fin_term(5, 50, 30, 40, 25, 250, 25)
    with pytest.raises(ValueError):
        st.fin_term(3, 50, 30, 0, 25, 250, 25)
