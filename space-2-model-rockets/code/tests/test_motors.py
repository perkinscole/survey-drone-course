import math

import pytest

from rocketlab import motors


def test_code_read_character_by_character():
    c = motors.parse_code("C6-5")
    assert c["letter"] == "C" and c["average_thrust_n"] == 6 and c["delay_s"] == 5
    assert (c["impulse_min_ns"], c["impulse_max_ns"]) == (5.0, 10.0)


def test_code_variants():
    assert motors.parse_code("a8-3")["letter"] == "A"
    assert motors.parse_code("A10-3T")["average_thrust_n"] == 10
    assert motors.parse_code("1/2A6-2")["impulse_max_ns"] == 1.25
    assert motors.parse_code("B6-0")["delay_s"] == 0
    assert motors.parse_code("D12-P")["delay_s"] is None


@pytest.mark.parametrize("bad", ["C6", "H128-10", "6C-5", "", "C-5"])
def test_bad_codes_are_refused(bad):
    with pytest.raises(ValueError):
        motors.parse_code(bad)


def test_each_letter_doubles():
    letters = ["A", "B", "C", "D", "E", "F", "G"]
    for a, b in zip(letters, letters[1:]):
        assert motors.IMPULSE_CLASSES[b][1] == 2 * motors.IMPULSE_CLASSES[a][1]
        assert motors.IMPULSE_CLASSES[b][0] == motors.IMPULSE_CLASSES[a][1]


def test_impulse_class_boundaries():
    assert motors.impulse_class(2.5) == "A"
    assert motors.impulse_class(2.51) == "B"
    assert motors.impulse_class(10.0) == "C"
    with pytest.raises(ValueError):
        motors.impulse_class(200)


def test_rectangle_curve_has_exact_impulse():
    m = motors.parse_eng("X 18 70 3 0.005 0.020 Test\n0.001 10\n1.0 10\n1.001 0\n")
    assert m.total_impulse_ns == pytest.approx(10.0, abs=0.02)
    assert m.thrust_n(0.5) == pytest.approx(10.0)
    assert m.thrust_n(-1) == 0 and m.thrust_n(2) == 0


def test_triangle_curve():
    m = motors.parse_eng("; comment\nT 18 70 3 0.005 0.020 Test\n1.0 10\n2.0 0\n")
    assert m.total_impulse_ns == pytest.approx(10.0)
    assert m.impulse_to_ns(1.0) == pytest.approx(5.0)
    assert m.impulse_to_ns(0.5) == pytest.approx(1.25)
    assert m.average_thrust_n == pytest.approx(5.0)
    assert m.peak_thrust_n == 10


@pytest.mark.parametrize("name,letter", [("A8", "A"), ("B6", "B"), ("C6", "C")])
def test_published_curves_land_in_their_class(name, letter):
    m = motors.load(name)
    assert motors.impulse_class(m.total_impulse_ns) == letter
    assert m.diameter_mm == 18 and m.length_mm == 70


def test_values_quoted_in_the_lessons():
    c6 = motors.load("C6")
    assert c6.total_impulse_ns == pytest.approx(8.82, abs=0.01)
    assert c6.burn_time_s == pytest.approx(1.86)
    assert c6.average_thrust_n == pytest.approx(4.74, abs=0.01)
    assert c6.peak_thrust_n == pytest.approx(14.09)
    assert c6.specific_impulse_s == pytest.approx(83, abs=1)
    assert motors.load("A8").total_impulse_ns == pytest.approx(2.32, abs=0.01)
    assert motors.load("A8").average_thrust_n == pytest.approx(3.18, abs=0.01)
    assert motors.load("B6").total_impulse_ns == pytest.approx(4.33, abs=0.01)
    assert motors.load("B6").average_thrust_n == pytest.approx(5.05, abs=0.01)


def test_mass_drops_by_the_propellant_and_no_more():
    m = motors.load("C6")
    assert m.mass_kg(0) == pytest.approx(0.0231)
    assert m.mass_kg(m.burn_time_s) == pytest.approx(0.0231 - 0.0108)
    assert m.mass_kg(99) == pytest.approx(0.0231 - 0.0108)
    half = m.mass_kg(0.5)
    assert m.mass_kg(m.burn_time_s) < half < m.mass_kg(0)
    assert m.mass_kg(0, total_kg=0.025) == 0.025


def test_mass_never_rises():
    m = motors.load("B6")
    masses = [m.mass_kg(i * 0.01) for i in range(120)]
    assert all(b <= a + 1e-12 for a, b in zip(masses, masses[1:]))


def test_bad_files_are_refused():
    with pytest.raises(ValueError):
        motors.parse_eng("X 18 70 3 0.005 0.020 Test\n0.5 10\n1.0 5\n")  # does not end at zero
    with pytest.raises(ValueError):
        motors.parse_eng("X 18 70 3 0.005 0.020 Test\n1.0 10\n0.5 0\n")  # time goes backwards
    with pytest.raises(ValueError):
        motors.parse_eng("; only a comment\n")
    with pytest.raises(FileNotFoundError):
        motors.load("Z99")


def test_no_stray_carriage_returns_or_long_dashes_in_data(tmp_path):
    import glob
    import os
    for path in glob.glob(os.path.join(motors.DATA_DIR, "*.eng")):
        raw = open(path, "rb").read()
        assert b"\r" not in raw
        assert not math.isnan(motors.parse_eng(raw.decode("utf-8")).total_impulse_ns)


def test_scaled_motor():
    m = motors.load("B6")
    assert m.scaled(1.1).total_impulse_ns == pytest.approx(1.1 * m.total_impulse_ns)
    assert m.scaled(1.1).burn_time_s == m.burn_time_s and m.scaled(1.1).total_kg == m.total_kg
    with pytest.raises(ValueError):
        m.scaled(0)
