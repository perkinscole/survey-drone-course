"""Predict a flight: burnout speed, peak altitude and the right delay.

    python3 tools/simulate.py --motor C6-5 --mass-g 40 --diameter-mm 25 --cd 0.6
    python3 tools/simulate.py --motor B6-4 --mass-g 40 --diameter-mm 25 --cd 0.6 --trace 0.25

--mass-g is the rocket ready to fly with no motor in it.
"""
import argparse

import _path  # noqa: F401
from rocketlab import atmosphere, motors, sim


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--motor", required=True, help="motor code, for example B6-4")
    ap.add_argument("--mass-g", type=float, required=True)
    ap.add_argument("--diameter-mm", type=float, required=True)
    ap.add_argument("--cd", type=float, default=0.6)
    ap.add_argument("--motor-mass-g", type=float, help="your weighed motor mass")
    ap.add_argument("--rod-m", type=float, default=0.9)
    ap.add_argument("--pressure-hpa", type=float, default=1013.25)
    ap.add_argument("--temperature-c", type=float, default=15.0)
    ap.add_argument("--dt", type=float, default=0.001)
    ap.add_argument("--thrust-scale", type=float, default=1.0,
                    help="multiply every thrust value, for example 1.1 for a motor 10 percent above the average curve")
    ap.add_argument("--trace", type=float, metavar="SECONDS", help="print the state every so many seconds")
    a = ap.parse_args(argv)
    code = motors.parse_code(a.motor)
    motor = motors.load("%s%g" % (code["letter"], code["average_thrust_n"]))
    if a.thrust_scale != 1.0:
        motor = motor.scaled(a.thrust_scale)
    rho = atmosphere.density(a.pressure_hpa, a.temperature_c)
    mm = None if a.motor_mass_g is None else a.motor_mass_g / 1000.0
    r = sim.simulate(motor, a.mass_g / 1000.0, a.diameter_mm, a.cd, delay_s=code["delay_s"], rho=rho,
                     rod_length_m=a.rod_m, dt=a.dt, motor_mass_kg=mm)
    print("%s, %.1f g without motor, %.1f mm, cd %.2f, air %.3f kg/m^3" % (a.motor.upper(), a.mass_g, a.diameter_mm, a.cd, rho))
    print("  liftoff mass          %.1f g" % (r["liftoff_mass_kg"] * 1000))
    if r["apogee_time_s"] is None:
        print("  the rocket never leaves the pad")
        return r
    rod = "never reached" if r["rod_exit_speed_ms"] is None else "%.1f m/s" % r["rod_exit_speed_ms"]
    print("  speed leaving the rod %s" % rod)
    print("  burnout               %.1f m/s at %.1f m, %.2f s" % (r["burnout_speed_ms"], r["burnout_height_m"], r["burn_time_s"]))
    print("  ideal speed gain      %.1f m/s (rocket equation, no gravity, no drag)" % sim.ideal_delta_v(motor, a.mass_g / 1000.0, mm))
    print("  peak altitude         %.1f m at %.2f s" % (r["apogee_m"], r["apogee_time_s"]))
    print("  burnout to peak       %.2f s  <- the delay you want" % r["coast_time_s"])
    if code["delay_s"] is not None:
        if r["ejection_before_impact"]:
            print("  with this delay       ejection at %.2f s, %.1f m, %.1f m/s (minus means falling)"
                  % (r["ejection_time_s"], r["ejection_height_m"], r["ejection_speed_ms"]))
        else:
            print("  with this delay       ejection at %.2f s, AFTER the rocket is back on the ground" % r["ejection_time_s"])
    if a.trace:
        print("  time_s  height_m  speed_ms  thrust_N  mass_g")
        area = sim.frontal_area_m2(a.diameter_mm)
        t, h, v, nxt = 0.0, 0.0, 0.0, 0.0
        while t <= r["apogee_time_s"] + a.trace:
            if t >= nxt - 1e-9:
                print("  %6.2f  %8.1f  %8.1f  %8.2f  %6.1f"
                      % (t, h, v, motor.thrust_n(t), (a.mass_g / 1000.0 + motor.mass_kg(t, mm)) * 1000))
                nxt += a.trace
            h, v = sim.step(t, h, v, a.dt, motor, a.mass_g / 1000.0, a.cd, area, rho, mm)
            t += a.dt
    return r


if __name__ == "__main__":
    main()
