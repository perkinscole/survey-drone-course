"""How fast is too fast for a given sensor?

Two answers to the same question:

1. Arithmetic. To stop short of an obstacle you need
       reaction distance + braking distance + margin <= sensor range
   where reaction distance is speed x latency and braking distance is
   speed squared / (2 x deceleration).
2. Experiment. Fly straight at one trunk in the model and see where the
   vehicle ends up, then fly whole forests at rising speed and count crashes.

Run:  python3 -m forest_sim.speed_limit --range 6 --margin 2 --decel 2.5 --latency 0.3
"""

import argparse

import numpy as np

from .forest import Forest, make_forest
from .planners import ReactivePlanner
from .sim import fly


def stopping_distance_m(speed, decel, latency_s):
    """Distance covered from the moment the obstacle could first be seen to
    standstill: speed x latency, plus speed squared / (2 x decel)."""
    return speed * latency_s + speed * speed / (2.0 * decel)


def brake_test(speed, sensor_range, decel, latency_s, dt=0.01):
    """Drive straight at a wall at `speed`. Brake at full `decel`, starting
    latency_s after the wall comes within sensor_range. Returns the distance
    left to the wall when the vehicle has stopped. Negative means it hit."""
    gap = sensor_range + 5.0
    v = speed
    seen_at = None
    t = 0.0
    while v > 0.0:
        if seen_at is None and gap <= sensor_range:
            seen_at = t
        if seen_at is not None and t - seen_at >= latency_s:
            v = max(0.0, v - decel * dt)
        gap -= v * dt
        t += dt
    return gap


def forest_sweep(speeds, sensor_range, stems_per_hectare=400, seeds=20,
                 a_max=2.5, latency_s=0.3, margin=0.5):
    rows = []
    for v in speeds:
        res = [fly(make_forest(stems_per_hectare, s),
                   ReactivePlanner(sensor_range=sensor_range, margin=margin),
                   v_max=v, a_max=a_max, latency_s=latency_s) for s in range(seeds)]
        rows.append((v, sum(r.success for r in res), sum(r.collided for r in res),
                     sum(r.stuck for r in res), seeds))
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--range", type=float, default=6.0, help="sensor range, m")
    ap.add_argument("--margin", type=float, default=2.0, help="distance to keep from the obstacle, m")
    ap.add_argument("--decel", type=float, default=2.5, help="braking deceleration, m/s/s")
    ap.add_argument("--latency", type=float, default=0.3, help="sensing and reaction delay, s")
    ap.add_argument("--density", type=float, default=400, help="stems per hectare for the forest sweep")
    ap.add_argument("--seeds", type=int, default=20)
    a = ap.parse_args(argv)

    print(f"Sensor range {a.range} m, margin {a.margin} m, decel {a.decel} m/s/s, latency {a.latency} s")
    print("\nStraight at one wall:")
    print(" speed  stop dist  gap left  keeps margin")
    for v in np.arange(1.0, 8.01, 0.5):
        d = stopping_distance_m(v, a.decel, a.latency)
        gap = brake_test(v, a.range, a.decel, a.latency)
        print(f" {v:5.1f}  {d:8.2f}  {gap:8.2f}  {'yes' if gap >= a.margin else 'NO'}")
    print(f"\nWhole forests at {a.density:.0f} stems per hectare, reactive planner, {a.seeds} forests per speed:")
    print(" speed  reached  crashed  stuck")
    for v, ok, hit, stuck, n in forest_sweep([1, 2, 3, 4, 5, 6], a.range, a.density, a.seeds,
                                             a_max=a.decel, latency_s=a.latency):
        print(f" {v:5.1f}  {ok:4d}/{n}  {hit:7d}  {stuck:5d}")


if __name__ == "__main__":
    main()
