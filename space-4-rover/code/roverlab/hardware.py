"""The real rover: the same five methods as roverlab/sim.py, on a Raspberry Pi.

NOT TESTED ON HARDWARE. No rover existed when this was written. It was
written from the gpiozero source (version 2.0.1) and the Adafruit product
pages. Lesson 1 and Lesson 2 check each method on your rover one at a time
before the executive is allowed to use it. Where your rover disagrees with
this file, the rover is right: fix the file and note it in TO-VERIFY.md.

Needs, on the Pi only:
    pip install gpiozero lgpio adafruit-circuitpython-lsm6ds adafruit-circuitpython-ina219

Pins are BCM GPIO numbers. They must match diagrams/l1-build-wiring.svg and
your own wiring record.
"""

import math
import time

PINS = {
    "left_in1": 17, "left_in2": 27,     # header pins 11 and 13
    "right_in1": 22, "right_in2": 23,   # header pins 15 and 16
    "enc_left": 24, "enc_right": 25,    # header pins 18 and 22
    "sonar_trig": 18, "sonar_echo": 4,  # header pins 12 and 7
}


class MotorsOnly:
    """Lesson 1, before any sensor is wired: the two drivers and nothing else."""

    def __init__(self, pins=None):
        from gpiozero import Motor

        p = dict(PINS, **(pins or {}))
        self.left = Motor(p["left_in1"], p["left_in2"])
        self.right = Motor(p["right_in1"], p["right_in2"])

    def set_motors(self, left, right):
        self.left.value = max(-1.0, min(1.0, left))
        self.right.value = max(-1.0, min(1.0, right))

    def close(self):
        self.set_motors(0, 0)
        self.left.close()
        self.right.close()


class PiRover:
    def __init__(self, cfg, pins=None, use_imu=True):
        from gpiozero import DigitalInputDevice, DistanceSensor, Motor

        p = dict(PINS, **(pins or {}))
        self.cfg = cfg
        self.left = Motor(p["left_in1"], p["left_in2"])
        self.right = Motor(p["right_in1"], p["right_in2"])
        self.ticks = [0, 0]
        # The photo interrupter output is open collector: it can only pull the
        # line low. The Pi's own pull-up resistor holds it at 3.3 V otherwise.
        self.enc_left = DigitalInputDevice(p["enc_left"], pull_up=True)
        self.enc_right = DigitalInputDevice(p["enc_right"], pull_up=True)
        self.enc_left.when_activated = lambda: self._count(0)
        self.enc_right.when_activated = lambda: self._count(1)
        self.sonar = DistanceSensor(echo=p["sonar_echo"], trigger=p["sonar_trig"],
                                    max_distance=cfg.sonar_max_m, queue_len=3)
        self.imu = None
        if use_imu:
            import board
            from adafruit_lsm6ds.lsm6dsox import LSM6DSOX
            self.imu = LSM6DSOX(board.I2C())
        self.ina = None
        if use_imu:
            try:
                from adafruit_ina219 import INA219
                self.ina = INA219(board.I2C())
            except Exception:
                self.ina = None  # no power monitor found: BATTERY_LOW cannot trip

    def _count(self, side):
        self.ticks[side] += 1

    def now(self):
        return time.monotonic()

    def set_motors(self, left, right):
        self.left.value = max(-1.0, min(1.0, left))
        self.right.value = max(-1.0, min(1.0, right))

    def read_ticks(self):
        return tuple(self.ticks)

    def read_sensors(self):
        gyro_dps, tilt_deg = 0.0, 0.0
        if self.imu is not None:
            ax, ay, az = self.imu.acceleration      # m/s/s
            gx, gy, gz = self.imu.gyro              # radians per second
            gyro_dps = math.degrees(gz)             # board flat, Z axis up
            tilt_deg = math.degrees(math.atan2(math.hypot(ax, ay), abs(az)))
        try:
            rng = self.sonar.distance               # meters
        except Exception:
            rng = None
        # The INA219 sits in the motor pack's positive wire. bus_voltage is the
        # pack voltage in volts, current is in milliamps. With no INA219 the
        # voltage reads 9.9 so the BATTERY_LOW monitor never trips: know that
        # you have switched a monitor off.
        volts = self.ina.bus_voltage if self.ina else 9.9
        amps = self.ina.current / 1000.0 if self.ina else 0.0
        return {"range_m": rng, "gyro_dps": gyro_dps, "tilt_deg": tilt_deg, "battery_v": volts,
                "motor_current_a": amps}

    def advance(self, dt):
        time.sleep(dt)

    def close(self):
        self.set_motors(0, 0)
        for d in (self.left, self.right, self.enc_left, self.enc_right, self.sonar):
            d.close()
