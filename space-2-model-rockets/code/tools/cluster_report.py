"""A cluster of identical motors: summed thrust and impulse, the legal sums, and one motor out.

    python3 tools/cluster_report.py --motor B6-4 --count 3 --layout triangle --pitch-mm 21
    python3 tools/cluster_report.py --motor C6-5 --count 7 --layout center+6 --pitch-mm 21 --out 1
    python3 tools/cluster_report.py --motor C6-5 --count 10 --propellant-g 12.48

--propellant-g is the propellant mass per motor that you read off the package.
"""
import argparse
import math

import _path  # noqa: F401
from rocketlab import cluster, limits, motors


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--motor", required=True, help="motor code, for example C6-5")
    ap.add_argument("--count", type=int, required=True)
    ap.add_argument("--layout", choices=sorted(cluster.LAYOUTS))
    ap.add_argument("--pitch-mm", type=float, default=21.0, help="centre to centre distance between neighbouring motors")
    ap.add_argument("--out", type=int, nargs="*", default=[], help="positions that fail to light, counted from 0")
    ap.add_argument("--propellant-g", type=float, help="propellant per motor, from the package")
    a = ap.parse_args(argv)
    code = motors.parse_code(a.motor)
    one = motors.load("%s%g" % (code["letter"], code["average_thrust_n"]))
    c = cluster.Cluster([one] * a.count)
    prop_file = c.propellant_kg * 1000
    prop = prop_file if a.propellant_g is None else max(prop_file, a.propellant_g * a.count)
    print("%d x %s" % (a.count, a.motor.upper()))
    print("  one motor          %.2f N s, %.2f N average, %.2f N peak, %.2f s" %
          (one.total_impulse_ns, one.average_thrust_n, one.peak_thrust_n, one.burn_time_s))
    print("  the cluster        %.2f N s, %.2f N average, %.2f N peak, %.2f s" %
          (c.total_impulse_ns, c.average_thrust_n, c.peak_thrust_n, c.burn_time_s))
    try:
        print("  like one motor of  class %s, by total impulse" % motors.impulse_class(c.total_impulse_ns))
    except ValueError:
        print("  total impulse is above class G")
    print("  propellant         %.1f g by the curve file%s. Headroom to 125 g: %.1f g" %
          (prop_file, "" if a.propellant_g is None else ", %.1f g by the package" % (a.propellant_g * a.count),
           limits.propellant_headroom_g(prop)))
    ok, over = limits.classify(0.0, prop, c.installed_impulse_ns, one.total_impulse_ns, one.average_thrust_n)
    for line in over:
        print("  OVER A LIMIT       %s" % line)
    site = limits.site_dimension(c.installed_impulse_ns) if c.installed_impulse_ns <= 320 else None
    if site:
        print("  launch site        %d ft (%.0f m) minimum by the safety code's table" % (site[1], site[2]))
    result = {"cluster": c, "propellant_g": prop, "is_model_by_motors": ok}
    if a.layout:
        pts = cluster.positions_mm(a.layout, a.pitch_mm)
        if len(pts) != a.count:
            ap.error("layout %s holds %d motors, not %d" % (a.layout, len(pts), a.count))
        print("  mount              %s, needs a tube of at least %.1f mm inside" %
              (a.layout, cluster.mount_circle_mm(a.layout, a.pitch_mm, one.diameter_mm)))
        outs = a.out or [cluster.worst_single_out(pts)]
        lit = c.with_out(*outs)
        _, _, off = cluster.thrust_line_offset_mm(pts, lit.lit)
        moment = cluster.offset_moment_nm(lit.average_thrust_n, off)
        print("  with position %s out: %d lit, %.2f N average, thrust line %.1f mm off centre, moment %.3f N m" %
              (",".join(map(str, outs)), lit.lit_count, lit.average_thrust_n, off, moment))
        result.update({"offset_mm": off, "moment_nm": moment, "lit": lit})
    return result


if __name__ == "__main__":
    main()
