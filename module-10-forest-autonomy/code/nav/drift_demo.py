"""Show how fast IMU-only position drifts, and what a velocity sensor buys.

Sample log (synthetic, truth known):
    python3 -m nav.drift_demo

Your own log, recorded with the aircraft standing still and level, props off
(truth is "it did not move", so every meter the estimate moves is drift):
    python3 -m nav.drift_demo --still my_imu.csv
"""

import argparse
import csv
import os

import numpy as np

from .dead_reckoning import (error_at, estimate_bias, fuse_velocity, integrate,
                             load_imu_csv)
from .make_sample_log import flow_from_truth, truth

HERE = os.path.dirname(os.path.abspath(__file__))
SAMPLE = os.path.join(HERE, "data", "sample_imu.csv")
TIMES = (5, 10, 20, 30, 60)


def sample_report(gain=0.2, flow_noise=0.10, calib_s=2.0):
    """Returns {method: {seconds: error_m}} for the sample log."""
    d = load_imu_csv(SAMPLE)
    t = d["t"]
    tt, x, y, vx, vy, th, v_fwd, yaw_rate = truth()
    tru = np.column_stack([x, y])[: len(t)]
    out = {}
    p_raw, _ = integrate(t, d["ax"], d["ay"], d["gz"])
    out["IMU only, as logged"] = p_raw
    bx, by = estimate_bias(t, d["ax"], calib_s), estimate_bias(t, d["ay"], calib_s)
    bg = estimate_bias(t, d["gz"], calib_s)
    p_cal, _ = integrate(t, d["ax"] - bx, d["ay"] - by, d["gz"] - bg)
    out["IMU only, bias removed"] = p_cal
    mt, mv = flow_from_truth(tt, v_fwd, noise=flow_noise)
    p_fus, _ = fuse_velocity(t, d["ax"] - bx, d["ay"] - by, d["gz"] - bg, mt, mv, gain=gain)
    out["IMU + velocity sensor"] = p_fus
    return {k: {s: error_at(t, p, tru, s - 0.02) for s in TIMES} for k, p in out.items()}


def still_report(path, calib_s=2.0):
    """For a log taken standing still: drift is the distance from zero."""
    d = load_imu_csv(path)
    t = d["t"]
    zero = np.zeros((len(t), 2))
    bx, by = estimate_bias(t, d["ax"], calib_s), estimate_bias(t, d["ay"], calib_s)
    bg = estimate_bias(t, d["gz"], calib_s)
    p_raw, _ = integrate(t, d["ax"], d["ay"], d["gz"])
    p_cal, _ = integrate(t, d["ax"] - bx, d["ay"] - by, d["gz"] - bg)
    times = [s for s in TIMES + (90, 100, 120) if s <= t[-1]]
    return {
        "IMU only, as logged": {s: error_at(t, p_raw, zero, s) for s in times},
        "IMU only, bias removed": {s: error_at(t, p_cal, zero, s) for s in times},
    }, (bx, by, bg), float(t[-1])


def print_table(rep):
    times = list(next(iter(rep.values())))
    print(f"{'position error in meters after':<26}" + "".join(f"{s:>8d} s" for s in times))
    for k, row in rep.items():
        print(f"{k:<26}" + "".join(f"{row[s]:>10.2f}" for s in times))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--still", metavar="CSV", help="your own IMU log, aircraft standing still and level")
    ap.add_argument("--gain", type=float, default=0.2, help="pull toward the velocity sensor, 0 to 1")
    ap.add_argument("--flow-noise", type=float, default=0.10, help="velocity sensor noise, m/s")
    ap.add_argument("--csv", help="write the table to this file")
    a = ap.parse_args(argv)
    if a.still:
        rep, (bx, by, bg), dur = still_report(a.still)
        print(f"{a.still}: {dur:.0f} s. Bias from the first 2 s: AccX {bx:+.3f}, AccY {by:+.3f} m/s/s, GyrZ {bg:+.4f} rad/s")
        print("Note: on a real IMU most of 'AccX, AccY as logged' is gravity from a slight tilt, not sensor bias.")
    else:
        rep = sample_report(a.gain, a.flow_noise)
        print("Sample log (synthetic). Truth: a walk around a 20 m x 10 m rectangle.")
    print_table(rep)
    if a.csv:
        with open(a.csv, "w", newline="") as f:
            w = csv.writer(f)
            times = list(next(iter(rep.values())))
            w.writerow(["method"] + [f"error_m_at_{s}s" for s in times])
            for k, row in rep.items():
                w.writerow([k] + [f"{row[s]:.3f}" for s in times])


if __name__ == "__main__":
    main()
