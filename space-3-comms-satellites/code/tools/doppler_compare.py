#!/usr/bin/env python3
"""Measured Doppler against predicted Doppler for one pass (Build Session B).

measured.csv comes from tools/waterfall_report.py --csv.
predicted.csv comes from tools/predict_passes.py --track N --csv.
--start is the UTC time your recording began, to the second.

Example:
  python3 tools/doppler_compare.py measured.csv predicted.csv --start 2026-12-20T15:41:07
"""
import argparse
import csv
from datetime import datetime, timezone

import _path  # noqa: F401
from commslab import dopplerfit


def read_measured(path):
    with open(path, encoding="utf-8") as f:
        return [(float(r["t_s"]), float(r["offset_hz"])) for r in csv.DictReader(f)]


def read_predicted(path, start):
    out = []
    with open(path, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            t = datetime.strptime(r["utc"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)
            out.append(((t - start).total_seconds(), float(r["doppler_hz"])))
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("measured_csv")
    ap.add_argument("predicted_csv")
    ap.add_argument("--start", required=True, help="UTC time the recording began, for example 2026-12-20T15:41:07")
    ap.add_argument("--freq", type=float, default=137.9, help="MHz, to express the receiver error in parts per million")
    args = ap.parse_args(argv)
    start = datetime.fromisoformat(args.start).replace(tzinfo=timezone.utc)
    measured = read_measured(args.measured_csv)
    predicted = read_predicted(args.predicted_csv, start)
    try:
        as_is = dopplerfit.residuals(measured, predicted)
        fit = dopplerfit.best_fit(measured, predicted)
    except ValueError as e:
        print(f"cannot compare: {e}. Check --start and that both files are for the same pass.")
        return 1
    print(f"{as_is[2]} measured points inside the predicted pass")
    print(f"measured Doppler swing: {dopplerfit.measured_span_hz(measured):.0f} Hz from first to last point")
    print(f"with no time shift: mean difference {as_is[0]:+.0f} Hz, scatter {as_is[1]:.0f} Hz rms")
    print(f"best fit: measured curve is {fit['time_shift_s']:+.0f} s against the prediction, "
          f"receiver frequency error {fit['freq_error_hz']:+.0f} Hz ({fit['freq_error_hz'] / args.freq:+.1f} ppm), "
          f"scatter {fit['rms_hz']:.0f} Hz rms")
    print("A positive time shift means the satellite was later than predicted.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
