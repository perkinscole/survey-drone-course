#!/usr/bin/env python3
"""Leg length of a dipole or V-dipole for a frequency (Lesson 4).

Example:
  python3 tools/dipole.py --freq 137.9
"""
import argparse

import _path  # noqa: F401
from commslab import antenna
from commslab import linkbudget as lb


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--freq", type=float, required=True, help="MHz")
    ap.add_argument("--shortening", type=float, default=0.98, help="default 0.98")
    args = ap.parse_args(argv)
    wl = lb.wavelength_m(args.freq)
    leg = antenna.dipole_leg_cm(args.freq, args.shortening)
    print(f"frequency {args.freq} MHz, wavelength {wl:.3f} m, quarter wavelength {wl * 25:.1f} cm")
    print(f"each leg: {leg:.1f} cm ({leg / 2.54:.1f} in), measured from the center of the antenna to the tip")
    print("V-dipole for a satellite: two legs, 120 degrees apart, flat and level, the open side of the V facing north or south")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
