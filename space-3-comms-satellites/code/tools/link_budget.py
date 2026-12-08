#!/usr/bin/env python3
"""Link budget calculator (Lesson 1).

Examples:
  python3 tools/link_budget.py --distance 500
  python3 tools/link_budget.py --distance 500 --h-tx 1.5 --h-rx 1.5
  python3 tools/link_budget.py --distance 500 --h-tx 30 --h-rx 1.5 --preset LONG_FAST
  python3 tools/link_budget.py --freq 2437 --dbm-table=-38,-45,-50,-57
"""
import argparse

import _path  # noqa: F401
from commslab import linkbudget as lb
from commslab import lora


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--freq", type=float, default=915.0, help="frequency in MHz (default 915)")
    ap.add_argument("--distance", type=float, help="distance in meters")
    ap.add_argument("--tx-dbm", type=float, default=22.0, help="transmit power in dBm (default 22, the Meshtastic table value)")
    ap.add_argument("--tx-gain", type=float, default=0.0, help="transmit antenna gain in dBi (default 0)")
    ap.add_argument("--rx-gain", type=float, default=0.0, help="receive antenna gain in dBi (default 0)")
    ap.add_argument("--other-loss", type=float, default=0.0, help="any other loss in dB: cable, body, trees")
    ap.add_argument("--h-tx", type=float, help="transmit antenna height in meters (turns on the flat ground model)")
    ap.add_argument("--h-rx", type=float, help="receive antenna height in meters")
    ap.add_argument("--sensitivity", type=float, help="weakest decodable signal in dBm, for a radio that is not a Meshtastic node")
    ap.add_argument("--preset", default="LONG_FAST", help="Meshtastic modem preset (default LONG_FAST)")
    ap.add_argument("--dbm-table", help="comma separated received levels in dBm at 1, 2, 4, 8, 16, 32 m, for example your Wi-Fi readings")
    args = ap.parse_args(argv)

    print(f"frequency {args.freq:.0f} MHz, wavelength {lb.wavelength_m(args.freq):.3f} m")
    if args.sensitivity is not None:
        sens = args.sensitivity
        print(f"weakest decodable signal {sens:.0f} dBm (the value you gave)")
    else:
        sens = lora.sensitivity_dbm(args.preset)
        print(f"preset {args.preset.upper()}: weakest decodable signal about {sens:.0f} dBm (Meshtastic table)")

    if args.dbm_table:
        levels = [float(x) for x in args.dbm_table.split(",")]
        readings = levels
        distances = [1, 2, 4, 8, 16, 32][: len(levels)]
        print("\nYour measured levels against free space scaled from your 1 m reading:")
        print("distance_m  measured_dbm  free_space_from_1m_dbm")
        for d, level in zip(distances, levels):
            model = levels[0] - (lb.fspl_db(d, args.freq) - lb.fspl_db(1, args.freq))
            print(f"{d:>10}  {level:>12.1f}  {model:>22.1f}")
        if len(readings) >= 2:
            n, at_1m = lb.fit_exponent(distances, levels)
            print(f"fitted exponent n = {n:.2f} (free space is 2). Fitted level at 1 m = {at_1m:.1f} dBm")

    if args.distance:
        loss = lb.path_loss_db(args.distance, args.freq, args.h_tx, args.h_rx)
        free = lb.fspl_db(args.distance, args.freq)
        rx = lb.received_dbm(args.tx_dbm, args.tx_gain, args.rx_gain, loss, args.other_loss)
        print(f"\ndistance {args.distance:.0f} m")
        print(f"free space loss      {free:7.1f} dB")
        if args.h_tx and args.h_rx:
            brk = lb.break_distance_m(args.h_tx, args.h_rx, args.freq)
            print(f"break distance       {brk:7.0f} m (heights {args.h_tx} m and {args.h_rx} m)")
            print(f"best-case path loss  {loss:7.1f} dB ({'flat ground' if loss > free else 'free space'} model)")
        print(f"received level       {rx:7.1f} dBm")
        print(f"margin               {lb.margin_db(rx, sens):7.1f} dB above {sens:.0f} dBm")
        print(f"Fresnel radius at the midpoint {lb.fresnel_radius_m(args.distance / 2, args.distance / 2, args.freq):.1f} m, "
              f"clear height wanted {lb.fresnel_clearance_m(args.distance, args.freq):.1f} m")
        allowed = args.tx_dbm + args.tx_gain + args.rx_gain - args.other_loss - sens
        reach = lb.max_range_m(allowed, args.freq, args.h_tx, args.h_rx)
        print(f"best-case reach with zero margin: {reach / 1000:.1f} km. Real reach is far shorter: see Lesson 1")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
