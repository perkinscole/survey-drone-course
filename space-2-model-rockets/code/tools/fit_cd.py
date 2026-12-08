"""Find the drag coefficient that makes the simulator match a measured peak altitude.

    python3 tools/fit_cd.py --motor B6-4 --mass-g 40 --diameter-mm 25 --measured-m 150 \
        --pressure-hpa 1012 --temperature-c 14
"""
import argparse

import _path  # noqa: F401
from rocketlab import atmosphere, motors, sim


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--motor", required=True)
    ap.add_argument("--mass-g", type=float, required=True, help="rocket ready to fly, no motor")
    ap.add_argument("--diameter-mm", type=float, required=True)
    ap.add_argument("--measured-m", type=float, required=True, help="measured peak altitude above the pad")
    ap.add_argument("--motor-mass-g", type=float)
    ap.add_argument("--pressure-hpa", type=float, default=1013.25)
    ap.add_argument("--temperature-c", type=float, default=15.0)
    a = ap.parse_args(argv)
    code = motors.parse_code(a.motor)
    motor = motors.load("%s%g" % (code["letter"], code["average_thrust_n"]))
    rho = atmosphere.density(a.pressure_hpa, a.temperature_c)
    mm = None if a.motor_mass_g is None else a.motor_mass_g / 1000.0
    no_drag = sim.simulate(motor, a.mass_g / 1000.0, a.diameter_mm, 0.0, rho=rho, motor_mass_kg=mm)["apogee_m"]
    print("With no drag at all the model reaches %.1f m. You measured %.1f m." % (no_drag, a.measured_m))
    try:
        cd = sim.fit_cd(a.measured_m, motor, a.mass_g / 1000.0, a.diameter_mm, rho=rho, motor_mass_kg=mm)
    except ValueError as e:
        print("No fit: %s" % e)
        print("Check the mass, the motor and the measurement before you blame the model.")
        return None
    print("Fitted drag coefficient: %.2f" % cd)
    for dm in (-10.0, 10.0):
        try:
            other = sim.fit_cd(a.measured_m + dm, motor, a.mass_g / 1000.0, a.diameter_mm, rho=rho, motor_mass_kg=mm)
            print("  if the true altitude were %+.0f m: cd %.2f" % (dm, other))
        except ValueError:
            print("  if the true altitude were %+.0f m: no fit" % dm)
    return cd


if __name__ == "__main__":
    main()
