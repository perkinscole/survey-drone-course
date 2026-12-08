import os

import airtime
import link_budget
import pass_model
import sat_link
import dipole
import range_report
import relay_compare
from conftest import DATA
from commslab.packets import CsvSink, to_row


def test_link_budget_tool(capsys):
    assert link_budget.main(["--distance", "500", "--h-tx", "1.5", "--h-rx", "1.5"]) == 0
    out = capsys.readouterr().out
    assert "flat ground model" in out and "margin" in out and "-131 dBm" in out


def test_link_budget_tool_reads_a_dbm_table(capsys):
    assert link_budget.main(["--freq", "2437", "--dbm-table=-40,-46,-52,-58"]) == 0
    assert "fitted exponent n = 1.99" in capsys.readouterr().out


def test_link_budget_tool_takes_a_sensitivity(capsys):
    assert link_budget.main(["--freq", "2440", "--distance", "10", "--tx-dbm", "0", "--sensitivity", "-95"]) == 0
    out = capsys.readouterr().out
    assert "margin" in out and "above -95 dBm" in out


def test_airtime_tool_lists_all_presets(capsys):
    assert airtime.main(["--bytes", "32"]) == 0
    assert capsys.readouterr().out.count("\n") == 11


def test_range_report_tool(capsys):
    assert range_report.main([os.path.join(DATA, "sample_range_probes.csv"), "--h-base", "2", "--h-walker", "1.3", "--tx-dbm", "1"]) == 0
    assert "fitted path loss exponent" in capsys.readouterr().out


def test_relay_compare_tool(capsys):
    assert relay_compare.main([os.path.join(DATA, "sample_relay_probes.csv")]) == 0
    out = capsys.readouterr().out
    assert out.index("\nnear") < out.index("\ndirect ") < out.index("\nrelay ") < out.index("\nmute ")


def test_pass_model_tool(capsys):
    assert pass_model.main(["--altitude", "820", "--max-elevation", "60", "--freq", "137.9"]) == 0
    out = capsys.readouterr().out
    assert "101.1 min" in out and "Doppler runs from +30" in out


def test_sat_link_tool(capsys):
    assert sat_link.main([]) == 0
    out = capsys.readouterr().out
    assert "133.5" in out and "19.7" in out and "1.28 s" in out


def test_dipole_tool(capsys):
    assert dipole.main(["--freq", "137.9"]) == 0
    assert "each leg: 53.3 cm" in capsys.readouterr().out
