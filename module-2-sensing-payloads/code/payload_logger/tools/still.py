#!/usr/bin/env python3
"""Take test photos on the Pi with focus and exposure locked. Needs the real camera.

    python tools/still.py -o target.jpg --lens-position 0.5 --exposure-us 2000 --gain 1.0
    python tools/still.py -o sweep.jpg --lens-position 0.0 0.1 0.2 0.3      # one photo per focus setting
    python tools/still.py -o walk.jpg --count 10 --interval 2               # timed series

Prints what the camera reports for each photo and how long each capture took.
Lens position is in dioptres: 1 divided by the focus distance in meters.
"""

from __future__ import annotations

import argparse
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("-o", "--out", required=True, help="file name. A number or the lens position is added before .jpg")
    p.add_argument("--lens-position", type=float, nargs="+", default=[0.0])
    p.add_argument("--exposure-us", type=int, required=True)
    p.add_argument("--gain", type=float, default=1.0)
    p.add_argument("--count", type=int, default=1)
    p.add_argument("--interval", type=float, default=0.0, help="seconds between photos in a series")
    args = p.parse_args(argv)

    from payload_logger.camera import PiCamera  # needs picamera2, so only on the Pi

    stem, ext = os.path.splitext(args.out)
    ext = ext or ".jpg"
    for lens in args.lens_position:
        cam = PiCamera(args.exposure_us, args.gain, lens)
        try:
            for i in range(args.count):
                name = f"{stem}_lp{lens:.2f}_{i + 1:03d}{ext}" if (args.count > 1 or len(args.lens_position) > 1) else stem + ext
                t0 = time.monotonic()
                info = cam.capture(name)
                took = time.monotonic() - t0
                print(f"{name}: exposure {info.exposure_us} us, gain {info.analogue_gain}, "
                      f"lens position {info.lens_position}, capture took {took:.2f} s")
                if args.interval and i + 1 < args.count:
                    time.sleep(max(0.0, args.interval - took))
        finally:
            cam.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
