#!/usr/bin/env python3
"""Measure a recorded pass: is the signal there, how strong, and where (Lesson 4, Build Session B).

Reads an IQ recording and prints one row per time slice: the noise level,
how far the signal stands above it, and the signal's offset from its
nominal frequency (the Doppler shift plus your receiver's own error).

Examples:
  python3 tools/waterfall_report.py pass.wav --tuned 137.75 --signal 137.9 --bw 110000
  python3 tools/waterfall_report.py pass.cu8 --rate 1024000 --tuned 137.75 --signal 137.9 --csv measured.csv
"""
import argparse
import csv

import _path  # noqa: F401
from commslab import iq


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("recording", help=".wav, .cu8, .cs16 or .cf32")
    ap.add_argument("--rate", type=float, help="samples per second. Needed for raw files, read from a WAV")
    ap.add_argument("--tuned", type=float, required=True, help="frequency the recording was tuned to, MHz")
    ap.add_argument("--signal", type=float, required=True, help="the satellite's nominal frequency, MHz")
    ap.add_argument("--bw", type=float, default=110_000.0, help="width of the signal in Hz (default 110000)")
    ap.add_argument("--slice", type=float, default=10.0, help="seconds between rows (default 10)")
    ap.add_argument("--search", type=float, default=15_000.0, help="how far from nominal to look, Hz (default 15000)")
    ap.add_argument("--csv", help="write the detected rows to this CSV file")
    args = ap.parse_args(argv)

    expect = (args.signal - args.tuned) * 1e6
    rows = iq.measure_recording(args.recording, args.rate, expect, args.bw, args.slice, 1.0, args.search)
    if not rows:
        print("the recording is shorter than one slice")
        return 1
    print(f"signal expected {expect / 1000:+.1f} kHz from the tuned frequency, {args.bw / 1000:.0f} kHz wide")
    print("t_s    noise_db  hump_db  snr_db  offset_from_nominal_hz  detected")
    hits = []
    for r in rows:
        off = r.center_offset_hz - expect
        snr = "" if r.snr_db is None else f"{r.snr_db:.1f}"
        print(f"{r.t_s:>5.0f}  {r.noise_db:>8.1f}  {r.hump_db:>7.1f}  {snr:>6}  {off:>22.0f}  {'yes' if r.detected else 'no'}")
        if r.detected:
            hits.append((r.t_s, off, r.snr_db))
    if hits:
        best = max(hits, key=lambda h: h[2])
        print(f"signal seen in {len(hits)} of {len(rows)} slices, from {hits[0][0]:.0f} s to {hits[-1][0]:.0f} s. "
              f"Best SNR {best[2]:.1f} dB at {best[0]:.0f} s.")
    else:
        print("no slice shows a signal 1 dB or more above the noise at the expected place")
    print("noise_db and hump_db are relative to this recording only. They are not dBm.")
    if hits:
        clip = iq.clip_fraction(args.recording, args.rate, 2.0, best[0])
        if clip is not None:
            print(f"samples at the top or bottom of the 8 bit range at the strongest moment: {clip * 100:.2f}%"
                  + (". Above 1%: the gain is too high." if clip > 0.01 else ""))
    if args.csv and hits:
        with open(args.csv, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["t_s", "offset_hz", "snr_db"])
            for t, off, snr in hits:
                w.writerow([f"{t:.1f}", f"{off:.0f}", f"{snr:.2f}"])
        print(f"wrote {args.csv}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
