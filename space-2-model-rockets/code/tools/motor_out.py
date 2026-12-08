"""One booster motor fails to light: the moment, the balance angle and the tilted flight.

    python3 tools/motor_out.py data/stacks/example-cluster-3.json
    python3 tools/motor_out.py data/stacks/ten-a-7-3.json --out 1 --wind 4
    python3 tools/motor_out.py data/stacks/example-cluster-3.json --rod-m 1.8

Without --out it takes the motor furthest from the centreline.
"""
import argparse
import math

import _path  # noqa: F401
from rocketlab import cluster, motor_out, staging


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("file")
    ap.add_argument("--out", type=int, help="position of the motor that fails, counted from 0")
    ap.add_argument("--wind", type=float, default=0.0, help="steady wind in m/s")
    ap.add_argument("--rod-m", type=float, help="rod or rail length, to try a longer one")
    a = ap.parse_args(argv)
    stack = staging.load(a.file)
    s0 = stack["stages"][0]
    clus = staging.stage_cluster(s0)
    if clus.count < 2:
        ap.error("the first stage of this file has one motor")
    cfg = staging.configurations(stack)[0]
    pts = cluster.positions_mm(s0["motors"]["layout"], s0["motors"]["pitch_mm"])
    worst = cluster.worst_single_out(pts) if a.out is None else a.out
    base = cfg["mass_ignition_g"] / 1000.0 - clus.mass_kg(0.0)
    rod = a.rod_m or stack.get("rod_length_m", 0.9)
    kw = dict(cd=s0["cd"], frontal_diameter_mm=max(s["diameter_mm"] for s in stack["stages"]),
              ref_diameter_mm=stack["nose"]["base_diameter_mm"], rod_length_m=rod, wind_ms=a.wind)
    good = motor_out.cluster_case(clus, pts, base, cfg, **kw)
    bad = motor_out.cluster_case(clus, pts, base, cfg, out_index=worst, **kw)
    arm = cfg["cp_mm"] - cfg["cg_ignition_mm"]
    one = clus.motors[worst]
    r_mm = math.hypot(*pts[worst])
    print("%s, first stage %d motors, %s" % (stack.get("name", ""), clus.count, s0["motors"]["layout"]))
    print("  motor %d is %.1f mm from the centreline. Its average thrust is %.2f N" % (worst, r_mm, one.average_thrust_n))
    print("  turning moment with it out   %.3f N m   (%.2f N x %.4f m)" %
          (cluster.offset_moment_nm(one.average_thrust_n, r_mm), one.average_thrust_n, r_mm / 1000))
    print("  CP is %.1f mm behind CG. Normal force slope %.2f per radian" % (arm, cfg["cna_per_rad"]))
    print("                          all lit    one out")
    print("  motors lit              %7d    %7d" % (good["motors_lit"], bad["motors_lit"]))
    print("  thrust to weight        %7.1f    %7.1f" % (good["thrust_to_weight"], bad["thrust_to_weight"]))
    fmt = lambda v: "   none" if v is None else "%7.1f" % v
    print("  speed off the %.1f m rod %s    %s  m/s" % (rod, fmt(good["rod_exit_speed_ms"]), fmt(bad["rod_exit_speed_ms"])))
    print("  largest angle of attack %s    %s  degrees" % (fmt(good["max_alpha_deg"]), fmt(bad["max_alpha_deg"])))
    print("  tilt at burnout         %s    %s  degrees from vertical" %
          (fmt(abs(good["tilt_at_burnout_deg"])), fmt(abs(bad["tilt_at_burnout_deg"]))))
    print("  sideways at burnout     %s    %s  m" % (fmt(abs(good["sideways_at_burnout_m"])), fmt(abs(bad["sideways_at_burnout_m"]))))
    if arm > 0:
        print("  balance angle with motor %d out, by the hand formula:" % worst)
        for v in (10, 15, 20, 30, 50):
            ang = motor_out.trim_angle_deg(one.average_thrust_n, r_mm, v, cfg["cna_per_rad"],
                                           stack["nose"]["base_diameter_mm"], arm)
            print("    at %2d m/s   %5.1f degrees%s" % (v, ang, "   (beyond the small angle model)" if ang > 10 else ""))
    else:
        print("  the CP is ahead of the CG: this rocket is unstable with every motor lit")
    return {"all_lit": good, "one_out": bad, "motor": worst}


if __name__ == "__main__":
    main()
