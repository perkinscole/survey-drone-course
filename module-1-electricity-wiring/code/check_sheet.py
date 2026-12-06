#!/usr/bin/env python3
"""Turn a wire list CSV into a printable continuity and short check sheet.

Usage:
    python3 check_sheet.py wire_list.csv > check-sheet.md
    python3 check_sheet.py wire_list.csv --skip BEC F1 --out check-sheet.md

Each CSV row is one conductor:
    wire_id, conductor, from_conn, from_pin, to_conn, to_pin, color, awg, net

The sheet has two tables:
  1. Continuity: one row per conductor. The meter must beep end to end.
  2. Shorts: one row per pair of pins in the same connector that sit on
     different nets. The meter must stay silent.

Warnings go to stderr. The exit code is 0 only when there are none.
Standard library only.
"""
import argparse
import csv
import itertools
import sys

FIELDS = ["wire_id", "conductor", "from_conn", "from_pin", "to_conn",
          "to_pin", "color", "awg", "net"]

# Connectors where a short check with the meter is not meaningful because a
# part is soldered across the pins (a regulator, a fuse).
DEFAULT_SKIP = ["BEC", "F1"]


def read_wire_list(lines):
    """Return (rows, warnings). rows is a list of dicts with FIELDS keys."""
    data = [ln for ln in lines if ln.strip() and not ln.lstrip().startswith("#")]
    reader = csv.DictReader(data)
    warnings = []
    missing = [f for f in FIELDS if f not in (reader.fieldnames or [])]
    if missing:
        return [], ["header is missing column(s): " + ", ".join(missing)]
    rows = []
    for n, raw in enumerate(reader, start=2):
        row = {f: (raw.get(f) or "").strip() for f in FIELDS}
        label = f"{row['wire_id'] or '?'} {row['conductor'] or '?'} (data row {n - 1})"
        for f in FIELDS:
            if not row[f]:
                warnings.append(f"{label}: '{f}' is empty")
            elif row[f].upper() == "TODO":
                warnings.append(f"{label}: '{f}' is still TODO")
        rows.append(row)
    warnings += check_pins(rows)
    return rows, warnings


def check_pins(rows):
    """One pin of one connector may hold one conductor, on one net."""
    warnings = []
    seen = {}
    for row in rows:
        for side in ("from", "to"):
            key = (row[side + "_conn"], row[side + "_pin"])
            if "TODO" in (k.upper() for k in key) or not all(key):
                continue
            if key in seen:
                other = seen[key]
                warnings.append(
                    f"{key[0]} pin {key[1]} is used twice: "
                    f"{other['wire_id']} {other['conductor']} and "
                    f"{row['wire_id']} {row['conductor']}")
            else:
                seen[key] = row
    return warnings


def continuity_rows(rows):
    """One check per conductor, in file order."""
    return [{
        "wire": f"{r['wire_id']} {r['conductor']}",
        "a": f"{r['from_conn']} pin {r['from_pin']}",
        "b": f"{r['to_conn']} pin {r['to_pin']}",
        "detail": f"{r['color']}, {r['awg']} AWG, net {r['net']}",
        "expect": "beep, under 1 ohm",
    } for r in rows]


def pin_sort_key(pin):
    return (0, int(pin), "") if pin.isdigit() else (1, 0, pin)


def short_rows(rows, skip=()):
    """Every pair of pins in one connector that are on different nets."""
    pins = {}  # connector -> {pin: net}
    for r in rows:
        for side in ("from", "to"):
            conn, pin = r[side + "_conn"], r[side + "_pin"]
            if conn and pin:
                pins.setdefault(conn, {})[pin] = r["net"]
    out = []
    for conn in sorted(pins):
        if conn in skip:
            continue
        ordered = sorted(pins[conn], key=pin_sort_key)
        for p1, p2 in itertools.combinations(ordered, 2):
            if pins[conn][p1] != pins[conn][p2]:
                out.append({
                    "conn": conn,
                    "a": f"pin {p1} ({pins[conn][p1]})",
                    "b": f"pin {p2} ({pins[conn][p2]})",
                    "expect": "silent",
                })
    return out


def render(rows, skip=()):
    """Return the check sheet as Markdown text."""
    cont = continuity_rows(rows)
    shorts = short_rows(rows, skip)
    out = [
        "# Harness continuity and short check sheet",
        "",
        "Cable unplugged at both ends. Battery disconnected. Meter on continuity.",
        "Touch the probes together first and write the lead reading: ______ ohm",
        "",
        "Date: ____________  Meter: ____________  Checked by: ____________",
        "",
        f"## 1. Continuity ({len(cont)} checks)",
        "",
        "| # | Wire | Probe A | Probe B | Detail | Expect | Reading | Pass |",
        "| --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for i, c in enumerate(cont, start=1):
        out.append(f"| {i} | {c['wire']} | {c['a']} | {c['b']} | {c['detail']} "
                   f"| {c['expect']} | ______ | [ ] |")
    out += [
        "",
        f"## 2. Shorts ({len(shorts)} checks)",
        "",
        "A short chirp that stops is a capacitor charging. A steady beep is a short.",
        "",
        "| # | Connector | Probe A | Probe B | Expect | Reading | Pass |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for i, s in enumerate(shorts, start=1):
        out.append(f"| {i} | {s['conn']} | {s['a']} | {s['b']} | {s['expect']} "
                   f"| ______ | [ ] |")
    if skip:
        out += ["", "Short checks skipped at: " + ", ".join(skip)
                + " (a part is soldered across these pins)."]
    out += ["", "Every row passes before the battery is connected.", ""]
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("csv_path")
    ap.add_argument("--skip", nargs="*", default=DEFAULT_SKIP,
                    help="connectors to leave out of the short checks")
    ap.add_argument("--out", help="write the sheet to this file instead of stdout")
    args = ap.parse_args(argv)
    with open(args.csv_path, newline="") as f:
        rows, warnings = read_wire_list(f.readlines())
    for w in warnings:
        print("WARNING: " + w, file=sys.stderr)
    sheet = render(rows, args.skip)
    if args.out:
        with open(args.out, "w") as f:
            f.write(sheet)
    else:
        sys.stdout.write(sheet)
    return 1 if warnings else 0


if __name__ == "__main__":
    sys.exit(main())
