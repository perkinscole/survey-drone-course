#!/usr/bin/env python3
"""Lesson 2 and Build Session A: size a wing and tail from a mass and a stall speed.

    python3 tools/size_wing.py --mass-g 1409 --stall 8 --cl-max 1.0 --aspect 7 --cruise 12 --tail-arm 0.65
    python3 tools/size_wing.py --mass-g 14 --stall 3.6 --cl-max 0.7 --aspect 5 --cruise 4.7 --tail-arm 0.21 \\
        --vh 0.6 --vv 0.04 --cd0 0.04 --e 0.7

Prints the numbers that go into a design sheet. It does not write the sheet for you.
"""

import argparse

from _common import CODE  # noqa: F401  (sets the import path)
from sizing import air, drag, stability, wing


def size(mass_g, stall_ms, cl_max, aspect, cruise_ms, tail_arm_m, vh, vv, cd0, e, tail_aspect, margin):
    w = air.weight_n(mass_g / 1000.0)
    area = wing.area_for_stall(w, stall_ms, cl_max)
    span = wing.span_for(area, aspect)
    chord = wing.mean_chord(span, area)
    cl = wing.cl_required(w, cruise_ms, area)
    h_area = stability.tail_area_for_volume_h(vh, tail_arm_m, area, chord)
    v_area = stability.fin_area_for_volume_v(vv, tail_arm_m, area, span)
    np_frac = stability.neutral_point(aspect, tail_aspect, vh)
    best_cl, best_ld = drag.best_glide(cd0, aspect, e)
    return {
        "weight_n": w, "area_m2": area, "span_m": span, "chord_m": chord,
        "wing_loading_n_m2": wing.wing_loading(w, area),
        "wing_loading_g_dm2": wing.wing_loading_g_dm2(mass_g, area),
        "cruise_cl": cl, "cruise_over_stall": cruise_ms / stall_ms,
        "reynolds": wing.reynolds(cruise_ms, chord),
        "cruise_ld": drag.lift_to_drag(cl, cd0, aspect, e),
        "best_ld": best_ld, "best_ld_speed_ms": wing.speed_for_cl(w, area, best_cl),
        "cruise_aero_w": drag.power_required_w(w, cruise_ms, area, cd0, aspect, e),
        "h_area_m2": h_area, "h_span_m": (h_area * tail_aspect) ** 0.5,
        "v_area_m2": v_area,
        "neutral_point_frac": np_frac, "neutral_point_m": np_frac * chord,
        "cg_m": stability.cg_for_margin(np_frac, margin) * chord,
    }


def report(r, args):
    return "\n".join([
        "Weight %.3f N" % r["weight_n"],
        "Wing area %.4f square m, span %.3f m, mean chord %.3f m" % (r["area_m2"], r["span_m"], r["chord_m"]),
        "Wing loading %.1f N per square m (%.1f g per square dm)" % (r["wing_loading_n_m2"], r["wing_loading_g_dm2"]),
        "Cruise %.1f m/s is %.2f x stall, at CL %.2f" % (args.cruise, r["cruise_over_stall"], r["cruise_cl"]),
        "Reynolds number in cruise %.0f" % r["reynolds"],
        "L/D in cruise %.1f. Best L/D %.1f at %.1f m/s" % (r["cruise_ld"], r["best_ld"], r["best_ld_speed_ms"]),
        "Power the air takes in cruise %.2f W" % r["cruise_aero_w"],
        "Tailplane area %.5f square m (span %.3f m at aspect ratio %.1f) on a %.2f m arm"
        % (r["h_area_m2"], r["h_span_m"], args.tail_aspect, args.tail_arm),
        "Fin area %.5f square m" % r["v_area_m2"],
        "Neutral point %.0f%% of chord, %.0f mm aft of the wing leading edge"
        % (100 * r["neutral_point_frac"], 1000 * r["neutral_point_m"]),
        "Center of gravity for a %.0f%% static margin: %.0f mm aft of the wing leading edge"
        % (100 * args.margin, 1000 * r["cg_m"]),
    ])


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--mass-g", type=float, required=True)
    parser.add_argument("--stall", type=float, required=True, help="wanted stall speed, m/s")
    parser.add_argument("--cl-max", type=float, default=1.0)
    parser.add_argument("--aspect", type=float, default=7.0)
    parser.add_argument("--cruise", type=float, required=True, help="cruise or glide speed, m/s")
    parser.add_argument("--tail-arm", type=float, required=True,
                        help="quarter chord of the wing to quarter chord of the tail, m")
    parser.add_argument("--vh", type=float, default=0.5, help="horizontal tail volume wanted")
    parser.add_argument("--vv", type=float, default=0.035, help="vertical tail volume wanted")
    parser.add_argument("--cd0", type=float, default=0.04)
    parser.add_argument("--e", type=float, default=0.8)
    parser.add_argument("--tail-aspect", type=float, default=4.0)
    parser.add_argument("--margin", type=float, default=0.10, help="static margin wanted, fraction of chord")
    args = parser.parse_args(argv)
    r = size(args.mass_g, args.stall, args.cl_max, args.aspect, args.cruise, args.tail_arm,
             args.vh, args.vv, args.cd0, args.e, args.tail_aspect, args.margin)
    print(report(r, args))


if __name__ == "__main__":
    main()
