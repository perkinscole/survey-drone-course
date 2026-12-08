"""Read a motor code and its published thrust curve.

    python3 tools/motor_report.py C6-5
    python3 tools/motor_report.py B6-4 --table
"""
import argparse

import _path  # noqa: F401
from rocketlab import motors


def report(code, table=False):
    c = motors.parse_code(code)
    m = motors.load("%s%g" % (c["letter"], c["average_thrust_n"]))
    lines = [
        "Motor code %s" % code.upper(),
        "  letter %s            total impulse class: more than %.2f and up to %.2f N s"
        % (c["letter"], c["impulse_min_ns"], c["impulse_max_ns"]),
        "  number %g            average thrust on the label, in newtons" % c["average_thrust_n"],
        "  after the dash %s    seconds from burnout to the ejection charge"
        % ("P (plugged)" if c["delay_s"] is None else "%g" % c["delay_s"]),
        "Thrust curve file header: %s, %g mm x %g mm, delays %s, maker %s"
        % (m.name, m.diameter_mm, m.length_mm, m.delays, m.maker),
        "  total impulse (area under the curve)  %.2f N s, class %s"
        % (m.total_impulse_ns, motors.impulse_class(m.total_impulse_ns)),
        "  burn time                             %.2f s" % m.burn_time_s,
        "  average thrust (impulse / burn time)  %.2f N" % m.average_thrust_n,
        "  peak thrust                           %.2f N" % m.peak_thrust_n,
        "  propellant mass                       %.1f g" % (m.propellant_kg * 1000),
        "  motor mass in the file                %.1f g (weigh yours)" % (m.total_kg * 1000),
        "  specific impulse                      %.0f s" % m.specific_impulse_s,
    ]
    if table:
        lines.append("  time_s  thrust_N  impulse_so_far_Ns  motor_mass_g")
        for t, f in m.points:
            lines.append("  %6.3f  %8.3f  %17.3f  %12.2f" % (t, f, m.impulse_to_ns(t), m.mass_kg(t) * 1000))
    return lines


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("code", help="motor code, for example C6-5")
    ap.add_argument("--table", action="store_true", help="print every point of the curve")
    a = ap.parse_args()
    print("\n".join(report(a.code, a.table)))
