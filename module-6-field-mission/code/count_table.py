#!/usr/bin/env python3
"""Turn an annotation CSV of marked plant stands into the MR-12 patch table and a map.

Input: one row per mark an observer made on the stitched map or on a photo.

    plant          phragmites or water_chestnut
    lat, lon       decimal degrees, WGS84, at the middle of the stand
    length_m       the longest distance across the stand, meters
    width_m        the distance across it at right angles to that, meters
    confidence     sure or unsure (the observer's call, by the protocol's rule)
    observer       who made the mark
    ground_check   optional. Blank until someone has stood on the bank and
                   looked: then confirmed or not_confirmed
    source         optional. orthomosaic, or the photo file name
    notes          optional free text

What it does:

    1. Area. Each mark's area is length x width, in square meters. That is the
       box around the stand, so it overstates a rounded or ragged stand.
    2. Double-count merge. Marks of the same plant by the same observer whose
       centers sit within the merge distance of each other become one patch at
       their average position, with their average size. The default distance is
       10 m, twice the MR-6 position error, because two photos (or two flights)
       can each place one stand 5 m off.
    3. Flags pairs of patches that are close but not merged, for a look on the map.
    4. If there are two observers (or two passes by one person), compares
       them patch by patch and reports counts and areas side by side.
    5. Counts the ground check: how many patches were visited and how many of
       those were really the mapped plant.
    6. Writes the table (CSV and Markdown), a GeoJSON map layer, and a PNG if
       matplotlib is installed.

Usage:
    python3 count_table.py annotations.csv out/
    python3 count_table.py annotations.csv out/ --merge-m 10 --public

--public rounds coordinates to two decimal places (roughly 1 km) for anything
that leaves your hands, if the landowner asks for the site not to be located.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import os
import sys
from dataclasses import dataclass, field

import surveylib as sl

PLANTS = ("phragmites", "water_chestnut")
ID_PREFIX = {"phragmites": "P", "water_chestnut": "W"}
CONFIDENCE_VALUES = ("sure", "unsure")
GROUND_VALUES = ("", "confirmed", "not_confirmed")
DEFAULT_MERGE_M = 2 * sl.MR6_POSITION_ERROR_M
ANNOTATION_COLUMNS = ("plant", "lat", "lon", "length_m", "width_m", "confidence", "observer")


@dataclass
class Mark:
    row: int
    plant: str
    lat: float
    lon: float
    length_m: float
    width_m: float
    confidence: str
    observer: str
    ground_check: str = ""
    source: str = ""
    notes: str = ""

    @property
    def area_m2(self) -> float:
        return self.length_m * self.width_m


@dataclass
class Patch:
    plant: str
    observer: str
    marks: list[Mark] = field(default_factory=list)
    patch_id: str = ""

    def _mean(self, name: str) -> float:
        return sum(getattr(m, name) for m in self.marks) / len(self.marks)

    @property
    def lat(self) -> float:
        return self._mean("lat")

    @property
    def lon(self) -> float:
        return self._mean("lon")

    @property
    def length_m(self) -> float:
        return self._mean("length_m")

    @property
    def width_m(self) -> float:
        return self._mean("width_m")

    @property
    def area_m2(self) -> float:
        """Mean of the merged marks' areas. Marks of one stand are repeats, not parts."""
        return self._mean("area_m2")

    @property
    def confidence(self) -> str:
        return classify_confidence([m.confidence for m in self.marks], self.length_m, self.width_m)

    @property
    def ground_result(self) -> str:
        """confirmed, not_confirmed, disputed (visits disagree) or "" (not visited)."""
        values = {m.ground_check for m in self.marks if m.ground_check}
        if not values:
            return ""
        return values.pop() if len(values) == 1 else "disputed"

    @property
    def ground_checked(self) -> str:
        return "yes" if self.ground_result else "no"

    @property
    def notes(self) -> str:
        return "; ".join(dict.fromkeys(m.notes for m in self.marks if m.notes))


def classify_confidence(calls: list[str], length_m: float, width_m: float) -> str:
    """Combine the sure or unsure calls of the marks that were merged into one patch.

    Default rule: a patch is "sure" only if every merged mark says sure.

    TODO(learner): replace this with the rule in your survey protocol. For
    example you may decide that a stand narrower than the 2 m of MR-1 is always
    unsure, because short young stands are easy to miss or to mistake. Done
    looks like: the rule here reads the same as the "sure or unsure" line in
    your protocol's definitions, and test_count_table.py has a test for it.
    """
    return "sure" if calls and all(c == "sure" for c in calls) else "unsure"


def read_annotations(path: str) -> tuple[list[Mark], list[str]]:
    marks, problems = [], []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        missing = [c for c in ANNOTATION_COLUMNS if c not in (reader.fieldnames or [])]
        if missing:
            raise ValueError(f"{path}: missing column(s) {', '.join(missing)}")
        for i, raw in enumerate(reader, start=1):
            plant = (raw["plant"] or "").strip().lower()
            confidence = (raw["confidence"] or "").strip().lower() or "unsure"
            ground = (raw.get("ground_check") or "").strip().lower()
            try:
                lat, lon = float(raw["lat"]), float(raw["lon"])
            except (TypeError, ValueError):
                problems.append(f"row {i}: latitude or longitude is not a number")
                continue
            try:
                length_m, width_m = float(raw["length_m"]), float(raw["width_m"])
            except (TypeError, ValueError):
                problems.append(f"row {i}: length_m or width_m is not a number")
                continue
            if plant not in PLANTS:
                problems.append(f"row {i}: plant '{plant}' is not {' or '.join(PLANTS)}")
                continue
            if confidence not in CONFIDENCE_VALUES:
                problems.append(f"row {i}: confidence '{confidence}' is not sure or unsure")
                continue
            if ground not in GROUND_VALUES:
                problems.append(f"row {i}: ground_check '{ground}' is not blank, confirmed or not_confirmed")
                continue
            if not (-90 <= lat <= 90 and -180 <= lon <= 180):
                problems.append(f"row {i}: position out of range")
                continue
            if not (length_m > 0 and width_m > 0):
                problems.append(f"row {i}: length_m and width_m must be greater than 0")
                continue
            marks.append(Mark(
                row=i, plant=plant, lat=lat, lon=lon,
                length_m=max(length_m, width_m), width_m=min(length_m, width_m),
                confidence=confidence,
                observer=(raw["observer"] or "").strip() or "unnamed",
                ground_check=ground,
                source=(raw.get("source") or "").strip(),
                notes=(raw.get("notes") or "").strip(),
            ))
    return marks, problems


def merge_marks(marks: list[Mark], merge_m: float = DEFAULT_MERGE_M) -> list[Patch]:
    """Group marks of one plant and one observer that chain together within merge_m.

    Chains count: if A is within range of B and B of C, all three merge. Keep
    the distance small enough that separate stands do not chain together.
    """
    patches: list[Patch] = []
    groups: dict[tuple[str, str], list[Mark]] = {}
    for m in marks:
        groups.setdefault((m.observer, m.plant), []).append(m)
    for (observer, plant), group in sorted(groups.items()):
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
            patches.append(Patch(plant=plant, observer=observer, marks=cluster))
    patches.sort(key=lambda p: (p.observer, p.plant, -p.lat, p.lon))
    counters: dict[tuple[str, str], int] = {}
    for p in patches:
        key = (p.observer, p.plant)
        counters[key] = counters.get(key, 0) + 1
        p.patch_id = f"{ID_PREFIX[p.plant]}{counters[key]}"
    return patches


def near_pairs(patches: list[Patch], merge_m: float, look_m: float | None = None) -> list[tuple]:
    """Same-plant, same-observer patches closer than look_m that did not merge."""
    look_m = look_m if look_m is not None else 3 * merge_m
    pairs = []
    for i, a in enumerate(patches):
        for b in patches[i + 1:]:
            if a.observer != b.observer or a.plant != b.plant:
                continue
            d = sl.distance_m(a.lat, a.lon, b.lat, b.lon)
            if d <= look_m:
                pairs.append((a.observer, a.patch_id, b.patch_id, d))
    return pairs


def compare_observers(patches: list[Patch], merge_m: float) -> dict | None:
    """Match the first two observers' patches. Returns None with one observer."""
    observers = sorted({p.observer for p in patches})
    if len(observers) < 2:
        return None
    a_name, b_name = observers[0], observers[1]
    a_patches = [p for p in patches if p.observer == a_name]
    b_patches = [p for p in patches if p.observer == b_name]
    used_b: set[int] = set()
    both, only_a, confidence_disagree = [], [], []
    for pa in a_patches:
        best, best_d = None, merge_m
        for j, pb in enumerate(b_patches):
            if j in used_b or pb.plant != pa.plant:
                continue
            d = sl.distance_m(pa.lat, pa.lon, pb.lat, pb.lon)
            if d <= best_d:
                best, best_d = j, d
        if best is None:
            only_a.append(pa)
        else:
            used_b.add(best)
            both.append((pa, b_patches[best], best_d))
            if pa.confidence != b_patches[best].confidence:
                confidence_disagree.append((pa, b_patches[best]))
    only_b = [pb for j, pb in enumerate(b_patches) if j not in used_b]
    counts, areas = {}, {}
    for plant in PLANTS:
        counts[plant] = {
            a_name: sum(1 for p in a_patches if p.plant == plant),
            b_name: sum(1 for p in b_patches if p.plant == plant),
            "both": sum(1 for pa, _, _ in both if pa.plant == plant),
        }
        areas[plant] = {
            a_name: sum(p.area_m2 for p in a_patches if p.plant == plant),
            b_name: sum(p.area_m2 for p in b_patches if p.plant == plant),
        }
    return {"observers": (a_name, b_name), "both": both, "only_a": only_a,
            "only_b": only_b, "confidence_disagree": confidence_disagree,
            "counts": counts, "areas": areas, "extra_observers": observers[2:]}


def ground_check_counts(patches: list[Patch]) -> dict:
    """How many patches were visited from the bank, and what the visits found."""
    visited = [p for p in patches if p.ground_result]
    return {
        "patches": len(patches),
        "visited": len(visited),
        "confirmed": sum(1 for p in visited if p.ground_result == "confirmed"),
        "not_confirmed": sum(1 for p in visited if p.ground_result == "not_confirmed"),
        "disputed": sum(1 for p in visited if p.ground_result == "disputed"),
    }


def fmt_coord(value: float, public: bool) -> str:
    return f"{value:.2f}" if public else f"{value:.6f}"


def table_rows(patches: list[Patch], public: bool = False) -> list[dict]:
    return [{
        "observer": p.observer,
        "id": p.patch_id,
        "plant": p.plant,
        "lat": fmt_coord(p.lat, public),
        "lon": fmt_coord(p.lon, public),
        "length_m": f"{p.length_m:.1f}",
        "width_m": f"{p.width_m:.1f}",
        "area_m2": f"{p.area_m2:.0f}",
        "confidence": p.confidence,
        "ground_checked": p.ground_checked,
        "ground_result": p.ground_result or "not visited",
        "marks_merged": len(p.marks),
        "notes": p.notes,
    } for p in patches]


def markdown_table(rows: list[dict]) -> str:
    if not rows:
        return "No patches marked.\n"
    cols = list(rows[0].keys())
    out = ["| " + " | ".join(cols) + " |", "| " + " | ".join("---" for _ in cols) + " |"]
    out += ["| " + " | ".join(str(r[c]) for c in cols) + " |" for r in rows]
    return "\n".join(out) + "\n"


def geojson(patches: list[Patch], public: bool = False) -> dict:
    return {
        "type": "FeatureCollection",
        "features": [{
            "type": "Feature",
            "geometry": {"type": "Point",
                         "coordinates": [float(fmt_coord(p.lon, public)), float(fmt_coord(p.lat, public))]},
            "properties": {"id": p.patch_id, "plant": p.plant,
                           "area_m2": round(p.area_m2), "length_m": round(p.length_m, 1),
                           "width_m": round(p.width_m, 1), "confidence": p.confidence,
                           "ground_checked": p.ground_checked, "ground_result": p.ground_result,
                           "observer": p.observer, "marks_merged": len(p.marks), "notes": p.notes},
        } for p in patches],
    }


def write_png(patches: list[Patch], path: str, title: str) -> bool:
    """A plain map: each patch is a circle of the same area. Returns False without matplotlib."""
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        from matplotlib.lines import Line2D
        from matplotlib.patches import Circle
    except ImportError:
        return False
    if not patches:
        return False
    lat0 = sum(p.lat for p in patches) / len(patches)
    lon0 = sum(p.lon for p in patches) / len(patches)
    fig, ax = plt.subplots(figsize=(7, 6))
    colors = {"phragmites": "#b85c00", "water_chestnut": "#1f4e79"}
    legend = []
    for plant, color in colors.items():
        mine = [p for p in patches if p.plant == plant]
        if not mine:
            continue
        for p in mine:
            east, north = sl.offset_m(lat0, lon0, p.lat, p.lon)
            radius = math.sqrt(p.area_m2 / math.pi)
            sure = p.confidence == "sure"
            ax.add_patch(Circle((east, north), radius, facecolor=color if sure else "none",
                                edgecolor=color, linewidth=2, alpha=0.6 if sure else 1.0))
            ax.plot([east], [north], marker=".", color="#111111", markersize=3)
            ax.annotate(f"{p.patch_id} ({p.area_m2:.0f} m2)", (east, north),
                        textcoords="offset points", xytext=(8, 6), fontsize=10)
        legend.append(Line2D([0], [0], marker="o", linestyle="", markersize=10, color=color,
                             label=f"{plant}: filled is sure, outline is unsure"))
    ax.set_xlabel("meters east of the patches' center")
    ax.set_ylabel("meters north of the patches' center")
    ax.set_title(title)
    ax.set_aspect("equal", adjustable="datalim")
    ax.autoscale_view()
    ax.margins(0.15)
    ax.grid(True, linewidth=0.4)
    ax.legend(handles=legend, loc="best", fontsize=9)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)
    return True


def count_or_range(a: float, b: float, unit: str = "") -> str:
    lo, hi = sorted((round(a), round(b)))
    return f"{lo}{unit}" if lo == hi else f"{lo} to {hi}{unit}"


def build_outputs(annotation_csv: str, out_dir: str, merge_m: float = DEFAULT_MERGE_M,
                  public: bool = False) -> dict:
    marks, problems = read_annotations(annotation_csv)
    patches = merge_marks(marks, merge_m)
    os.makedirs(out_dir, exist_ok=True)
    observers = sorted({p.observer for p in patches})
    primary = [p for p in patches if p.observer == observers[0]] if observers else []
    rows = table_rows(patches, public)
    suffix = "_public" if public else ""

    with open(os.path.join(out_dir, f"patches{suffix}.csv"), "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else ["id"])
        writer.writeheader()
        writer.writerows(rows)
    with open(os.path.join(out_dir, f"patches{suffix}.geojson"), "w", encoding="utf-8") as f:
        json.dump(geojson(patches, public), f, indent=2)

    comparison = compare_observers(patches, merge_m)
    pairs = near_pairs(patches, merge_m)
    ground = {obs: ground_check_counts([p for p in patches if p.observer == obs]) for obs in observers}
    summary = [f"Patch table from {os.path.basename(annotation_csv)}",
               f"Merge distance {merge_m:g} m. {len(marks)} marks became {len(patches)} patches.",
               "Area is length x width: the box around each stand.", ""]
    if problems:
        summary += [f"UNREADABLE ROWS ({len(problems)}), not counted:"] + [f"  {p}" for p in problems] + [""]
    for obs in observers:
        mine = [p for p in patches if p.observer == obs]
        parts = []
        for plant in PLANTS:
            stand = [p for p in mine if p.plant == plant]
            if stand:
                parts.append(f"{len(stand)} {plant} patch(es), "
                             f"{sum(1 for p in stand if p.confidence == 'sure')} sure, "
                             f"{sum(p.area_m2 for p in stand):.0f} m2 in total")
        summary.append(f"{obs}: " + "; ".join(parts))
    if pairs:
        summary += ["", "CLOSE PAIRS that did not merge. Look at each on the map: "
                        "one stand marked twice, or two real stands?"]
        summary += [f"  {obs}: {a} and {b} are {d:.1f} m apart" for obs, a, b, d in pairs]
    if comparison:
        a_name, b_name = comparison["observers"]
        summary += ["", f"Observer comparison: {a_name} against {b_name}"]
        for plant in PLANTS:
            c, area = comparison["counts"][plant], comparison["areas"][plant]
            if not (c[a_name] or c[b_name]):
                continue
            summary.append(f"  {plant}: {a_name} {c[a_name]} patch(es) and {area[a_name]:.0f} m2, "
                           f"{b_name} {c[b_name]} patch(es) and {area[b_name]:.0f} m2, "
                           f"marked by both {c['both']}. Report {count_or_range(c[a_name], c[b_name])} "
                           f"patch(es) covering {count_or_range(area[a_name], area[b_name], ' m2')}")
        for p in comparison["only_a"]:
            summary.append(f"  only {a_name}: {p.plant} {p.patch_id} at {fmt_coord(p.lat, public)}, {fmt_coord(p.lon, public)}")
        for p in comparison["only_b"]:
            summary.append(f"  only {b_name}: {p.plant} {p.patch_id} at {fmt_coord(p.lat, public)}, {fmt_coord(p.lon, public)}")
        for pa, pb in comparison["confidence_disagree"]:
            summary.append(f"  confidence differs on {pa.plant} {pa.patch_id}: "
                           f"{a_name} says {pa.confidence}, {b_name} says {pb.confidence}")
        if comparison["extra_observers"]:
            summary.append(f"  not compared: {', '.join(comparison['extra_observers'])}")
    else:
        summary += ["", "One observer only. There is no error estimate yet. "
                        "Get a second observer or repeat the marking before reporting."]
    summary.append("")
    checked = {obs: g for obs, g in ground.items() if g["visited"]}
    if checked:
        for obs, g in checked.items():
            line = (f"Ground check ({obs}): {g['visited']} of {g['patches']} patches visited. "
                    f"{g['confirmed']} of {g['visited']} were the mapped plant, "
                    f"{g['not_confirmed']} were not")
            if g["disputed"]:
                line += f", {g['disputed']} have marks that disagree"
            summary.append(line + ".")
    else:
        summary.append("Ground check: no patch has a ground_check value yet. MR-12 asks for a sample.")
    summary += ["", markdown_table(rows)]
    with open(os.path.join(out_dir, f"patch_summary{suffix}.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(summary))

    png_path = os.path.join(out_dir, f"patches{suffix}.png")
    title = f"Patches marked by {observers[0]}" if observers else "No patches"
    wrote_png = write_png(primary, png_path, title)
    return {"marks": len(marks), "patches": patches, "problems": problems,
            "comparison": comparison, "near_pairs": pairs, "ground": ground,
            "png": wrote_png, "summary": "\n".join(summary)}


def main() -> int:
    parser = argparse.ArgumentParser(description="Annotation CSV to the MR-12 patch table and map.")
    parser.add_argument("annotations")
    parser.add_argument("out_dir")
    parser.add_argument("--merge-m", type=float, default=DEFAULT_MERGE_M)
    parser.add_argument("--public", action="store_true",
                        help="round coordinates to 2 decimal places in every output")
    args = parser.parse_args()
    result = build_outputs(args.annotations, args.out_dir, args.merge_m, args.public)
    print(result["summary"])
    if not result["png"]:
        print("No PNG written (matplotlib is not installed or there are no patches). "
              "Open the GeoJSON in QGIS instead.")
    return 1 if result["problems"] else 0


if __name__ == "__main__":
    sys.exit(main())
