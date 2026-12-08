"""Center of pressure, center of gravity and margin for a nose, body and fin rocket.

    python3 tools/stability_report.py --nose ogive --nose-length 70 --diameter 25 \
        --body-length 230 --fins 3 --root 50 --tip 30 --span 40 --sweep 25 --fin-le 250 --cg 198

All lengths in millimetres from the nose tip.
"""
import argparse

import _path  # noqa: F401
from rocketlab import stability


def report(a):
    fins = dict(count=a.fins, root=a.root, tip=a.tip, span=a.span, sweep=a.sweep, le_from_nose=a.fin_le)
    cn_n, x_n = stability.nose_term(a.nose, a.nose_length)
    cn_f, x_f = stability.fin_term(body_diameter=a.diameter, **fins)
    cp, total = stability.barrowman_cp(a.nose, a.nose_length, a.diameter, fins)
    lines = [
        "Barrowman terms",
        "  nose   coefficient %6.2f  acting at %6.1f mm" % (cn_n, x_n),
        "  fins   coefficient %6.2f  acting at %6.1f mm" % (cn_f, x_f),
        "  center of pressure           %6.1f mm from the nose tip" % cp,
    ]
    if a.body_length is not None:
        cut = stability.cutout_cp(a.nose, a.nose_length, a.body_length, a.diameter, fins)
        lines.append("  cardboard cutout would give  %6.1f mm (%.1f mm further forward)" % (cut, cp - cut))
    if a.cg is not None:
        m = stability.margin_calibers(a.cg, cp, a.diameter)
        lines.append("  center of gravity            %6.1f mm" % a.cg)
        lines.append("  stability margin             %6.2f calibers (%s)" % (m, "stable" if m > 0 else "UNSTABLE"))
    return lines


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--nose", required=True, choices=sorted(stability.NOSE_CP_FRACTION))
    ap.add_argument("--nose-length", type=float, required=True)
    ap.add_argument("--diameter", type=float, required=True)
    ap.add_argument("--body-length", type=float)
    ap.add_argument("--fins", type=int, required=True)
    ap.add_argument("--root", type=float, required=True)
    ap.add_argument("--tip", type=float, required=True)
    ap.add_argument("--span", type=float, required=True)
    ap.add_argument("--sweep", type=float, required=True)
    ap.add_argument("--fin-le", type=float, required=True, help="nose tip to the front of the root chord")
    ap.add_argument("--cg", type=float, help="measured balance point")
    print("\n".join(report(ap.parse_args())))
