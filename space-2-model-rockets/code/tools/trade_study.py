"""Compare several stack designs side by side: the numbers a trade study needs.

    python3 tools/trade_study.py data/stacks/ten-*.json
    python3 tools/trade_study.py data/stacks/ten-*.json --p-pad 0.98 --p-staging 0.95

The table is evidence. The choice, the weights and the reasons are yours to write.
"""
import argparse

import _path  # noqa: F401
from rocketlab import cluster, stackdesign, staging

ROWS = [
    ("motors", lambda r, a: " + ".join(str(c) for c in r["counts"])),
    ("stages", lambda r, a: "%d" % len(r["counts"])),
    ("liftoff mass, g", lambda r, a: "%.0f" % r["flight"]["liftoff_mass_g"]),
    ("propellant, g (files)", lambda r, a: "%.1f" % r["propellant_file_g"]),
    ("headroom to 125 g", lambda r, a: "%.1f" % (125.0 - r["propellant_counted_g"])),
    ("total impulse, N s", lambda r, a: "%.1f" % r["installed_impulse_ns"]),
    ("ideal gain, m/s", lambda r, a: "%.0f" % r["total_delta_v_ms"]),
    ("same motors, one burn", lambda r, a: "%.0f" % r["single_stage_delta_v_ms"]),
    ("peak altitude, m", lambda r, a: "%.0f" % r["flight"]["apogee_m"]),
    ("off the rod, m/s", lambda r, a: "%.1f" % (r["flight"]["rod_exit_speed_ms"] or 0)),
    ("lowest margin, cal", lambda r, a: "%.2f" % min(min(c["margin_ignition_cal"], c["margin_burnout_cal"]) for c in r["configurations"])),
    ("lowest thrust/weight", lambda r, a: "%.1f" % min(s["thrust_to_weight"] for s in r["flight"]["stages"])),
    ("one out: tilt, deg", lambda r, a: "n/a" if not r["one_out"] else "%.0f" % abs(r["one_out"]["tilt_at_burnout_deg"])),
    ("wind tilt at staging", lambda r, a: "%.0f" % abs(r["windy"]["tilt_at_burnout_deg"])),
    ("all motors light, %", lambda r, a: "%.1f" % (100 * cluster.p_flight_as_planned(r["counts"], a.p_pad, a.p_staging))),
    ("worst dead stage, J", lambda r, a: "n/a" if not r["ballistic"] else "%.0f" % max(b["impact_energy_j"] for b in r["ballistic"])),
    ("pieces to recover", lambda r, a: "%d" % len(r["counts"])),
    ("drift, m", lambda r, a: "n/a" if r["drift_m"] is None else "%.0f" % r["drift_m"]),
    ("checks failed", lambda r, a: "%d" % len(stackdesign.findings(r))),
]


def table(files, p_pad=0.98, p_staging=0.95):
    class A:  # noqa: D401
        pass
    a = A()
    a.p_pad, a.p_staging = p_pad, p_staging
    results = [stackdesign.evaluate(staging.load(f)) for f in files]
    return results, [(label, [fn(r, a) for r in results]) for label, fn in ROWS]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("files", nargs="+")
    ap.add_argument("--p-pad", type=float, default=0.98, help="per motor chance of lighting on the pad. An assumption until you have a record")
    ap.add_argument("--p-staging", type=float, default=0.95, help="per motor chance that a staging ignition works. An assumption")
    a = ap.parse_args(argv)
    results, rows = table(a.files, a.p_pad, a.p_staging)
    names = [chr(ord("A") + i) for i in range(len(results))]
    for n, r in zip(names, results):
        print("%s = %s" % (n, r["name"]))
    print("%-24s" % "" + "".join("%12s" % n for n in names))
    for label, cells in rows:
        print("%-24s" % label + "".join("%12s" % c for c in cells))
    print("ignition odds assume %.2f per motor on the pad and %.2f per motor at staging: assumptions, not data" % (a.p_pad, a.p_staging))
    for n, r in zip(names, results):
        for check, text in stackdesign.findings(r):
            print("%s [%s] %s" % (n, check, text))
    return results, rows


if __name__ == "__main__":
    main()
