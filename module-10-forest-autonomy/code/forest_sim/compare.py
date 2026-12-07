"""Compare the two planners on random forests of rising density.

Run:  python3 -m forest_sim.compare
      python3 -m forest_sim.compare --densities 200 600 1000 --seeds 30 --speed 2 --csv out.csv
      python3 -m forest_sim.compare --fov 90 --latency 0.3 --trunk-radius 0.01 0.05

Each row is one planner at one density over `seeds` random forests:
  reached   flights that got to the goal without touching a trunk
  crashed   flights that touched a trunk
  stuck     flights that stopped in a dead end (reactive) or had no path (astar)
  length    mean path length of the flights that reached the goal, m
  closest   smallest gap seen in any flight between the vehicle's edge and a trunk, m
"""

import argparse
import csv

import numpy as np

from .forest import make_forest
from .planners import GridAStar, ReactivePlanner
from .sim import fly


def run(densities, seeds, speed, sensor_range, margin, a_max=3.0, latency_s=0.0,
        fov_deg=360.0, trunk_radius=(0.08, 0.30)):
    rows = []
    for dens in densities:
        for make in (lambda: ReactivePlanner(sensor_range=sensor_range, margin=margin, fov_deg=fov_deg),
                     lambda: GridAStar(margin=margin)):
            res = [fly(make_forest(dens, s, r_min=trunk_radius[0], r_max=trunk_radius[1]), make(),
                       v_max=speed, a_max=a_max, latency_s=latency_s)
                   for s in range(seeds)]
            ok = [r for r in res if r.success]
            rows.append({
                "stems_per_ha": dens,
                "planner": make().name,
                "flights": seeds,
                "reached": len(ok),
                "crashed": sum(r.collided for r in res),
                "stuck": sum(r.stuck for r in res),
                "mean_length_m": round(float(np.mean([r.path_length_m for r in ok])), 1) if ok else "",
                "closest_m": round(min(r.closest_approach_m for r in res), 2),
            })
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--densities", type=float, nargs="+", default=[100, 300, 600, 1000, 1500])
    ap.add_argument("--seeds", type=int, default=20)
    ap.add_argument("--speed", type=float, default=2.0, help="m/s")
    ap.add_argument("--range", type=float, default=6.0, help="sensor range for the reactive planner, m")
    ap.add_argument("--margin", type=float, default=0.5, help="gap both planners try to keep, m")
    ap.add_argument("--latency", type=float, default=0.0, help="command delay, s")
    ap.add_argument("--fov", type=float, default=360.0, help="reactive planner's field of view, degrees")
    ap.add_argument("--trunk-radius", type=float, nargs=2, default=[0.08, 0.30], metavar=("MIN", "MAX"),
                    help="smallest and largest trunk radius, m")
    ap.add_argument("--csv", help="also write the table to this file")
    a = ap.parse_args(argv)
    rows = run(a.densities, a.seeds, a.speed, a.range, a.margin, latency_s=a.latency,
               fov_deg=a.fov, trunk_radius=tuple(a.trunk_radius))
    print(f"{'stems/ha':>8} {'planner':>9} {'reached':>8} {'crashed':>8} {'stuck':>6} {'length':>7} {'closest':>8}")
    for r in rows:
        print(f"{r['stems_per_ha']:8.0f} {r['planner']:>9} {r['reached']:5d}/{r['flights']:<2d} "
              f"{r['crashed']:8d} {r['stuck']:6d} {str(r['mean_length_m']):>7} {r['closest_m']:8.2f}")
    if a.csv:
        with open(a.csv, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
        print("wrote", a.csv)


if __name__ == "__main__":
    main()
