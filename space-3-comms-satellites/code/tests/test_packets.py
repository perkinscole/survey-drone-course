import json
import os

from conftest import DATA
from commslab import packets


def sample():
    with open(os.path.join(DATA, "sample_packets.jsonl"), encoding="utf-8") as f:
        return [json.loads(line) for line in f if '"_comment"' not in line]


def test_sample_has_the_library_field_names():
    p = sample()[0]
    assert {"rxRssi", "rxSnr", "hopLimit", "hopStart", "relayNode"} <= set(p)


def test_relayed_text_row():
    row = packets.to_row(sample()[0], 1_800_000_000)
    assert row["from_id"] == "!a1b2c3d4" and row["to_id"] == "^all"
    assert row["rx_rssi_dbm"] == -112 and row["rx_snr_db"] == -7.25
    assert (row["hop_start"], row["hop_limit"], row["hops"]) == (3, 2, 1)
    assert row["relay_node"] == "55" and row["text"] == "B,7"
    assert row["time_utc"] == "2027-01-15T08:00:00Z"


def test_zero_fields_are_missing_from_the_dictionary_and_default_to_zero():
    p = sample()[1]
    assert "hopLimit" not in p and "hopStart" not in p
    row = packets.to_row(p, 0)
    assert (row["hop_start"], row["hop_limit"], row["hops"]) == (0, 0, 0)
    assert row["relay_node"] == ""


def test_position_row():
    row = packets.to_row(sample()[2], 0)
    assert row["portnum"] == "POSITION_APP"
    assert abs(row["lat"] - 42.2301234) < 1e-6 and abs(row["lon"] + 71.3401234) < 1e-6
    assert row["alt_m"] == 41 and row["hops"] == 0


def test_packet_we_cannot_decrypt_is_still_logged_with_its_signal():
    row = packets.to_row(sample()[3], 0)
    assert row["portnum"] == "ENCRYPTED" and row["rx_rssi_dbm"] == -120 and row["hops"] == 2


def test_ack_row_carries_request_id_and_reason():
    row = packets.to_row(sample()[4], 0)
    assert row["portnum"] == "ROUTING_APP" and row["request_id"] == 1001 and row["error_reason"] == "NONE"
    assert packets.to_row(sample()[6], 0)["error_reason"] == "MAX_RETRANSMIT"


def test_hops_unknown_when_start_missing_but_limit_present():
    assert packets.hops_travelled({"hopLimit": 3}) is None
    assert packets.to_row({"from": 1, "to": 2, "hopLimit": 3}, 0)["hops"] == ""


def test_node_id():
    assert packets.node_id(0xA1B2C3D4) == "!a1b2c3d4"
    assert packets.node_id(0x0BADCAFE) == "!0badcafe"
    assert packets.node_id(None) == ""


def test_csv_sink_round_trip_and_append(tmp_path):
    path = str(tmp_path / "heard.csv")
    sink = packets.CsvSink(path)
    for p in sample():
        sink.write(packets.to_row(p, 1_800_000_000))
    sink.close()
    again = packets.CsvSink(path)
    again.write(packets.to_row(sample()[0], 1_800_000_060))
    again.close()
    rows = packets.read_rows(path)
    assert len(rows) == 8 and list(rows[0]) == packets.COLUMNS
    assert rows[0]["rx_snr_db"] == "-7.25" and rows[7]["time_utc"].endswith("08:01:00Z")


def test_helpers():
    assert packets.as_float("-7.5") == -7.5 and packets.as_float("") is None and packets.as_float(None) is None
    assert packets.mean([1, 2, 3]) == 2 and packets.mean([]) is None
