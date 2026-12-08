import os

import pytest

from conftest import DATA

import cluster_report
import ignition_odds
import motor_out as motor_out_tool
import progression as progression_tool
import stack_sheet
import trade_study

STACKS = os.path.join(DATA, "stacks")
S = lambda name: os.path.join(STACKS, name)


def test_ignition_odds_tool(capsys):
    assert ignition_odds.main(["--p", "0.98", "--n", "7"])["p_all"] == pytest.approx(0.868, abs=0.001)
    assert ignition_odds.main(["--stages", "7", "3", "--p", "0.98", "--p-staging", "0.95"])["p_flight"] == pytest.approx(0.744, abs=0.001)
    assert ignition_odds.main(["--trials", "30"])["failure_bound"] == pytest.approx(0.095, abs=0.001)
    assert ignition_odds.main(["--target", "0.95", "--n", "7"])["p_needed"] == pytest.approx(0.9927, abs=0.0001)
    out = capsys.readouterr().out
    assert "86.8%" in out and "74.4%" in out and "rule of three" in out and "99.27%" in out
    with pytest.raises(SystemExit):
        ignition_odds.main([])


def test_cluster_report_tool(capsys):
    r = cluster_report.main(["--motor", "B6-4", "--count", "3", "--layout", "triangle", "--pitch-mm", "21"])
    assert r["moment_nm"] == pytest.approx(0.061, abs=0.001) and r["offset_mm"] == pytest.approx(6.1, abs=0.1)
    out = capsys.readouterr().out
    assert "12.98 N s" in out and "class D" in out and "42.2 mm" in out
    r = cluster_report.main(["--motor", "C6-5", "--count", "10", "--propellant-g", "12.48"])
    assert r["is_model_by_motors"] and "Headroom to 125 g: 0.2 g" in capsys.readouterr().out
    r = cluster_report.main(["--motor", "D12-5", "--count", "10"])
    out = capsys.readouterr().out
    assert not r["is_model_by_motors"] and "OVER A LIMIT" in out and "211.0 g" in out


def test_stack_sheet_tool(capsys):
    stack_sheet.main([S("example-two-stage.json")])
    out = capsys.readouterr().out
    assert "Checks failed: 3" in out and "margin 1.89" in out and "peak altitude 208 m" in out
    stack_sheet.main([S("ten-a-7-3.json"), "--no-checks"])
    out = capsys.readouterr().out
    assert "Checks failed" not in out and "7 + 3 = 10" in out and "upper stage fails to light" in out


def test_motor_out_tool(capsys):
    r = motor_out_tool.main([S("example-cluster-3.json")])
    out = capsys.readouterr().out
    assert "0.061 N m" in out and "at 15 m/s     8.3 degrees" in out
    assert abs(r["one_out"]["tilt_at_burnout_deg"]) == pytest.approx(8.0, abs=0.7)
    r2 = motor_out_tool.main([S("example-cluster-3.json"), "--rod-m", "1.8"])
    assert abs(r2["one_out"]["tilt_at_burnout_deg"]) < abs(r["one_out"]["tilt_at_burnout_deg"])
    with pytest.raises(SystemExit):
        motor_out_tool.main([S("example-two-stage.json")])


def test_trade_study_tool(capsys):
    files = [S(n) for n in ("ten-a-7-3.json", "ten-b-8-1-1.json", "ten-c-5-3-1.json", "ten-d-6-3-1.json")]
    results, rows = trade_study.main(files)
    table = dict(rows)
    assert table["motors"] == ["7 + 3", "8 + 1 + 1", "5 + 3 + 1", "6 + 3 + 1"]
    assert table["peak altitude, m"] == ["315", "568", "446", "470"]
    assert table["all motors light, %"] == ["74.4", "76.8", "73.6", "72.2"]
    assert table["lowest thrust/weight"] == ["6.6", "2.2", "3.4", "3.1"]
    assert table["checks failed"] == ["3", "7", "5", "6"]
    out = capsys.readouterr().out
    assert "assumptions, not data" in out and "D [staging-plan]" in out


def test_progression_tool(capsys):
    rows = progression_tool.main([])
    out = capsys.readouterr().out
    assert rows[0][4] == "open" and "Next: gate 1." in out and "none logged yet" in out
