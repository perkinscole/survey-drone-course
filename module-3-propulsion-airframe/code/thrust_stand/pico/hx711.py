"""Small HX711 reader for MicroPython (Raspberry Pi Pico).

The HX711 is a 24-bit amplifier and converter for load cells. It has two
signal pins:

  DT  (data out)  goes low when a new reading is ready.
  SCK (clock in)  the Pico pulses this 25 times. On each of the first 24
                  pulses the HX711 puts out one bit, most significant first.
                  The 25th pulse selects channel A with gain 128 for the
                  next reading.

Holding SCK high for longer than about 60 microseconds puts the chip to
sleep, so interrupts are switched off while the 25 pulses are sent.

This file has no MicroPython-only imports at the top, so the tests can run
it on a laptop with fake pins. Pass in two pin objects that have value().
"""

import time

try:  # MicroPython on the Pico
    from machine import disable_irq, enable_irq
except ImportError:  # laptop, for tests
    def disable_irq():
        return None

    def enable_irq(_state):
        return None


def twos_complement_24(value):
    """Turn a raw 24-bit number into a signed integer."""
    if value & 0x800000:
        value -= 0x1000000
    return value


class HX711:
    def __init__(self, data_pin, clock_pin):
        self.data = data_pin
        self.clock = clock_pin
        self.clock.value(0)

    def ready(self):
        return self.data.value() == 0

    def read_raw(self, timeout_ms=1000):
        """Return one signed 24-bit reading. Raises OSError if the chip is silent."""
        waited = 0
        while not self.ready():
            time.sleep(0.001)
            waited += 1
            if waited > timeout_ms:
                raise OSError("HX711 not ready. Check DT, SCK, VCC and GND.")

        value = 0
        state = disable_irq()
        try:
            for _ in range(24):
                self.clock.value(1)
                value = (value << 1) | self.data.value()
                self.clock.value(0)
            # 25th pulse: next reading is channel A, gain 128
            self.clock.value(1)
            self.clock.value(0)
        finally:
            enable_irq(state)
        return twos_complement_24(value)

    def read_average(self, count=10):
        total = 0
        for _ in range(count):
            total += self.read_raw()
        return total / count
