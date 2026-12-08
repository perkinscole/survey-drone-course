"""The odds that every motor lights, and what your own record can tell you.

    python3 tools/ignition_odds.py --p 0.98 --n 7
    python3 tools/ignition_odds.py --stages 7 3 --p 0.98 --p-staging 0.95
    python3 tools/ignition_odds.py --trials 30 --failures 0
    python3 tools/ignition_odds.py --target 0.95 --n 7

--p is the chance that one motor lights when the button is pressed. Nobody
can give you that number. You estimate it from flights you have logged.
"""
import argparse

import _path  # noqa: F401
from rocketlab import cluster


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--p", type=float, help="per motor chance of lighting on the pad, 0 to 1")
    ap.add_argument("--n", type=int, help="motors lit together")
    ap.add_argument("--stages", type=int, nargs="+", help="motors per stage, booster first")
    ap.add_argument("--p-staging", type=float, help="per motor chance that an in-flight staging ignition works")
    ap.add_argument("--trials", type=int, help="motors you have tried to light")
    ap.add_argument("--failures", type=int, default=0, help="how many of those did not light")
    ap.add_argument("--target", type=float, help="the chance of all lighting that you want")
    a = ap.parse_args(argv)
    out = {}
    if a.trials is not None:
        q = cluster.failure_rate_upper_bound(a.trials, a.failures)
        out["failure_bound"] = q
        print("%d motors tried, %d failed to light" % (a.trials, a.failures))
        print("  the true failure rate could be as high as %.1f%% per motor (95%% bound)" % (q * 100))
        print("  so plan with a per motor chance of lighting of %.3f, not 1" % (1 - q))
        if a.failures == 0:
            print("  rule of three: 3 / %d = %.1f%%" % (a.trials, 300.0 / a.trials))
    if a.target is not None and a.n:
        need = cluster.p_needed_per_motor(a.target, a.n)
        out["p_needed"] = need
        print("for all %d to light %.0f%% of the time, each must light %.2f%% of the time" % (a.n, a.target * 100, need * 100))
    if a.p is not None and a.n:
        out["p_all"] = cluster.p_all_light(a.p, a.n)
        print("%d motors, each lighting with chance %.3f" % (a.n, a.p))
        print("  all light             %.1f%%   (%.3f to the power %d)" % (out["p_all"] * 100, a.p, a.n))
        for k in (1, 2):
            if k <= a.n:
                print("  exactly %d fail to light  %.1f%%" % (k, cluster.p_exactly_k_fail(a.p, a.n, k) * 100))
    if a.p is not None and a.stages:
        ps = a.p if a.p_staging is None else a.p_staging
        out["p_flight"] = cluster.p_flight_as_planned(a.stages, a.p, ps)
        print("stages %s, pad %.3f, staging %.3f" % (" + ".join(map(str, a.stages)), a.p, ps))
        print("  every motor lights    %.1f%%" % (out["p_flight"] * 100))
    if not out:
        ap.error("give --p with --n or --stages, or --trials, or --target with --n")
    return out


if __name__ == "__main__":
    main()
