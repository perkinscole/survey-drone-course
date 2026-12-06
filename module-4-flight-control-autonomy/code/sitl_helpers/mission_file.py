"""Read a QGC WPL 110 mission text file into a list of dicts."""
from __future__ import annotations


def read_wpl(path: str) -> list[dict]:
    with open(path, encoding="ascii") as f:
        lines = [ln.strip() for ln in f if ln.strip()]
    if not lines or not lines[0].startswith("QGC WPL"):
        raise ValueError(f"{path}: first line is not 'QGC WPL 110'")
    rows = []
    for ln in lines[1:]:
        a = ln.split("\t")
        if len(a) != 12:
            raise ValueError(f"{path}: expected 12 tab separated fields, got {len(a)}: {ln!r}")
        rows.append(dict(seq=int(a[0]), current=int(a[1]), frame=int(a[2]), command=int(a[3]),
                         p1=float(a[4]), p2=float(a[5]), p3=float(a[6]), p4=float(a[7]),
                         lat=float(a[8]), lon=float(a[9]), alt=float(a[10]),
                         autocontinue=int(a[11])))
    if [r["seq"] for r in rows] != list(range(len(rows))):
        raise ValueError(f"{path}: sequence numbers must count up from 0")
    return rows
