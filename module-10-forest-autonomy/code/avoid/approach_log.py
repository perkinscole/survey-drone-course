"""Read a rangefinder log from an approach to the panel (on the cart or in
flight) and report what the sensor saw.

Input is the RFND CSV written by `python3 -m nav.export_log LOG.bin RFND out.csv`
(columns TimeUS, Instance, Dist, Stat, Orient). A PRX export is accepted too:
its D0 column is the forward sector of the proximity picture.

    python3 -m avoid.approach_log my_range.csv --margin 2 --tape-stop 2.1
    python3 -m avoid.approach_log avoid/data/sample_cart_approach.csv

Stat 4 means a good reading. Orient 0 means the autopilot believes the
sensor points forward. Orient 25 means down.
"""

import argparse
import csv
import sys

import numpy as np

from .stop_model import needed_range_m

STAT_GOOD = 4
ORIENT_FORWARD = 0


def load(path, instance=0):
    with open(path, newline="") as f:
        rows = [r for r in csv.DictReader(f)]
    if rows and "D0" in rows[0]:
        # A PRX export: the proximity picture. Layer 2 is level with the
        # aircraft. D0 is the forward sector, 0 when nothing is there.
        rows = [r for r in rows if int(float(r.get("Layer", 2))) == 2]
        t = np.array([float(r["TimeUS"]) for r in rows]) * 1e-6
        d0 = np.array([float(r["D0"]) for r in rows])
        return {"t": t - t[0], "dist": d0,
                "stat": np.where(d0 > 0, STAT_GOOD, 1),
                "orient": np.zeros(len(rows), dtype=int)}
    need = ("TimeUS", "Dist", "Stat", "Orient")
    if not rows or any(k not in rows[0] for k in need):
        raise ValueError(f"{path}: need columns {need}, or a PRX export with D0")
    rows = [r for r in rows if int(float(r.get("Instance", 0))) == instance]
    t = np.array([float(r["TimeUS"]) for r in rows]) * 1e-6
    return {"t": t - t[0],
            "dist": np.array([float(r["Dist"]) for r in rows]),
            "stat": np.array([int(float(r["Stat"])) for r in rows]),
            "orient": np.array([int(float(r["Orient"])) for r in rows])}


def analyse(d, margin=2.0, decel=2.5, latency_s=0.2):
    good = d["stat"] == STAT_GOOD
    out = {
        "rows": len(d["t"]),
        "good_fraction": float(np.mean(good)) if len(good) else 0.0,
        "orient": int(np.bincount(d["orient"]).argmax()) if len(good) else -1,
    }
    out["orient_ok"] = out["orient"] == ORIENT_FORWARD
    if not np.any(good):
        return out
    t, dist = d["t"][good], d["dist"][good]
    out["first_seen_m"] = float(dist[0])
    out["closest_m"] = float(dist.min())
    out["final_m"] = float(np.median(dist[-10:]))
    # Closing speed: steepest fall of distance over any 1 s window.
    best = 0.0
    j = 0
    for i in range(len(t)):
        while t[i] - t[j] > 1.0:
            j += 1
        if t[i] - t[j] >= 0.5:
            best = max(best, (dist[j] - dist[i]) / (t[i] - t[j]))
    out["closing_speed_m_s"] = float(best)
    out["range_needed_m"] = needed_range_m(best, margin, decel, latency_s)
    out["range_enough"] = out["first_seen_m"] >= out["range_needed_m"]
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("csv")
    ap.add_argument("--margin", type=float, default=2.0, help="AVOID_MARGIN, m")
    ap.add_argument("--decel", type=float, default=2.5, help="deceleration to assume, m/s/s")
    ap.add_argument("--latency", type=float, default=0.2)
    ap.add_argument("--tape-stop", type=float, help="tape measured distance from sensor to panel at the stop, m")
    a = ap.parse_args(argv)
    r = analyse(load(a.csv), a.margin, a.decel, a.latency)
    print(f"{r['rows']} rangefinder rows, {r['good_fraction']:.0%} good")
    print(f"Orientation in the log: {r['orient']} ({'forward, OK' if r['orient_ok'] else 'NOT forward: check RNGFND1_ORIENT'})")
    if "first_seen_m" not in r:
        print("FAIL: no good readings. The panel was never seen.")
        return 1
    print(f"Panel first read at {r['first_seen_m']:.2f} m. Closest reading {r['closest_m']:.2f} m. Final {r['final_m']:.2f} m")
    print(f"Fastest closing speed {r['closing_speed_m_s']:.2f} m/s")
    print(f"Range needed to stop {a.margin} m short from that speed: {r['range_needed_m']:.2f} m "
          f"({'enough' if r['range_enough'] else 'NOT ENOUGH'})")
    ok = r["orient_ok"] and r["range_enough"]
    if a.tape_stop is not None:
        diff = r["final_m"] - a.tape_stop
        print(f"Final reading minus tape: {diff:+.2f} m")
        ok = ok and abs(diff) <= 0.15
    print("RESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
