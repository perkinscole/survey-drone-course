"""Summaries of probe logs for the Lesson 2 range walk and Build Session A."""

from __future__ import annotations

from collections import defaultdict
from typing import Any

from .linkbudget import fit_exponent
from .packets import as_float, mean


def summarize(rows: list[dict[str, str]]) -> dict[str, Any]:
    """Counts and averages for one set of probe rows (one label, one condition)."""
    sent = len(rows)
    acked = [r for r in rows if r.get("result") == "ack"]
    direct = [r for r in acked if r.get("ack_hops") in ("0", 0)]
    relayed = [r for r in acked if r.get("ack_hops") not in ("0", 0, "", None)]
    rssi = [v for v in (as_float(r.get("ack_rssi_dbm")) for r in acked) if v is not None]
    snr = [v for v in (as_float(r.get("ack_snr_db")) for r in acked) if v is not None]
    return {
        "sent": sent,
        "acked": len(acked),
        "delivery_percent": round(100.0 * len(acked) / sent, 1) if sent else None,
        "direct": len(direct),
        "relayed": len(relayed),
        "implicit_only": sum(1 for r in rows if r.get("result") == "implicit_only"),
        "timeout": sum(1 for r in rows if r.get("result") == "timeout"),
        "nak": sum(1 for r in rows if r.get("result") == "nak"),
        "mean_rssi_dbm": None if not rssi else round(mean(rssi), 1),
        "mean_snr_db": None if not snr else round(mean(snr), 2),
    }


def by_label(rows: list[dict[str, str]]) -> dict[str, dict[str, Any]]:
    groups: dict[str, list[dict[str, str]]] = defaultdict(list)
    for r in rows:
        groups[r.get("label", "")].append(r)
    return {label: summarize(group) for label, group in groups.items()}


def range_table(rows: list[dict[str, str]]) -> list[dict[str, Any]]:
    """Range walk: every label is a distance in meters. Sorted near to far."""
    table = []
    for label, summary in by_label(rows).items():
        distance = as_float(label)
        if distance is None or distance <= 0:
            continue
        table.append({"distance_m": distance, **summary})
    return sorted(table, key=lambda t: t["distance_m"])


def fit_range(table: list[dict[str, Any]]) -> tuple[float, float] | None:
    """Path loss exponent and 1 m level from the marks that returned any ACK."""
    points = [(t["distance_m"], t["mean_rssi_dbm"]) for t in table if t["mean_rssi_dbm"] is not None]
    if len(points) < 2:
        return None
    return fit_exponent([p[0] for p in points], [p[1] for p in points])


def format_range_report(table: list[dict[str, Any]], model: list[float] | None = None) -> str:
    lines = ["distance_m  sent  acked  delivery%  mean_rssi_dbm  mean_snr_db  model_dbm"]
    for i, t in enumerate(table):
        m = "" if model is None else f"{model[i]:.1f}"
        lines.append(
            f"{t['distance_m']:>10.0f}  {t['sent']:>4}  {t['acked']:>5}  {t['delivery_percent']:>9}  "
            f"{str(t['mean_rssi_dbm']):>13}  {str(t['mean_snr_db']):>11}  {m:>9}"
        )
    fit = fit_range(table)
    if fit:
        lines.append(f"fitted path loss exponent n = {fit[0]:.2f} (free space is 2, flat ground is 4)")
        lines.append(f"fitted level at 1 m = {fit[1]:.1f} dBm")
    else:
        lines.append("not enough marks with an ACK to fit an exponent")
    return "\n".join(lines)


def compare(conditions: dict[str, list[dict[str, str]]]) -> str:
    """Relay test: one block of probe rows per condition, for example near, direct, relay, mute."""
    lines = ["condition   sent  acked  delivery%  direct  relayed  mean_rssi_dbm  mean_snr_db"]
    for name, rows in conditions.items():
        s = summarize(rows)
        lines.append(
            f"{name:<10}  {s['sent']:>4}  {s['acked']:>5}  {str(s['delivery_percent']):>9}  {s['direct']:>6}  "
            f"{s['relayed']:>7}  {str(s['mean_rssi_dbm']):>13}  {str(s['mean_snr_db']):>11}"
        )
    return "\n".join(lines)
