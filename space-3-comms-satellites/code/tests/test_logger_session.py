import argparse
import io
import json
import os

import pytest

import mesh_logger
from conftest import DATA
from commslab.packets import CsvSink, read_rows
from commslab.probe import PROBE_COLUMNS, Prober

DEST = 0xBBBB0002


class FakeClock:
    def __init__(self):
        self.t = 1_800_000_000.0

    def __call__(self):
        return self.t


class FakePacket:
    def __init__(self, pid):
        self.id = pid


class FakeInterface:
    """Stands in for meshtastic's SerialInterface. Answers every second probe."""

    def __init__(self, session, clock):
        self.session, self.clock, self.sent, self.next_id = session, clock, [], 500

    def sendText(self, text, destinationId=None, wantAck=False, hopLimit=None):
        self.next_id += 1
        self.sent.append((text, destinationId, wantAck, hopLimit))
        if len(self.sent) % 2 == 1:
            self.pending = {"from": DEST, "to": 1, "rxRssi": -101, "rxSnr": 2.5, "hopStart": 3, "hopLimit": 3,
                            "decoded": {"portnum": "ROUTING_APP", "requestId": self.next_id, "routing": {"errorReason": "NONE"}}}
        return FakePacket(self.next_id)


def test_parse_node():
    assert mesh_logger.parse_node("!bbbb0002") == DEST
    assert mesh_logger.parse_node("0xbbbb0002") == DEST
    assert mesh_logger.parse_node("3149594626") == DEST


def test_probe_run_writes_both_files(tmp_path):
    clock = FakeClock()
    heard = CsvSink(str(tmp_path / "heard.csv"))
    probes = CsvSink(str(tmp_path / "probes.csv"), PROBE_COLUMNS)
    session = mesh_logger.Session(heard, probes, Prober(DEST, timeout_s=30), clock=clock, out=io.StringIO())
    iface = FakeInterface(session, clock)
    args = argparse.Namespace(count=4, interval=20.0, label="200", hop_limit=None, seconds=0)

    def sleep(_):
        clock.t += 1.0
        pending = getattr(iface, "pending", None)
        if pending:
            iface.pending = None
            session.on_receive(pending, iface)

    mesh_logger.run(session, iface, args, sleep=sleep)
    heard.close()
    probes.close()
    rows = read_rows(str(tmp_path / "probes.csv"))
    assert [r["result"] for r in sorted(rows, key=lambda r: int(r["seq"]))] == ["ack", "timeout", "ack", "timeout"]
    assert all(r["label"] == "200" for r in rows)
    assert rows[0]["ack_rssi_dbm"] == "-101" and rows[0]["ack_hops"] == "0"
    assert len(read_rows(str(tmp_path / "heard.csv"))) == 2
    assert iface.sent[0] == ("P,1,200", DEST, True, None)


def test_interval_floor_and_hop_limit_range():
    with pytest.raises(SystemExit):
        mesh_logger.main(["--probe", "!bbbb0002", "--interval", "2"])
    with pytest.raises(SystemExit):
        mesh_logger.main(["--probe", "!bbbb0002", "--hop-limit", "9"])


def test_against_the_real_library_if_it_is_installed(tmp_path):
    """Feeds real protobuf packets through the meshtastic library's own receive path."""
    mi = pytest.importorskip("meshtastic.mesh_interface")
    from meshtastic.protobuf import mesh_pb2, portnums_pb2
    from pubsub import pub
    import time

    heard = CsvSink(str(tmp_path / "heard.csv"))
    session = mesh_logger.Session(heard, None, None, out=io.StringIO())
    pub.subscribe(session.on_receive, "meshtastic.receive")
    iface = mi.MeshInterface(noProto=True)
    iface.nodesByNum, iface.nodes = {}, {}
    p = mesh_pb2.MeshPacket()
    setattr(p, "from", 0xA1B2C3D4)
    p.to, p.id, p.rx_snr, p.rx_rssi, p.hop_limit, p.hop_start = 0xFFFFFFFF, 77, -6.5, -109, 2, 3
    p.decoded.portnum, p.decoded.payload = portnums_pb2.TEXT_MESSAGE_APP, b"PH,3,42.23012,-71.34012,60"
    iface._handlePacketFromRadio(p)
    deadline = time.time() + 5
    while heard.count == 0 and time.time() < deadline:
        time.sleep(0.05)
    pub.unsubscribe(session.on_receive, "meshtastic.receive")
    heard.close()
    rows = read_rows(str(tmp_path / "heard.csv"))
    assert len(rows) == 1
    assert rows[0]["text"] == "PH,3,42.23012,-71.34012,60" and rows[0]["rx_snr_db"] == "-6.5" and rows[0]["hops"] == "1"


def test_sample_packets_flow_through_a_session(tmp_path):
    heard = CsvSink(str(tmp_path / "heard.csv"))
    session = mesh_logger.Session(heard, None, None, clock=FakeClock(), out=io.StringIO())
    with open(os.path.join(DATA, "sample_packets.jsonl"), encoding="utf-8") as f:
        for line in f:
            if '"_comment"' not in line:
                session.on_receive(json.loads(line))
    heard.close()
    assert len(read_rows(str(tmp_path / "heard.csv"))) == 7
