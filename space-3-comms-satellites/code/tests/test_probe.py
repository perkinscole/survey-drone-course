from commslab.probe import PROBE_COLUMNS, Prober

DEST, ME = 0xBBBB0002, 0xAAAA0001


def routing(frm, request_id, reason="NONE", **extra):
    return {"from": frm, "to": ME, "decoded": {"portnum": "ROUTING_APP", "requestId": request_id,
                                                "routing": {"errorReason": reason}}, **extra}


def sender(ids):
    it = iter(ids)
    sent = []

    def send(text):
        sent.append(text)
        return next(it)
    return send, sent


def test_real_ack_from_the_destination_counts():
    p = Prober(DEST)
    send, sent = sender([1001])
    p.send(send, "200", 100.0)
    assert sent == ["P,1,200"]
    rec = p.on_packet(routing(DEST, 1001, rxRssi=-118, rxSnr=-9.5, hopStart=3, hopLimit=2, relayNode=0x7E), 104.2)
    assert rec.result == "ack" and rec.seconds == 4.2
    assert (rec.ack_rssi_dbm, rec.ack_snr_db, rec.ack_hops, rec.ack_relay_node) == (-118, -9.5, 1, "7e")


def test_implicit_ack_alone_is_not_delivery():
    p = Prober(DEST, timeout_s=60)
    send, _ = sender([1002])
    p.send(send, "", 0.0)
    assert p.on_packet(routing(ME, 1002), 2.0) is None
    assert p.expire(30.0) == []
    closed = p.expire(61.0)
    assert [r.result for r in closed] == ["implicit_only"]
    assert p.expire(120.0) == []


def test_implicit_then_real_ack_is_an_ack():
    p = Prober(DEST)
    send, _ = sender([7])
    p.send(send, "up", 0.0)
    p.on_packet(routing(ME, 7), 1.0)
    rec = p.on_packet(routing(DEST, 7, rxRssi=-40, rxSnr=11.0), 6.0)
    assert rec.result == "ack" and rec.ack_hops == 0
    assert p.on_packet(routing(DEST, 7), 7.0) is None  # a duplicate changes nothing


def test_nak_and_timeout():
    p = Prober(DEST, timeout_s=10)
    send, _ = sender([1, 2])
    p.send(send, "", 0.0)
    p.send(send, "", 0.0)
    assert p.on_packet(routing(ME, 1, "MAX_RETRANSMIT"), 5.0).result == "nak"
    assert [r.result for r in p.expire(10.0)] == ["timeout"]


def test_other_packets_are_ignored():
    p = Prober(DEST)
    send, _ = sender([5])
    p.send(send, "", 0.0)
    assert p.on_packet({"from": DEST, "decoded": {"portnum": "TEXT_MESSAGE_APP", "text": "hi"}}, 1.0) is None
    assert p.on_packet(routing(DEST, 999), 1.0) is None
    assert p.on_packet({"from": DEST, "encrypted": "AQID"}, 1.0) is None


def test_row_has_every_column_and_sequence_counts_up():
    p = Prober(DEST)
    send, sent = sender([1, 2, 3])
    recs = [p.send(send, "50", float(i)) for i in range(3)]
    assert [r.seq for r in recs] == [1, 2, 3] and sent[2] == "P,3,50"
    row = p.row(recs[0])
    assert list(row) == PROBE_COLUMNS and row["result"] == "pending" and row["sent_utc"].endswith("Z")
