"""Hardware checkout, one part at a time, on the Pi. Wheels off the ground.

    python3 tools/checkout.py motors     each side forward then back, 1 s each (needs no sensors)
    python3 tools/checkout.py drive --left 1 --right 1 --seconds 5     timed drive (needs no sensors)
    python3 tools/checkout.py encoders   counts for 5 s while you turn wheels or run motors
    python3 tools/checkout.py sonar      ten range readings
    python3 tools/checkout.py imu        ten gyro, tilt and battery readings
    python3 tools/checkout.py speed      full command for 3 s, prints ticks and turns per minute
    python3 tools/checkout.py power --seconds 5    drives at the configured command, prints mean volts, amps, watts

NOT TESTED ON HARDWARE: see roverlab/hardware.py.
"""

import argparse
import time

import _common as c


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("what", choices=["motors", "drive", "encoders", "sonar", "imu", "speed", "power"])
    ap.add_argument("--left", type=float, default=1.0, help="drive: left command, -1 to 1")
    ap.add_argument("--right", type=float, default=1.0, help="drive: right command, -1 to 1")
    ap.add_argument("--seconds", type=float, default=3.0, help="drive: how long, 10 s at most")
    ap.add_argument("--config")
    a = ap.parse_args(argv)
    cfg = c.load_config(a.config)
    if a.what in ("motors", "drive"):
        from roverlab.hardware import MotorsOnly
        hw = MotorsOnly()
    else:
        hw = c.make_rover(cfg, True)
    try:
        if a.what == "drive":
            hw.set_motors(a.left, a.right)
            time.sleep(min(10.0, a.seconds))
            hw.set_motors(0, 0)
        elif a.what == "motors":
            for name, l, r in (("LEFT forward", 0.6, 0), ("LEFT backward", -0.6, 0),
                               ("RIGHT forward", 0, 0.6), ("RIGHT backward", 0, -0.6)):
                print(name)
                hw.set_motors(l, r)
                time.sleep(1.0)
                hw.set_motors(0, 0)
                time.sleep(1.0)
        elif a.what == "encoders":
            start = hw.read_ticks()
            for _ in range(10):
                time.sleep(0.5)
                t = hw.read_ticks()
                print(f"left {t[0] - start[0]:5d}   right {t[1] - start[1]:5d}")
        elif a.what == "sonar":
            for _ in range(10):
                time.sleep(0.3)
                print(f"range {hw.read_sensors()['range_m']}")
        elif a.what == "imu":
            for _ in range(10):
                time.sleep(0.3)
                s = hw.read_sensors()
                print(f"gyro {s['gyro_dps']:7.2f} deg/s   tilt {s['tilt_deg']:5.1f} deg   "
                      f"motor pack {s['battery_v']:.2f} V   {s['motor_current_a']:.2f} A")
        elif a.what == "power":
            rows = []
            hw.set_motors(cfg.drive_command, cfg.drive_command)
            end = time.monotonic() + min(10.0, a.seconds)
            while time.monotonic() < end:
                time.sleep(0.1)
                s = hw.read_sensors()
                rows.append((s["battery_v"], s["motor_current_a"]))
            hw.set_motors(0, 0)
            v = sum(r[0] for r in rows) / len(rows)
            i = sum(r[1] for r in rows) / len(rows)
            print(f"motor pack while driving: {v:.2f} V, {i:.2f} A, {v * i:.2f} W (mean of {len(rows)} readings)")
        else:
            start = hw.read_ticks()
            hw.set_motors(1.0, 1.0)
            time.sleep(3.0)
            hw.set_motors(0, 0)
            t = hw.read_ticks()
            for name, n in (("left", t[0] - start[0]), ("right", t[1] - start[1])):
                rpm = n / cfg.ticks_per_rev / 3.0 * 60.0
                print(f"{name}: {n} ticks in 3 s = {rpm:.0f} turns per minute")
    finally:
        hw.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
