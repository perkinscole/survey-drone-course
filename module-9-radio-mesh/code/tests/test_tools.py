import os

import airtime
import link_budget
import notice_table
import range_report
import relay_compare
from conftest import DATA
from meshlab.packets import CsvSink, to_row


def test_link_budget_tool(capsys):
    assert link_budget.main(["--distance", "500", "--h-tx", "1.5", "--h-rx", "1.5"]) == 0
    out = capsys.readouterr().out
    assert "flat ground model" in out and "margin" in out and "-131 dBm" in out


def test_link_budget_tool_reads_a_sik_table(capsys):
    assert link_budget.main(["--sik-table", "215,203,192,180,170,158"]) == 0
    assert "fitted exponent n = 1.9" in capsys.readouterr().out


def test_airtime_tool_lists_all_presets(capsys):
    assert airtime.main(["--bytes", "32"]) == 0
    assert capsys.readouterr().out.count("\n") == 11


def test_range_report_tool(capsys):
    assert range_report.main([os.path.join(DATA, "sample_range_probes.csv"), "--h-base", "2", "--h-walker", "1.3", "--tx-dbm", "1"]) == 0
    assert "fitted path loss exponent" in capsys.readouterr().out


def test_relay_compare_tool(capsys):
    assert relay_compare.main([os.path.join(DATA, "sample_relay_probes.csv")]) == 0
    out = capsys.readouterr().out
    assert out.index("down") < out.index("mast") < out.index("up")


def test_notice_table_tool(tmp_path, capsys):
    path = str(tmp_path / "heard.csv")
    sink = CsvSink(path)
    sink.write(to_row({"from": 0xA1B2C3D4, "to": 0xFFFFFFFF, "rxRssi": -99, "rxSnr": 1.5, "hopStart": 3, "hopLimit": 2,
                       "decoded": {"portnum": "TEXT_MESSAGE_APP", "text": "PH,4,42.23054,-71.34012,60"}}, 1_800_000_000))
    sink.write(to_row({"from": 1, "to": 2, "decoded": {"portnum": "TEXT_MESSAGE_APP", "text": "hello"}}, 1_800_000_000))
    sink.close()
    assert notice_table.main([path]) == 0
    assert "1 photo notices" in capsys.readouterr().out
