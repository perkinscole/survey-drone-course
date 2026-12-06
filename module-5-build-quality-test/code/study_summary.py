#!/usr/bin/env python3
"""Summarize an improvement study CSV: one row per sample, one group per technique.

CSV columns (header row required):
    sample_id,group,value,unit,note

Usage:
    python3 study_summary.py my_study.csv
    python3 study_summary.py my_study.csv --png my_study.png

Prints a table of group means and ranges. If matplotlib is installed and --png
is given, it also saves a dot plot. Without matplotlib it prints a text plot.

Simple statistics only: count, mean, minimum, maximum, range. No significance
tests. With 8 to 10 samples per group, a test would promise more than the data
can deliver. Read the caution the script prints.
"""
import argparse
import csv
import sys
from collections import OrderedDict

# Fixed color order for groups (first group blue, second orange, third aqua).
GROUP_COLORS = ["#257de0", "#f47230", "#00b894"]
GROUP_MARKERS = ["o", "s", "^"]
TEXT_INK = "#222222"

CAUTION = (
    "Caution: small samples. With about 8 to 10 samples per group, one odd\n"
    "sample moves the mean a lot. Treat a difference as real only if the\n"
    "ranges do not overlap, or if it shows up again when you repeat the study.\n"
    "This result applies to your tool, your parts and your hands on that day."
)


def derive(row):
    """Turn one CSV row (a dict of strings) into the number that gets compared.

    The default returns the 'value' column as a float.

    TODO(learner): if your measurement needs arithmetic, do it here.
    Examples:
      - Design (a), lever fixture: value = load cell reading x lever ratio.
      - Design (b), breakaway torque: value = force in newtons x arm length in meters.
      - Design (c), load per gram: add a 'mass_g' column and return
        float(row["value"]) / float(row["mass_g"]).
    Done looks like: the printed table shows the unit you intend to report,
    and one hand-worked sample matches the script's number.
    """
    return float(row["value"])


def load_rows(path):
    """Read the CSV. Returns a list of dicts. Skips blank lines and # comments."""
    with open(path, newline="") as f:
        lines = [ln for ln in f if ln.strip() and not ln.lstrip().startswith("#")]
    rows = list(csv.DictReader(lines))
    for needed in ("sample_id", "group", "value"):
        if rows and needed not in rows[0]:
            raise ValueError("CSV is missing the column: " + needed)
    return rows


def group_values(rows, derive_fn=derive):
    """Return an ordered dict: group name -> list of numbers, in file order."""
    groups = OrderedDict()
    for row in rows:
        groups.setdefault(row["group"].strip(), []).append(derive_fn(row))
    return groups


def summarize(groups):
    """Return a list of dicts with n, mean, min, max and range for each group."""
    out = []
    for name, vals in groups.items():
        if not vals:
            continue
        lo, hi = min(vals), max(vals)
        out.append({
            "group": name,
            "n": len(vals),
            "mean": sum(vals) / len(vals),
            "min": lo,
            "max": hi,
            "range": hi - lo,
        })
    return out


def ranges_overlap(a, b):
    """True if the min-to-max ranges of two summary rows share any value."""
    return a["min"] <= b["max"] and b["min"] <= a["max"]


def compare(summary):
    """Plain-language comparison lines for every pair of groups."""
    lines = []
    for i in range(len(summary)):
        for j in range(i + 1, len(summary)):
            a, b = summary[i], summary[j]
            diff = a["mean"] - b["mean"]
            lines.append(
                "%s mean minus %s mean = %.2f. Ranges %s."
                % (a["group"], b["group"], diff,
                   "overlap" if ranges_overlap(a, b) else "do not overlap")
            )
    return lines


def format_table(summary, unit=""):
    head = "%-22s %3s %10s %10s %10s %10s" % ("group", "n", "mean", "min", "max", "range")
    lines = [head, "-" * len(head)]
    for s in summary:
        lines.append("%-22s %3d %10.2f %10.2f %10.2f %10.2f"
                     % (s["group"][:22], s["n"], s["mean"], s["min"], s["max"], s["range"]))
    if unit:
        lines.append("unit: " + unit)
    return "\n".join(lines)


def text_plot(groups, width=50):
    """A dot plot made of characters, for use without matplotlib."""
    allv = [v for vals in groups.values() for v in vals]
    if not allv:
        return "(no data)"
    lo, hi = min(allv), max(allv)
    span = (hi - lo) or 1.0
    lines = []
    for name, vals in groups.items():
        cells = [" "] * (width + 1)
        for v in vals:
            k = int(round((v - lo) / span * width))
            cells[k] = "o" if cells[k] == " " else "8"
        m = int(round((sum(vals) / len(vals) - lo) / span * width))
        cells[m] = "|" if cells[m] == " " else "+"
        lines.append("%-22s %s" % (name[:22], "".join(cells)))
    lines.append("%-22s %-*.2f%*.2f" % ("", width // 2, lo, width - width // 2 + 1, hi))
    lines.append("o one sample, 8 two or more, | group mean, + mean on a sample")
    return "\n".join(lines)


def save_png(groups, path, unit="", title="", synthetic=False):
    """Save a dot plot. Returns True if saved, False if matplotlib is missing."""
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        return False
    names = list(groups.keys())
    fig, ax = plt.subplots(figsize=(7, 1.2 + 0.9 * len(names)), dpi=120)
    for i, name in enumerate(names):
        vals = groups[name]
        color = GROUP_COLORS[i] if i < len(GROUP_COLORS) else "#666666"
        marker = GROUP_MARKERS[i] if i < len(GROUP_MARKERS) else "o"
        # Spread equal values a little so every sample shows.
        offs = [((k % 5) - 2) * 0.06 for k in range(len(vals))]
        ax.scatter(vals, [i + o for o in offs], s=48, color=color, marker=marker,
                   edgecolors="white", linewidths=1.2, zorder=3)
        mean = sum(vals) / len(vals)
        ax.plot([mean, mean], [i - 0.32, i + 0.32], color=TEXT_INK, linewidth=2, zorder=2)
        ax.annotate("mean %.1f" % mean, (mean, i - 0.36), ha="center", va="bottom",
                    fontsize=9, color=TEXT_INK)
    ax.set_yticks(range(len(names)))
    ax.set_yticklabels(["%s (n=%d)" % (n, len(groups[n])) for n in names], color=TEXT_INK)
    ax.set_ylim(len(names) - 0.5, -0.75)
    ax.set_xlabel(unit or "value", color=TEXT_INK)
    ax.set_title(title or "Each mark is one sample. Bar is the group mean.",
                 fontsize=10, color=TEXT_INK, loc="left")
    ax.grid(axis="x", color="#dddddd", linewidth=0.8, zorder=0)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.tick_params(axis="y", length=0)
    if synthetic:
        fig.text(0.99, 0.01, "SYNTHETIC EXAMPLE DATA, NOT A MEASUREMENT",
                 ha="right", va="bottom", fontsize=9, color="#555555")
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    fig.savefig(path)
    plt.close(fig)
    return True


def is_synthetic(path):
    """A file is treated as synthetic if its first line says so."""
    with open(path) as f:
        return "SYNTHETIC" in f.readline().upper()


def main(argv=None):
    ap = argparse.ArgumentParser(description="Summarize an improvement study CSV.")
    ap.add_argument("csv_path")
    ap.add_argument("--png", help="save a dot plot to this file (needs matplotlib)")
    ap.add_argument("--title", default="", help="plot title")
    args = ap.parse_args(argv)

    rows = load_rows(args.csv_path)
    if not rows:
        print("No data rows found.")
        return 1
    unit = (rows[0].get("unit") or "").strip()
    groups = group_values(rows)
    summary = summarize(groups)
    synthetic = is_synthetic(args.csv_path)

    if synthetic:
        print("NOTE: this file is marked SYNTHETIC. It is example data, not a measurement.\n")
    print(format_table(summary, unit))
    print()
    for line in compare(summary):
        print(line)
    print()
    saved = False
    if args.png:
        saved = save_png(groups, args.png, unit=unit, title=args.title, synthetic=synthetic)
        if saved:
            print("Plot saved to " + args.png)
        else:
            print("matplotlib is not installed. Text plot instead:")
    if not saved:
        print(text_plot(groups))
    print()
    print(CAUTION)
    return 0


if __name__ == "__main__":
    sys.exit(main())
