"""Active end-to-end test: send numbered direct messages and count real acknowledgments.

How it decides. The Meshtastic documentation (Mesh Broadcast Algorithm,
Layer 2) says the recipient of a direct message sends a real ACK back to
the sender. The Python library also reports an "implicit ACK" when the
sending node merely hears some other node repeat its packet. The library's
own onAckNak tells them apart by the sender of the routing packet: an
implicit ACK comes "from" the local node, a real one from the destination.
This module uses the same rule and counts only real ACKs as delivered.

The class has no radio in it. tools/mesh_logger.py feeds it packets and
gives it a send function, and the tests feed it recorded packets.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Callable

PROBE_COLUMNS = [
    "seq", "label", "sent_utc", "packet_id", "result", "seconds", "ack_rssi_dbm", "ack_snr_db",
    "ack_hops", "ack_relay_node",
]


@dataclass
class ProbeRecord:
    seq: int
    label: str
    sent_epoch_s: float
    packet_id: int
    result: str = "pending"      # pending, ack, nak, implicit_only, timeout
    seconds: float | None = None
    ack_rssi_dbm: Any = ""
    ack_snr_db: Any = ""
    ack_hops: Any = ""
    ack_relay_node: str = ""
    closed: bool = False


@dataclass
class Prober:
    """Tracks probes sent to one destination node number."""

    dest_num: int
    timeout_s: float = 60.0
    records: dict[int, ProbeRecord] = field(default_factory=dict)  # by packet id
    next_seq: int = 1

    def text_for(self, seq: int, label: str) -> str:
        return f"P,{seq},{label}" if label else f"P,{seq}"

    def send(self, send_fn: Callable[[str], int], label: str, now_epoch_s: float) -> ProbeRecord:
        """send_fn takes the text and returns the packet id the library assigned."""
        seq = self.next_seq
        self.next_seq += 1
        packet_id = send_fn(self.text_for(seq, label))
        rec = ProbeRecord(seq, label, now_epoch_s, packet_id)
        self.records[packet_id] = rec
        return rec

    def on_packet(self, packet: dict[str, Any], now_epoch_s: float) -> ProbeRecord | None:
        """Call for every received packet. Returns the probe it settled, if any."""
        decoded = packet.get("decoded") or {}
        if decoded.get("portnum") != "ROUTING_APP":
            return None
        rec = self.records.get(decoded.get("requestId"))
        if rec is None or rec.closed:
            return None
        reason = (decoded.get("routing") or {}).get("errorReason", "NONE")
        if reason != "NONE":
            rec.result = "nak"
        elif packet.get("from") == self.dest_num:
            from .packets import hops_travelled
            rec.result = "ack"
            rec.ack_rssi_dbm = packet.get("rxRssi", "")
            rec.ack_snr_db = packet.get("rxSnr", "")
            hops = hops_travelled(packet)
            rec.ack_hops = "" if hops is None else hops
            relay = packet.get("relayNode", 0)
            rec.ack_relay_node = f"{relay:02x}" if relay else ""
        else:
            rec.result = "implicit_only"
            return None  # keep waiting for the real one
        rec.seconds = round(now_epoch_s - rec.sent_epoch_s, 1)
        rec.closed = True
        return rec

    def expire(self, now_epoch_s: float) -> list[ProbeRecord]:
        """Close probes older than the timeout. Returns the ones newly closed.

        A probe that only ever got an implicit ACK closes as "implicit_only":
        some node repeated it, but the destination never confirmed it.
        """
        out = []
        for rec in self.records.values():
            if rec.closed or now_epoch_s - rec.sent_epoch_s < self.timeout_s:
                continue
            if rec.result == "pending":
                rec.result = "timeout"
            rec.closed = True
            out.append(rec)
        return out

    def row(self, rec: ProbeRecord) -> dict[str, Any]:
        from .packets import iso_utc
        return {
            "seq": rec.seq, "label": rec.label, "sent_utc": iso_utc(rec.sent_epoch_s),
            "packet_id": rec.packet_id, "result": rec.result,
            "seconds": "" if rec.seconds is None else rec.seconds,
            "ack_rssi_dbm": rec.ack_rssi_dbm, "ack_snr_db": rec.ack_snr_db,
            "ack_hops": rec.ack_hops, "ack_relay_node": rec.ack_relay_node,
        }
