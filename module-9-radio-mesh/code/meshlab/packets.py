"""Turn the packet dictionaries of the meshtastic Python library into flat CSV rows.

The library hands every received packet to your callback as a dictionary
(see the "meshtastic.receive" topic in its documentation). Field names are
camelCase: rxRssi, rxSnr, hopLimit, hopStart, relayNode. A field whose
value is zero is left out of the dictionary, so every lookup here uses a
default.

rxRssi and rxSnr are measured by the node on your USB cable, for the last
radio hop only. For a relayed packet they describe the relay's signal,
not the original sender's.
"""

from __future__ import annotations

import csv
import datetime as dt
import os
from typing import Any, Iterable

COLUMNS = [
    "time_utc", "from_id", "to_id", "packet_id", "portnum", "rx_rssi_dbm", "rx_snr_db",
    "hop_start", "hop_limit", "hops", "relay_node", "request_id", "error_reason",
    "text", "lat", "lon", "alt_m",
]

BROADCAST_NUM = 0xFFFFFFFF


def node_id(num: int | None) -> str:
    """Node number to the !hex form Meshtastic prints, for example !a1b2c3d4."""
    if num is None:
        return ""
    if num == BROADCAST_NUM:
        return "^all"
    return f"!{num:08x}"


def iso_utc(epoch_s: float) -> str:
    return dt.datetime.fromtimestamp(epoch_s, dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def hops_travelled(packet: dict[str, Any]) -> int | None:
    """How many times the packet was relayed before this node heard it.

    hopStart is the hop limit the sender set, hopLimit is what is left.
    If hopStart is missing and hopLimit is not, the sender did not report
    its start value and the answer is unknown.
    """
    start = packet.get("hopStart", 0)
    left = packet.get("hopLimit", 0)
    if start == 0 and left > 0:
        return None
    return max(start - left, 0)


def to_row(packet: dict[str, Any], now_epoch_s: float) -> dict[str, Any]:
    """One CSV row for one received packet. The laptop clock stamps the row."""
    decoded = packet.get("decoded") or {}
    position = decoded.get("position") or {}
    routing = decoded.get("routing") or {}
    hops = hops_travelled(packet)
    relay = packet.get("relayNode", 0)
    return {
        "time_utc": iso_utc(now_epoch_s),
        "from_id": node_id(packet.get("from")),
        "to_id": node_id(packet.get("to")),
        "packet_id": packet.get("id", ""),
        "portnum": decoded.get("portnum", "ENCRYPTED" if "encrypted" in packet else ""),
        "rx_rssi_dbm": packet.get("rxRssi", ""),
        "rx_snr_db": packet.get("rxSnr", ""),
        "hop_start": packet.get("hopStart", 0),
        "hop_limit": packet.get("hopLimit", 0),
        "hops": "" if hops is None else hops,
        "relay_node": f"{relay:02x}" if relay else "",
        "request_id": decoded.get("requestId", ""),
        "error_reason": routing.get("errorReason", ""),
        "text": decoded.get("text", ""),
        "lat": position.get("latitude", ""),
        "lon": position.get("longitude", ""),
        "alt_m": position.get("altitude", ""),
    }


class CsvSink:
    """Appends rows to a CSV file and flushes each one, so a pulled cable loses nothing."""

    def __init__(self, path: str, columns: list[str] | None = None):
        self.path = path
        self.columns = columns or COLUMNS
        new = not os.path.exists(path) or os.path.getsize(path) == 0
        self._file = open(path, "a", newline="", encoding="utf-8")
        self._writer = csv.DictWriter(self._file, fieldnames=self.columns)
        if new:
            self._writer.writeheader()
            self._file.flush()
        self.count = 0

    def write(self, row: dict[str, Any]) -> None:
        self._writer.writerow({k: row.get(k, "") for k in self.columns})
        self._file.flush()
        self.count += 1

    def close(self) -> None:
        self._file.close()


def read_rows(path: str) -> list[dict[str, str]]:
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def as_float(value: str) -> float | None:
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def mean(values: Iterable[float]) -> float | None:
    values = list(values)
    return sum(values) / len(values) if values else None
