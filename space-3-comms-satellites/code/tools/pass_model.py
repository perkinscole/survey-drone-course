#!/usr/bin/env python3
"""Doppler shift and path loss over one model pass (Lesson 3).

A circular orbit and a round Earth: see commslab/orbit.py. Use it to learn
the shape of a pass. Real times come from tools/predict_passes.py.

Examples:
  python3 tools/pass_model.py --altitude 820 --max-elevation 60 --freq 137.9
  python3 tools/pass_model.py --altitude 420 --max-elevation 30 --freq 145.8 --step 30
"""
import argparse

import _path  # noqa: F401
from commslab import linkbudget as lb
from commslab import orbit


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--altitude", type=float, default=820.0, help="orbit height in km (default 820)")
    ap.add_argument("--max-elevation", type=float, default=60.0, help="highest point of the pass in degrees (default 60)")
    ap.add_argument("--freq", type=float, default=137.9, help="frequency in MHz (default 137.9)")
    ap.add_argument("--step", type=float, default=60.0, help="seconds between rows (default 60)")
    ap.add_argument("--min-elevation", type=float, default=0.0, help="start and end the pass at this elevation (default 0)")
    args = ap.parse_args(argv)

    print(f"orbit at {args.altitude:.0f} km: speed {orbit.orbit_speed_km_s(args.altitude):.2f} km/s, "
          f"one orbit every {orbit.orbit_period_s(args.altitude) / 60:.1f} min")
    print(f"visible from a circle {orbit.footprint_radius_km(args.altitude):.0f} km in radius on the ground")
    track = orbit.pass_track(args.altitude, args.max_elevation, args.freq * 1e6, 1.0, args.min_elevation)
    print(f"pass reaching {args.max_elevation:.0f} degrees lasts {(track[-1].t_s - track[0].t_s) / 60:.1f} min "
          f"above {args.min_elevation:.0f} degrees")
    print("t_s    elevation_deg  range_km  path_loss_db  range_rate_km_s  doppler_hz")
    half = int(track[-1].t_s)
    for p in track:
        if int(p.t_s) % int(args.step) == 0 or abs(p.t_s) == half:
            print(f"{p.t_s:>5.0f}  {p.elevation_deg:>13.1f}  {p.range_km:>8.0f}  "
                  f"{lb.fspl_db(p.range_km * 1000.0, args.freq):>12.1f}  {p.range_rate_km_s:>15.2f}  {p.doppler_hz:>10.0f}")
    top = max(p.doppler_hz for p in track)
    print(f"Doppler runs from +{top:.0f} Hz to -{top:.0f} Hz. It passes zero at closest approach.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
