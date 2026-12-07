"""A rehearsal model of the Lesson 3 test: fly slowly at one soft panel and
let the autopilot's simple avoidance stop the aircraft short.

THIS IS NOT ARDUPILOT'S CODE. It is a few lines that follow the idea in
ArduPilot's developer page on object avoidance: in Loiter the autopilot
knows its own speed, the distance to the barrier and its maximum
deceleration, and it shortens the pilot's requested velocity so the aircraft
can stop `AVOID_MARGIN` meters short. Use it to decide the test's numbers
and to see what each fault does. The real result comes from the real test.

    python3 -m avoid.stop_model --speed 1.0 --margin 2 --seen-from 5
    python3 -m avoid.stop_model --speed 1.0 --fault units
"""

import argparse
from dataclasses import dataclass

import numpy as np

FAULTS = ("none", "units", "orientation", "switch_off")


@dataclass
class Approach:
    final_gap_m: float        # distance to the panel when the aircraft has stopped
    hit: bool
    max_speed_m_s: float
    first_seen_m: float       # where the sensor first reported the panel, or nan
    time_s: float


def simulate(pilot_speed=1.0, start_gap=12.0, margin=2.0, avoid_accel=3.0,
             vehicle_accel=2.5, seen_from=6.0, sensor_min=0.1, latency_s=0.2,
             noise_m=0.03, fault="none", seed=0, dt=0.01, max_time=60.0):
    """pilot_speed    speed the pilot asks for with the stick held forward, m/s
    margin         AVOID_MARGIN, m
    avoid_accel    AVOID_ACCEL_MAX, m/s/s: the deceleration the limiter plans with
    vehicle_accel  how hard the aircraft can really change speed, m/s/s
    seen_from      distance at which YOUR sensor first reads YOUR panel, m
                   (your Lesson 1 measurement, never more than RNGFND1_MAX)
    fault          none, units (reading in cm taken as m), orientation
                   (sensor set as pointing down, so nothing is seen ahead),
                   switch_off (avoidance turned off on the transmitter switch)
    """
    if fault not in FAULTS:
        raise ValueError(f"fault must be one of {FAULTS}")
    rng = np.random.default_rng(seed)
    gap, v, t = float(start_gap), 0.0, 0.0
    vmax, first_seen = 0.0, float("nan")
    history = []  # delayed sensor readings
    delay = int(round(latency_s / dt))
    while t < max_time:
        true_reading = gap if sensor_min <= gap <= seen_from else None
        if true_reading is not None:
            true_reading = max(0.0, true_reading + rng.normal(0.0, noise_m))
            if np.isnan(first_seen):
                first_seen = gap
        history.append(true_reading)
        seen = history[-1 - delay] if len(history) > delay else None

        if fault == "orientation" or fault == "switch_off":
            seen = None
        if fault == "units" and seen is not None:
            seen = seen * 100.0

        want = pilot_speed
        if seen is not None:
            room = max(0.0, seen - margin)
            want = min(want, float(np.sqrt(2.0 * avoid_accel * room)))
        dv = np.clip(want - v, -vehicle_accel * dt, vehicle_accel * dt)
        v = max(0.0, v + dv)
        vmax = max(vmax, v)
        gap -= v * dt
        t += dt
        if gap <= 0.0:
            return Approach(0.0, True, vmax, first_seen, t)
        if v == 0.0 and t > 2.0:
            break
    return Approach(gap, False, vmax, first_seen, t)


def needed_range_m(speed, margin, decel, latency_s):
    """Sensor range needed to stop `margin` short from `speed`."""
    return margin + speed * latency_s + speed * speed / (2.0 * decel)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--speed", type=float, default=1.0)
    ap.add_argument("--margin", type=float, default=2.0)
    ap.add_argument("--seen-from", type=float, default=6.0)
    ap.add_argument("--avoid-accel", type=float, default=3.0)
    ap.add_argument("--vehicle-accel", type=float, default=2.5)
    ap.add_argument("--latency", type=float, default=0.2)
    ap.add_argument("--fault", choices=FAULTS, default="none")
    a = ap.parse_args(argv)
    r = simulate(a.speed, margin=a.margin, avoid_accel=a.avoid_accel, vehicle_accel=a.vehicle_accel,
                 seen_from=a.seen_from, latency_s=a.latency, fault=a.fault)
    need = needed_range_m(a.speed, a.margin, min(a.avoid_accel, a.vehicle_accel), a.latency)
    print(f"Pilot asks for {a.speed} m/s. Margin {a.margin} m. Panel readable from {a.seen_from} m. Fault: {a.fault}")
    print(f"Range needed by arithmetic: {need:.2f} m")
    if r.hit:
        print(f"RESULT: HIT the panel at {r.max_speed_m_s:.2f} m/s after {r.time_s:.1f} s")
    else:
        print(f"RESULT: stopped {r.final_gap_m:.2f} m from the panel (first seen at {r.first_seen_m:.2f} m)")
        short = a.margin - r.final_gap_m
        if short <= 0.0:
            print("        margin kept")
        else:
            print(f"        {short:.2f} m inside the margin. Delay and a slower real aircraft eat margin:")
            print("        the test card's pass limit is a stop 1.0 m or more from the panel")


if __name__ == "__main__":
    main()
