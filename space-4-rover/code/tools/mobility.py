"""Lesson 1: speed and slope numbers for your rover.

    python3 tools/mobility.py --mass 0.75 --wheel 0.063 --rpm 185 --stall-kgcm 0.6
"""

import argparse

import _path  # noqa: F401
from roverlab import mobility as m


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--mass", type=float, default=0.75, help="rover mass in kg")
    ap.add_argument("--wheel", type=float, default=0.063, help="wheel diameter in m")
    ap.add_argument("--rpm", type=float, default=185, help="no-load wheel speed in turns per minute")
    ap.add_argument("--stall-kgcm", type=float, default=0.6, help="stall torque of one motor in kg.cm at your battery voltage")
    ap.add_argument("--wheels", type=int, default=4, help="driven wheels")
    ap.add_argument("--friction", type=float, default=0.6, help="friction coefficient, tread on your ramp")
    ap.add_argument("--half-track", type=float, default=0.075, help="half the track width in m")
    ap.add_argument("--cg-height", type=float, default=0.05, help="height of the center of gravity in m")
    a = ap.parse_args(argv)
    stall = a.stall_kgcm * m.KGCM_TO_NM
    print(f"No-load speed:          {m.wheel_speed_m_s(a.rpm, a.wheel):.2f} m/s  ({a.rpm:g} rpm x pi x {a.wheel:g} m / 60)")
    print(f"Stall torque per motor: {stall:.3f} N.m  ({a.stall_kgcm:g} kg.cm x 0.0981)")
    for deg in (5, 10, 15, 20, 30):
        t = m.torque_per_wheel_nm(a.mass, deg, a.wheel, a.wheels)
        print(f"  {deg:2d} deg slope: {m.slope_force_n(a.mass, deg):.2f} N down the slope, "
              f"{t:.4f} N.m per wheel, {100 * t / stall:.0f}% of stall")
    print(f"Torque limit (half of stall usable): {m.torque_limited_slope_deg(a.mass, a.wheel, a.wheels, stall):.0f} deg")
    print(f"Grip limit (friction {a.friction:g}):          {m.grip_limited_slope_deg(a.friction):.0f} deg")
    print(f"Tip-over limit, sideways:            {m.tip_over_slope_deg(a.half_track, a.cg_height):.0f} deg")
    print("The lowest of the three is your prediction. Then measure.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
