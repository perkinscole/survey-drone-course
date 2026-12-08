"""Parachute sizing: descent rate, the fall it is equal to, and wind drift.

    python3 tools/recovery_report.py --mass-g 50 --diameter-mm 300 --from-m 170 --wind 4
    python3 tools/recovery_report.py --mass-g 50 --want-rate 4.5
    python3 tools/recovery_report.py --mass-g 30 --diameter-mm 300 --drop-m 4.0 --drop-s 1.5

--mass-g is what comes down: the rocket with the burned out motor.
"""
import argparse

import _path  # noqa: F401
from rocketlab import recovery


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--mass-g", type=float, required=True)
    ap.add_argument("--diameter-mm", type=float)
    ap.add_argument("--cd", type=float, default=0.8)
    ap.add_argument("--want-rate", type=float, help="descent rate you want, m/s")
    ap.add_argument("--from-m", type=float, help="height where the parachute opens")
    ap.add_argument("--wind", type=float, default=4.0, help="wind speed, m/s")
    ap.add_argument("--drop-m", type=float, help="drop test height")
    ap.add_argument("--drop-s", type=float, help="drop test time")
    a = ap.parse_args(argv)
    m = a.mass_g / 1000.0
    if a.want_rate:
        print("For %.1f m/s with %.0f g and cd %.2f: a round canopy %.0f mm across"
              % (a.want_rate, a.mass_g, a.cd, recovery.diameter_for_rate_mm(m, a.want_rate, a.cd)))
    if a.diameter_mm:
        area = recovery.canopy_area_m2(a.diameter_mm)
        if a.drop_m and a.drop_s:
            cd = recovery.cd_from_drop(m, area, a.drop_m, a.drop_s)
            print("Drop test: %.1f m in %.2f s from rest. Fitted cd %.2f, steady descent %.2f m/s"
                  % (a.drop_m, a.drop_s, cd, recovery.descent_rate_ms(m, area, cd)))
            print("  (height / time is only %.2f m/s, because the start from rest is slow)" % (a.drop_m / a.drop_s))
            return
        v = recovery.descent_rate_ms(m, area, a.cd)
        print("%.0f g under a %.0f mm canopy, cd %.2f: %.1f m/s" % (a.mass_g, a.diameter_mm, a.cd, v))
        print("  the same landing speed as a free fall from %.2f m" % recovery.equivalent_drop_height_m(v))
        if a.from_m:
            print("  from %.0f m: %.0f s in the air, %.0f m of drift in a %.0f m/s wind"
                  % (a.from_m, a.from_m / v, recovery.drift_m(a.from_m, v, a.wind), a.wind))


if __name__ == "__main__":
    main()
