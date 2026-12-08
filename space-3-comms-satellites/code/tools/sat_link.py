#!/usr/bin/env python3
"""Link budget from a satellite to your antenna, at several elevations (Lesson 3).

The transmit figure is EIRP: the satellite's power plus its antenna gain.
The default of 37 dBm (5 W) is an assumption for practice, not a published
figure for any satellite. Your own measurement in Build Session B replaces it.

Example:
  python3 tools/sat_link.py --freq 137.9 --altitude 820 --eirp-dbm 37 --rx-gain 2 --bandwidth 120000 --noise-figure 6
"""
import argparse

import _path  # noqa: F401
from commslab import orbit, satlink


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--freq", type=float, default=137.9, help="MHz")
    ap.add_argument("--altitude", type=float, default=820.0, help="km")
    ap.add_argument("--eirp-dbm", type=float, default=37.0, help="satellite power plus antenna gain, dBm (assumed 37)")
    ap.add_argument("--rx-gain", type=float, default=2.0, help="your antenna's gain in dBi (a dipole is about 2)")
    ap.add_argument("--bandwidth", type=float, default=120_000.0, help="width of the signal in Hz")
    ap.add_argument("--noise-figure", type=float, default=6.0, help="noise your receiver and surroundings add, dB")
    ap.add_argument("--polarization-loss", type=float, default=3.0, help="dB (3 for a straight antenna on a circular signal)")
    ap.add_argument("--other-loss", type=float, default=0.0, help="cable and anything else, dB")
    args = ap.parse_args(argv)
    print("elevation_deg  range_km  path_loss_db  received_dbm  noise_dbm  snr_db  light_time_ms")
    for el in (90, 60, 30, 20, 10, 5):
        k = satlink.downlink(args.eirp_dbm, args.freq, args.altitude, el, args.rx_gain, args.bandwidth,
                             args.noise_figure, args.polarization_loss, args.other_loss)
        print(f"{el:>13}  {k.range_km:>8.0f}  {k.fspl_db:>12.1f}  {k.rx_dbm:>12.1f}  {k.noise_dbm:>9.1f}  "
              f"{k.snr_db:>6.1f}  {orbit.light_time_s(k.range_km) * 1000:>13.1f}")
    print("One way light time for comparison: geostationary orbit (35,786 km) "
          f"{orbit.light_time_s(35_786) * 1000:.0f} ms, the Moon (384,400 km) {orbit.light_time_s(384_400):.2f} s.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
