"""Build Session A, Part 2: step a body around the Earth and watch its energy.

Examples:
  python3 tools/orbit_sim.py --table
  python3 tools/orbit_sim.py --method euler --dt 10 --orbits 10 --svg euler.svg
  python3 tools/orbit_sim.py --mine --dt 10 --orbits 10
  python3 tools/orbit_sim.py --speed-factor 1.1 --orbits 1     (an ellipse)
"""
import argparse

import _path  # noqa: F401
from orbitlab import integrator
from orbitlab.constants import MU_EARTH, R_EARTH


def report(method_name, step, alt_km, dt, orbits, speed_factor=1.0):
    r0 = R_EARTH + alt_km * 1000.0
    rep = integrator.orbit_report(MU_EARTH, r0, dt, orbits, step, speed_factor)
    return rep


def write_svg(path, step, alt_km, dt, orbits, speed_factor):
    r0 = R_EARTH + alt_km * 1000.0
    rep = integrator.orbit_report(MU_EARTH, r0, dt, orbits, step, speed_factor)
    every = max(1, rep["steps"] // 4000)
    track = integrator.simulate(integrator.circular_start(MU_EARTH, r0, speed_factor),
                                integrator.gravity_accel(MU_EARTH), dt, rep["steps"], step, every)
    reach = max(max(abs(s[0]), abs(s[1])) for _t, s in track) * 1.08
    size = 800

    def px(v):
        return size / 2 + v / reach * (size / 2 - 10)

    pts = " ".join("%.1f,%.1f" % (px(s[0]), size - px(s[1])) for _t, s in track)
    earth = R_EARTH / reach * (size / 2 - 10)
    svg = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">' % (size, size, size, size),
        '  <title>Simulated orbit, dt = %g s, %g orbits</title>' % (dt, orbits),
        '  <rect x="0" y="0" width="%d" height="%d" fill="#ffffff"/>' % (size, size),
        '  <circle cx="%d" cy="%d" r="%.1f" fill="#dbe7f3" stroke="#222222" stroke-width="2"/>' % (size / 2, size / 2, earth),
        '  <polyline points="%s" fill="none" stroke="#222222" stroke-width="1"/>' % pts,
        '  <text x="16" y="28" font-family="Arial, Helvetica, sans-serif" font-size="16">dt = %g s, %g orbits, energy drift %+.4f %%</text>'
        % (dt, orbits, 100 * rep["energy_drift"]),
        '</svg>',
    ]
    with open(path, "w") as f:
        f.write("\n".join(svg) + "\n")


def line(name, dt, rep):
    return "%-11s dt %5g s  steps %6d  energy at end %+10.5f %%  worst %8.5f %%  radius %7.1f to %8.1f km  period %s" % (
        name, dt, rep["steps"], 100 * rep["energy_drift"], 100 * abs(rep["worst_energy_error"]),
        rep["r_min"] / 1000, rep["r_max"] / 1000,
        "%.1f s" % rep["period_s"] if rep["period_s"] else "none")


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--altitude", type=float, default=400.0, help="starting altitude, km")
    p.add_argument("--method", choices=sorted(integrator.STEPS), default="leapfrog")
    p.add_argument("--dt", type=float, default=10.0, help="time step, s")
    p.add_argument("--orbits", type=float, default=10.0)
    p.add_argument("--speed-factor", type=float, default=1.0, help="starting speed as a multiple of circular speed")
    p.add_argument("--table", action="store_true", help="all three methods at dt = 1, 10 and 60 s")
    p.add_argument("--mine", action="store_true", help="run my_euler_step and my_better_step from my_work.py")
    p.add_argument("--svg", help="write a picture of the path to this file")
    a = p.parse_args(argv)
    r0 = R_EARTH + a.altitude * 1000.0
    print("start: %.0f km altitude, radius %.1f km, formula period %.1f s" % (
        a.altitude, r0 / 1000, integrator.orbit_report(MU_EARTH, r0, 60, 0.01)["period_formula_s"]))
    if a.table:
        for name in ("euler", "symplectic", "leapfrog"):
            for dt in (1.0, 10.0, 60.0):
                print(line(name, dt, report(name, integrator.STEPS[name], a.altitude, dt, a.orbits, a.speed_factor)))
        return 0
    if a.mine:
        from orbitlab import my_work
        runs = [("my_euler", my_work.my_euler_step), ("my_better", my_work.my_better_step)]
    else:
        runs = [(a.method, integrator.STEPS[a.method])]
    for name, step in runs:
        print(line(name, a.dt, report(name, step, a.altitude, a.dt, a.orbits, a.speed_factor)))
        if a.svg:
            path = a.svg if len(runs) == 1 else a.svg.replace(".svg", "-%s.svg" % name)
            write_svg(path, step, a.altitude, a.dt, a.orbits, a.speed_factor)
            print("wrote %s" % path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
