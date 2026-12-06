#!/usr/bin/env python3
"""Turn an annotation CSV of marked lodges and dams into the MR-12 table and a map.

Input: one row per mark an observer made on the stitched map or on a photo.

    feature_type   lodge or dam
    lat, lon       decimal degrees, WGS84
    in_use         yes, no or unknown (the observer's call, by the protocol's rule)
    sign           food_cache, fresh_mud, fresh_cut, maintained_dam or none.
                   Several signs are separated by a semicolon
    observer       who made the mark
    source         orthomosaic, or the photo file name
    notes          free text

What it does:

    1. Double-count merge. Marks of the same type by the same observer that sit
       within the merge distance of each other become one feature at their
       average position. The default distance is 10 m, twice the MR-6 position
       error, because two photos of one lodge can each be 5 m off.
    2. Flags pairs of features that are close but not merged, for a look on the map.
    3. If there are two observers (or two passes by one person), compares
       them feature by feature and reports the counts side by side.
    4. Writes the table (CSV and Markdown), a GeoJSON map layer, and a PNG if
       matplotlib is installed.

Usage:
    python3 count_table.py annotations.csv out/
    python3 count_table.py annotations.csv out/ --merge-m 10 --public

--public rounds coordinates to two decimal places (roughly 1 km) for anything
that leaves your hands, if the biologist asks for site locations to stay private.
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import sys
from dataclasses import dataclass, field

import surveylib as sl

FEATURE_TYPES = ("lodge", "dam")
USE_VALUES = ("yes", "no", "unknown")
DEFAULT_MERGE_M = 2 * sl.MR6_POSITION_ERROR_M
ANNOTATION_COLUMNS = ("feature_type", "lat", "lon", "in_use", "sign", "observer")


@dataclass
class Mark:
    row: int
    feature_type: str
    lat: float
    lon: float
    in_use: str
    signs: list[str]
    observer: str
    source: str = ""
    notes: str = ""


@dataclass
class Feature:
    feature_type: str
    observer: str
    marks: list[Mark] = field(default_factory=list)
    feature_id: str = ""

    @property
    def lat(self) -> float:
        return sum(m.lat for m in self.marks) / len(self.marks)

    @property
    def lon(self) -> float:
        return sum(m.lon for m in self.marks) / len(self.marks)

    @property
    def signs(self) -> list[str]:
        return sorted({s for m in self.marks for s in m.signs if s and s != "none"})

    @property
    def in_use(self) -> str:
        return classify_use([m.in_use for m in self.marks], self.signs)


def classify_use(calls: list[str], signs: list[str]) -> str:
    """Combine the in_use calls of the marks that were merged into one feature.

    Default rule: marks that disagree give "disputed", so a person looks again.

    TODO(learner): replace this with the rule in your signed survey protocol.
    For example the biologist may say a lodge counts as in use only with a food
    cache, or that a dam is never given an in_use value. Done looks like: the
    rule here reads the same as the protocol's "sign of current use" section,
    and test_count_table.py has a test for it.
    """
    values = {c for c in calls if c in ("yes", "no")}
    if values == {"yes"}:
        return "yes"
    if values == {"no"}:
        return "no"
    if values == {"yes", "no"}:
        return "disputed"
    return "unknown"


def read_annotations(path: str) -> tuple[list[Mark], list[str]]:
    marks, problems = [], []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        missing = [c for c in ANNOTATION_COLUMNS if c not in (reader.fieldnames or [])]
        if missing:
            raise ValueError(f"{path}: missing column(s) {', '.join(missing)}")
        for i, raw in enumerate(reader, start=1):
            kind = (raw["feature_type"] or "").strip().lower()
            use = (raw["in_use"] or "").strip().lower() or "unknown"
            try:
                lat, lon = float(raw["lat"]), float(raw["lon"])
            except (TypeError, ValueError):
                problems.append(f"row {i}: latitude or longitude is not a number")
                continue
            if kind not in FEATURE_TYPES:
                problems.append(f"row {i}: feature_type '{kind}' is not lodge or dam")
                continue
            if use not in USE_VALUES:
                problems.append(f"row {i}: in_use '{use}' is not yes, no or unknown")
                continue
            if not (-90 <= lat <= 90 and -180 <= lon <= 180):
                problems.append(f"row {i}: position out of range")
                continue
            marks.append(Mark(
                row=i, feature_type=kind, lat=lat, lon=lon, in_use=use,
                signs=[s.strip() for s in (raw["sign"] or "").split(";") if s.strip()],
                observer=(raw["observer"] or "").strip() or "unnamed",
                source=(raw.get("source") or "").strip(),
                notes=(raw.get("notes") or "").strip(),
            ))
    return marks, problems


def merge_marks(marks: list[Mark], merge_m: float = DEFAULT_MERGE_M) -> list[Feature]:
    """Group marks of one type and one observer that chain together within merge_m.

    Chains count: if A is within range of B and B of C, all three merge. Keep
    the distance small enough that separate lodges do not chain together.
    """
    features: list[Feature] = []
    groups: dict[tuple[str, str], list[Mark]] = {}
    for m in marks:
        groups.setdefault((m.observer, m.feature_type), []).append(m)
    for (observer, kind), group in sorted(groups.items()):
        parent = list(range(len(group)))

        def find(i: int) -> int:
            while parent[i] != i:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i

        for i in range(len(group)):
            for j in range(i + 1, len(group)):
                if sl.distance_m(group[i].lat, group[i].lon, group[j].lat, group[j].lon) <= merge_m:
                    parent[find(i)] = find(j)
        clusters: dict[int, list[Mark]] = {}
        for i, m in enumerate(group):
            clusters.setdefault(find(i), []).append(m)
        for cluster in clusters.values():
            features.append(Feature(feature_type=kind, observer=observer, marks=cluster))
    features.sort(key=lambda f: (f.observer, f.feature_type, -f.lat, f.lon))
    counters: dict[tuple[str, str], int] = {}
    for f in features:
        key = (f.observer, f.feature_type)
        counters[key] = counters.get(key, 0) + 1
        f.feature_id = f"{'L' if f.feature_type == 'lodge' else 'D'}{counters[key]}"
    return features


def near_pairs(features: list[Feature], merge_m: float, look_m: float | None = None) -> list[tuple]:
    """Same-type, same-observer features closer than look_m that did not merge."""
    look_m = look_m if look_m is not None else 3 * merge_m
    pairs = []
    for i, a in enumerate(features):
        for b in features[i + 1:]:
            if a.observer != b.observer or a.feature_type != b.feature_type:
                continue
            d = sl.distance_m(a.lat, a.lon, b.lat, b.lon)
            if d <= look_m:
                pairs.append((a.observer, a.feature_id, b.feature_id, d))
    return pairs


def compare_observers(features: list[Feature], merge_m: float) -> dict | None:
    """Match the first two observers' features. Returns None with one observer."""
    observers = sorted({f.observer for f in features})
    if len(observers) < 2:
        return None
    a_name, b_name = observers[0], observers[1]
    a_feats = [f for f in features if f.observer == a_name]
    b_feats = [f for f in features if f.observer == b_name]
    used_b: set[int] = set()
    both, only_a, use_disagree = [], [], []
    for fa in a_feats:
        best, best_d = None, merge_m
        for j, fb in enumerate(b_feats):
            if j in used_b or fb.feature_type != fa.feature_type:
                continue
            d = sl.distance_m(fa.lat, fa.lon, fb.lat, fb.lon)
            if d <= best_d:
                best, best_d = j, d
        if best is None:
            only_a.append(fa)
        else:
            used_b.add(best)
            both.append((fa, b_feats[best], best_d))
            if fa.in_use != b_feats[best].in_use:
                use_disagree.append((fa, b_feats[best]))
    only_b = [fb for j, fb in enumerate(b_feats) if j not in used_b]
    counts = {}
    for kind in FEATURE_TYPES:
        counts[kind] = {
            a_name: sum(1 for f in a_feats if f.feature_type == kind),
            b_name: sum(1 for f in b_feats if f.feature_type == kind),
            "both": sum(1 for fa, _, _ in both if fa.feature_type == kind),
        }
    return {"observers": (a_name, b_name), "both": both, "only_a": only_a,
            "only_b": only_b, "use_disagree": use_disagree, "counts": counts,
            "extra_observers": observers[2:]}


def fmt_coord(value: float, public: bool) -> str:
    return f"{value:.2f}" if public else f"{value:.6f}"


def table_rows(features: list[Feature], public: bool = False) -> list[dict]:
    return [{
        "observer": f.observer,
        "id": f.feature_id,
        "type": f.feature_type,
        "lat": fmt_coord(f.lat, public),
        "lon": fmt_coord(f.lon, public),
        "in_use": f.in_use,
        "signs": "; ".join(f.signs) or "none",
        "marks_merged": len(f.marks),
    } for f in features]


def markdown_table(rows: list[dict]) -> str:
    if not rows:
        return "No features marked.\n"
    cols = list(rows[0].keys())
    out = ["| " + " | ".join(cols) + " |", "| " + " | ".join("---" for _ in cols) + " |"]
    out += ["| " + " | ".join(str(r[c]) for c in cols) + " |" for r in rows]
    return "\n".join(out) + "\n"


def geojson(features: list[Feature], public: bool = False) -> dict:
    return {
        "type": "FeatureCollection",
        "features": [{
            "type": "Feature",
            "geometry": {"type": "Point",
                         "coordinates": [float(fmt_coord(f.lon, public)), float(fmt_coord(f.lat, public))]},
            "properties": {"id": f.feature_id, "feature_type": f.feature_type,
                           "in_use": f.in_use, "signs": f.signs,
                           "observer": f.observer, "marks_merged": len(f.marks)},
        } for f in features],
    }


def write_png(features: list[Feature], path: str, title: str) -> bool:
    """A plain dot map. Returns False if matplotlib is not installed."""
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        return False
    if not features:
        return False
    lat0 = sum(f.lat for f in features) / len(features)
    lon0 = sum(f.lon for f in features) / len(features)
    fig, ax = plt.subplots(figsize=(7, 6))
    styles = {"lodge": ("o", "#1f4e79"), "dam": ("s", "#b85c00")}
    for kind, (marker, color) in styles.items():
        pts = [(f, *sl.offset_m(lat0, lon0, f.lat, f.lon)) for f in features if f.feature_type == kind]
        if not pts:
            continue
        filled = [(e, n) for f, e, n in pts if f.in_use == "yes"]
        hollow = [(e, n) for f, e, n in pts if f.in_use != "yes"]
        if filled:
            ax.scatter(*zip(*filled), marker=marker, s=90, color=color, label=f"{kind}, in use")
        if hollow:
            ax.scatter(*zip(*hollow), marker=marker, s=90, facecolors="none", edgecolors=color,
                       linewidths=2, label=f"{kind}, not in use or unknown")
        for f, e, n in pts:
            ax.annotate(f.feature_id, (e, n), textcoords="offset points", xytext=(8, 6), fontsize=11)
    ax.set_xlabel("meters east of the features' center")
    ax.set_ylabel("meters north of the features' center")
    ax.set_title(title)
    ax.set_aspect("equal", adjustable="datalim")
    ax.grid(True, linewidth=0.4)
    ax.legend(loc="best", fontsize=9)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)
    return True


def build_outputs(annotation_csv: str, out_dir: str, merge_m: float = DEFAULT_MERGE_M,
                  public: bool = False) -> dict:
    marks, problems = read_annotations(annotation_csv)
    features = merge_marks(marks, merge_m)
    os.makedirs(out_dir, exist_ok=True)
    observers = sorted({f.observer for f in features})
    primary = [f for f in features if f.observer == observers[0]] if observers else []
    rows = table_rows(features, public)
    suffix = "_public" if public else ""

    with open(os.path.join(out_dir, f"features{suffix}.csv"), "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else ["id"])
        writer.writeheader()
        writer.writerows(rows)
    with open(os.path.join(out_dir, f"features{suffix}.geojson"), "w", encoding="utf-8") as f:
        json.dump(geojson(features, public), f, indent=2)

    comparison = compare_observers(features, merge_m)
    pairs = near_pairs(features, merge_m)
    summary = [f"Count table from {os.path.basename(annotation_csv)}",
               f"Merge distance {merge_m:g} m. {len(marks)} marks became {len(features)} features.", ""]
    if problems:
        summary += [f"UNREADABLE ROWS ({len(problems)}), not counted:"] + [f"  {p}" for p in problems] + [""]
    for obs in observers:
        mine = [f for f in features if f.observer == obs]
        lodges = [f for f in mine if f.feature_type == "lodge"]
        dams = [f for f in mine if f.feature_type == "dam"]
        summary.append(f"{obs}: {len(lodges)} lodge(s), "
                       f"{sum(1 for f in lodges if f.in_use == 'yes')} with signs of current use, "
                       f"{len(dams)} dam(s)")
    if pairs:
        summary += ["", "CLOSE PAIRS that did not merge. Look at each on the map: "
                        "one feature marked twice, or two real features?"]
        summary += [f"  {obs}: {a} and {b} are {d:.1f} m apart" for obs, a, b, d in pairs]
    if comparison:
        a_name, b_name = comparison["observers"]
        summary += ["", f"Observer comparison: {a_name} against {b_name}"]
        for kind in FEATURE_TYPES:
            c = comparison["counts"][kind]
            summary.append(f"  {kind}s: {a_name} {c[a_name]}, {b_name} {c[b_name]}, "
                           f"marked by both {c['both']}. Report the count as "
                           f"{min(c[a_name], c[b_name])} to {max(c[a_name], c[b_name])}"
                           if c[a_name] != c[b_name] else
                           f"  {kind}s: both observers count {c[a_name]}, marked by both {c['both']}")
        for f in comparison["only_a"]:
            summary.append(f"  only {a_name}: {f.feature_type} {f.feature_id} at {fmt_coord(f.lat, public)}, {fmt_coord(f.lon, public)}")
        for f in comparison["only_b"]:
            summary.append(f"  only {b_name}: {f.feature_type} {f.feature_id} at {fmt_coord(f.lat, public)}, {fmt_coord(f.lon, public)}")
        for fa, fb in comparison["use_disagree"]:
            summary.append(f"  in_use differs on {fa.feature_type} {fa.feature_id}: "
                           f"{a_name} says {fa.in_use}, {b_name} says {fb.in_use}")
        if comparison["extra_observers"]:
            summary.append(f"  not compared: {', '.join(comparison['extra_observers'])}")
    else:
        summary += ["", "One observer only. There is no error estimate yet. "
                        "Get a second observer or repeat the count before reporting."]
    summary += ["", markdown_table(rows)]
    with open(os.path.join(out_dir, f"count_summary{suffix}.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(summary))

    png_path = os.path.join(out_dir, f"features{suffix}.png")
    title = f"Lodges and dams marked by {observers[0]}" if observers else "No features"
    wrote_png = write_png(primary, png_path, title)
    return {"marks": len(marks), "features": features, "problems": problems,
            "comparison": comparison, "near_pairs": pairs, "png": wrote_png,
            "summary": "\n".join(summary)}


def main() -> int:
    parser = argparse.ArgumentParser(description="Annotation CSV to the MR-12 table and map.")
    parser.add_argument("annotations")
    parser.add_argument("out_dir")
    parser.add_argument("--merge-m", type=float, default=DEFAULT_MERGE_M)
    parser.add_argument("--public", action="store_true",
                        help="round coordinates to 2 decimal places in every output")
    args = parser.parse_args()
    result = build_outputs(args.annotations, args.out_dir, args.merge_m, args.public)
    print(result["summary"])
    if not result["png"]:
        print("No PNG written (matplotlib is not installed or there are no features). "
              "Open the GeoJSON in QGIS instead.")
    return 1 if result["problems"] else 0


if __name__ == "__main__":
    sys.exit(main())
