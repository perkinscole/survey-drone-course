"""Thrust stand firmware for the Raspberry Pi Pico (MicroPython).

Wiring (see ../../../diagrams/l2-stand-wiring.svg):

  HX711 VCC -> Pico 3V3(OUT), physical pin 36
  HX711 GND -> Pico GND,      physical pin 38
  HX711 DT  -> Pico GP16,     physical pin 21
  HX711 SCK -> Pico GP17,     physical pin 22

Copy hx711.py, scale_math.py and this file to the Pico. It prints one CSV row
per reading on the USB serial port:

  time_ms,raw,grams,mark

Type commands into the same serial port, then Enter:

  tare        set zero with nothing hanging and the motor stopped
  cal 500     a known 500 g weight is hanging at the motor right now
  mark 30     label the rows that follow as the 30% throttle step

Lines that start with "#" are messages, not data.
"""

import json
import sys
import time

import select
from machine import Pin

from hx711 import HX711
from scale_math import counts_per_gram, parse_command, to_grams

DATA_GPIO = 16
CLOCK_GPIO = 17
CAL_FILE = "cal.json"


def load_cal():
    try:
        with open(CAL_FILE) as f:
            return json.load(f)
    except (OSError, ValueError):
        return {"offset": 0, "counts_per_gram": 1.0}


def save_cal(cal):
    with open(CAL_FILE, "w") as f:
        json.dump(cal, f)


def main():
    hx = HX711(Pin(DATA_GPIO, Pin.IN), Pin(CLOCK_GPIO, Pin.OUT))
    cal = load_cal()
    mark = 0.0
    poller = select.poll()
    poller.register(sys.stdin, select.POLLIN)
    start = time.ticks_ms()
    print("# thrust stand ready. offset=%s counts_per_gram=%s" % (cal["offset"], cal["counts_per_gram"]))
    print("time_ms,raw,grams,mark")

    while True:
        if poller.poll(0):
            command, value = parse_command(sys.stdin.readline())
            if command == "tare":
                cal["offset"] = hx.read_average(20)
                save_cal(cal)
                print("# tare done. offset=%s" % cal["offset"])
            elif command == "cal":
                try:
                    cal["counts_per_gram"] = counts_per_gram(hx.read_average(20), cal["offset"], value)
                    save_cal(cal)
                    print("# cal done. counts_per_gram=%s" % cal["counts_per_gram"])
                except ValueError as err:
                    print("# cal failed: %s" % err)
            elif command == "mark":
                mark = value
                print("# mark %s" % mark)
            else:
                print("# commands: tare | cal <grams> | mark <throttle percent>")

        raw = hx.read_raw()
        grams = to_grams(raw, cal["offset"], cal["counts_per_gram"])
        print("%d,%d,%.1f,%g" % (time.ticks_diff(time.ticks_ms(), start), raw, grams, mark))


main()
