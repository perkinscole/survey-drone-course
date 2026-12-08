#!/usr/bin/env python3
"""Airtime table for a text message on every Meshtastic preset (Lesson 2).

Example:
  python3 tools/airtime.py --bytes 30 --max-percent 5 --transmissions 2
"""
import argparse

import _path  # noqa: F401
from commslab import lora


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--bytes", type=int, default=30, help="length of the text in bytes (default 30)")
    ap.add_argument("--max-percent", type=float, default=5.0, help="channel share you allow yourself (default 5)")
    ap.add_argument("--transmissions", type=int, default=2, help="times each message goes on air: sender plus relays (default 2)")
    args = ap.parse_args(argv)
    print(f"text of {args.bytes} bytes, {args.transmissions} transmission(s) each, at most {args.max_percent}% of the time on air")
    print("preset         SF  BW_kHz  rate_bps  airtime_s  sensitivity_dBm  min_interval_s")
    for name, (sf, bw, cr, _) in lora.PRESETS.items():
        t = lora.text_airtime_s(args.bytes, name)
        print(f"{name:<13}  {sf:>2}  {bw:>6}  {lora.bit_rate_bps(sf, bw, cr):>8.0f}  {t:>9.3f}  "
              f"{lora.sensitivity_dbm(name):>15.1f}  {lora.min_interval_s(t, args.max_percent, args.transmissions):>14.1f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
