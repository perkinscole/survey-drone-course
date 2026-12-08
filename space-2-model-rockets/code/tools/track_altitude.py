"""Altitude from angles measured with an inclinometer.

    python3 tools/track_altitude.py --baseline 100 --angle 52 --eye 1.6
    python3 tools/track_altitude.py --baseline 200 --angle 48 --angle-b 61 --eye 1.6

One angle: the tracker stands --baseline metres from the pad.
Two angles: two trackers on opposite sides of the pad, --baseline metres apart.
"""
import argparse

import _path  # noqa: F401
from rocketlab import tracking


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--baseline", type=float, required=True)
    ap.add_argument("--angle", type=float, required=True)
    ap.add_argument("--angle-b", type=float)
    ap.add_argument("--eye", type=float, default=0.0, help="height of the tracker's eye above the pad")
    a = ap.parse_args(argv)
    if a.angle_b is None:
        h = tracking.single_station_m(a.baseline, a.angle, a.eye)
        err = tracking.single_station_error_m(a.baseline, a.angle, 2.0)
        print("Single station: %.0f m. A 2 degree error in the angle moves it by %.0f m." % (h, err))
        print("This assumes the rocket was straight above the pad at its peak.")
    else:
        h = tracking.two_station_inline_m(a.baseline, a.angle, a.angle_b, a.eye)
        print("Two stations in line: %.0f m." % h)
        print("Drift along the line between the trackers is cancelled. Drift across it is not.")
    return h


if __name__ == "__main__":
    main()
