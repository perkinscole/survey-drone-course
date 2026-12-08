import os

from conftest import DATA
from commslab import analysis
from commslab.packets import read_rows


def test_range_table_from_sample():
    table = analysis.range_table(read_rows(os.path.join(DATA, "sample_range_probes.csv")))
    assert [t["distance_m"] for t in table] == [25, 50, 100, 200, 400, 800]
    assert all(t["sent"] == 6 for t in table)
    levels = [t["mean_rssi_dbm"] for t in table]
    assert levels == sorted(levels, reverse=True)  # weaker with distance
    n, at_1m = analysis.fit_range(table)
    assert 2.5 < n < 4.5
    text = analysis.format_range_report(table, [0.0] * 6)
    assert "fitted path loss exponent" in text and text.count("\n") == 8


def test_range_table_skips_labels_that_are_not_distances():
    rows = [{"label": "up", "result": "ack", "ack_rssi_dbm": "-90", "ack_snr_db": "1", "ack_hops": "0"},
            {"label": "100", "result": "timeout"}]
    table = analysis.range_table(rows)
    assert len(table) == 1 and table[0]["delivery_percent"] == 0.0 and table[0]["mean_rssi_dbm"] is None
    assert analysis.fit_range(table) is None
    assert "not enough marks" in analysis.format_range_report(table)


def test_relay_sample_shows_the_relay_carrying_the_message():
    groups = analysis.by_label(read_rows(os.path.join(DATA, "sample_relay_probes.csv")))
    assert set(groups) == {"near", "direct", "relay", "mute"}
    assert groups["near"]["direct"] == 6 and groups["direct"]["acked"] == 0 and groups["mute"]["acked"] == 0
    assert groups["relay"]["relayed"] == groups["relay"]["acked"] == 6 and groups["relay"]["direct"] == 0


def test_summarize_counts_every_result():
    rows = [{"result": "ack", "ack_hops": "0", "ack_rssi_dbm": "-100", "ack_snr_db": "-4"},
            {"result": "ack", "ack_hops": "1", "ack_rssi_dbm": "-60", "ack_snr_db": "8"},
            {"result": "implicit_only"}, {"result": "timeout"}, {"result": "nak"}]
    s = analysis.summarize(rows)
    assert (s["sent"], s["acked"], s["direct"], s["relayed"]) == (5, 2, 1, 1)
    assert (s["implicit_only"], s["timeout"], s["nak"]) == (1, 1, 1)
    assert s["delivery_percent"] == 40.0 and s["mean_rssi_dbm"] == -80.0 and s["mean_snr_db"] == 2.0
    assert analysis.summarize([])["delivery_percent"] is None


def test_compare_prints_one_line_per_condition():
    text = analysis.compare({"down": [{"result": "timeout"}], "up": [{"result": "ack", "ack_hops": "1"}]})
    assert text.splitlines()[1].startswith("down") and text.splitlines()[2].startswith("up")
