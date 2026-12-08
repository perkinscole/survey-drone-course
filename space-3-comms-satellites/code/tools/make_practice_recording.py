#!/usr/bin/env python3
"""Write a made-up recording to practice the report tools on before your receiver arrives (Lesson 4).

It is noise plus a wide flat signal whose frequency slides the way Doppler
does, squeezed into half a minute. It is not a satellite signal and must
never go into your build record as a result.

Example:
  python3 tools/make_practice_recording.py practice.wav
  python3 tools/waterfall_report.py practice.wav --tuned 137.75 --signal 137.9 --slice 2
"""
import argparse

import numpy as np

import _path  # noqa: F401
from commslab import iq


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("out_wav")
    ap.add_argument("--seconds", type=int, default=30)
    ap.add_argument("--rate", type=int, default=512_000)
    args = ap.parse_args(argv)
    parts = []
    for s in range(args.seconds):
        x = (s + 0.5) / args.seconds * 2.0 - 1.0            # -1 at the start, +1 at the end
        doppler = -3000.0 * np.tanh(2.5 * x) / np.tanh(2.5)  # +3 kHz down to -3 kHz
        snr = 12.0 - 14.0 * x * x                            # strongest in the middle
        parts.append(iq.synth_signal(args.rate, 1.0, 150_000.0 + doppler, 110_000.0, snr, seed=s))
    iq.write_wav(args.out_wav, np.concatenate(parts), args.rate)
    print(f"wrote {args.out_wav}: {args.seconds} s at {args.rate} samples per second. Practice data, not a measurement.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
