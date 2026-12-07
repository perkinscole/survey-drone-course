import copy
import os

import pytest

from sizing import sheet

import check_sheet
import glide_test
import hover_from_table
import plant_sheet_fault
import size_wing
import trade_study

CODE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DESIGNS = os.path.join(CODE, "designs")
DATA = os.path.join(CODE, "data")
GUESSES = os.path.join(DATA, "numbers_course_guesses.json")


def load(name):
    return sheet.load(os.path.join(DESIGNS, name))


def status(results, check_id):
    return {row[0]: row[1] for row in results}[check_id]


@pytest.mark.parametrize("name", ["review_sheet.json", "example_quadplane.json", "example_glider.json"])
def test_complete_sheets_pass(name):
    results = sheet.check(load(name))
    assert sheet.passed(results), sheet.format_results(results)


@pytest.mark.parametrize("name", ["fixed_wing.json", "hybrid.json", "glider.json"])
def test_templates_report_what_is_missing(name):
    design = load(os.path.join("templates", name))
    assert sheet.empty_fields(design)
    with pytest.raises(sheet.NotFilled):
        sheet.check(design)


def test_review_sheet_numbers():
    d = sheet.derive(load("review_sheet.json"))
    assert d["mass_sum_g"] == 1409
    assert d["stall_ms"] == pytest.approx(7.92, abs=0.02)
    assert d["static_margin"] == pytest.approx(0.10, abs=0.01)
    assert d["cruise_w"] == pytest.approx(48.6, abs=0.5)
    assert d["energy_margin_wh"] > 0


def test_quadplane_hover_numbers():
    d = sheet.derive(load("example_quadplane.json"))
    assert d["thrust_to_weight"] >= 2.0
    assert 0.2 < d["hover_efficiency"] < 0.8
    assert d["mission_wh"] == pytest.approx(d["hover_wh"] + d["cruise_w"] * d["cruise_time_s"] / 3600)


def test_every_planted_fault_fails_its_check():
    base = load("review_sheet.json")
    for group in plant_sheet_fault.FAULTS.values():
        for fault_id, _, check_id, apply in group:
            design = copy.deepcopy(base)
            apply(design)
            results = sheet.check(design)
            assert status(results, check_id) == "FAIL", fault_id
            assert not sheet.passed(results), fault_id


def test_plant_is_repeatable_and_fails(tmp_path):
    faulted, answers = plant_sheet_fault.plant(seed=5)
    again, answers_again = plant_sheet_fault.plant(seed=5)
    assert faulted == again and answers == answers_again
    assert len(answers) == 3
    assert not sheet.passed(sheet.check(faulted))
    sealed = tmp_path / "answer.sealed"
    plant_sheet_fault.seal(answers, str(sealed))
    assert "Center" not in sealed.read_text() and "Battery" not in sealed.read_text()
    assert [tuple(a) for a in plant_sheet_fault.unseal(str(sealed))] == answers


def test_plant_does_not_change_the_source():
    before = load("review_sheet.json")
    plant_sheet_fault.plant(seed=1)
    assert load("review_sheet.json") == before


def test_cg_behind_neutral_point_message():
    design = load("review_sheet.json")
    design["cg_aft_of_le_m"] = 0.13
    results = sheet.check(design)
    assert status(results, "C7") == "FAIL"
    assert "BEHIND" in dict((r[0], r[2]) for r in results)["C7"]


def test_stated_print_hides_derived_numbers():
    text = sheet.format_stated(load("review_sheet.json"))
    assert "Wing span" in text and "Static margin" not in text and "Aspect ratio" not in text


def test_check_sheet_exit_codes(capsys):
    assert check_sheet.main([os.path.join(DESIGNS, "review_sheet.json")]) == 0
    assert "RESULT: PASS" in capsys.readouterr().out
    assert check_sheet.main([os.path.join(DESIGNS, "templates", "fixed_wing.json")]) == 2
    assert "NOT READY" in capsys.readouterr().out
    assert check_sheet.main([os.path.join(DESIGNS, "example_quadplane.json"), "--markdown"]) == 0
    assert "**Result: PASS**" in capsys.readouterr().out


def test_trade_study_runs(capsys):
    trade_study.main(["--numbers", GUESSES])
    out = capsys.readouterr().out
    assert "Quadcopter" in out and "Fixed wing" in out and "course guesses" in out


def test_trade_study_quad_matches_module_3():
    n, _ = trade_study.load_numbers(GUESSES)
    quad = trade_study.quad_case(n, 60.0, 5.0, 8.0, 120.0)
    assert quad["minutes"] == pytest.approx(11.3, abs=0.1)
    assert quad["spacing_m"] == pytest.approx(28.6, abs=0.1)
    wing_c = trade_study.wing_case(load("review_sheet.json"), n["capture_time_s"])
    assert trade_study.flights(quad, 3) == 1
    assert trade_study.flights(quad, 30) > trade_study.flights(wing_c, 30)
    assert wing_c["equivalent_ld"] > 5 * quad["equivalent_ld"]


def test_size_wing_matches_review_sheet():
    r = size_wing.size(1409, 7.92, 1.0, 7.11, 12.0, 0.65, 0.5, 0.035, 0.04, 0.8, 4.0, 0.10)
    assert r["area_m2"] == pytest.approx(0.36, abs=0.005)
    assert r["span_m"] == pytest.approx(1.60, abs=0.02)
    assert r["cg_m"] == pytest.approx(0.082, abs=0.003)


def test_glide_test_on_synthetic_throws():
    throws = glide_test.read_throws(os.path.join(DATA, "glide_throws_SYNTHETIC.csv"))
    groups = glide_test.by_cg(throws)
    assert list(groups) == [18.0, 24.0, 30.0, 36.0]
    r = glide_test.reduce_group(groups[24.0], 14, 0.0252, 0.36)
    assert r["good"] == 5 and r["thrown"] == 6
    assert 4.5 < r["glide_ratio"] < 6.5
    assert 0.02 < r["cd0"] < 0.09
    with pytest.raises(ValueError):
        glide_test.reduce_group(groups[36.0], 14, 0.0252, 0.36)
    text = glide_test.report(throws, 14, 0.0252, 0.36)
    assert "no steady glide" in text


def test_hover_from_table_report():
    from sizing import propulsion
    table = propulsion.read_thrust_table(os.path.join(DATA, "thrust_table_SYNTHETIC.csv"))
    text = hover_from_table.report(table, 1933, 4, 0.254, 10.0, 90.0)
    assert "Thrust to weight" in text and "cannot keep" in text
    assert "cannot keep" not in hover_from_table.report(table, 1933, 6, 0.254, 10.0, 90.0)
