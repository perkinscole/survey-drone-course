#!/usr/bin/env python3
"""Build the course website into docs/ from the Markdown files.

Run from the repository root:  python3 site-src/build_site.py
Needs: pip install markdown-it-py mdit-py-plugins
"""
import json
import posixpath
import re
import shutil
import subprocess
from pathlib import Path

from markdown_it import MarkdownIt
from mdit_py_plugins.anchors import anchors_plugin
from mdit_py_plugins.tasklists import tasklists_plugin

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "site-src"
OUT = ROOT / "docs"
REPO = "https://github.com/perkinscole/survey-drone-course"

md = (
    MarkdownIt("commonmark", {"html": True})
    .enable("table")
    .enable("strikethrough")
    .use(anchors_plugin, max_level=4)
    .use(tasklists_plugin, enabled=True)
)

MODULES = [
    ("space-1-physics-orbits", "Space 1", "Physics to orbits", "Space track"),
    ("space-2-model-rockets", "Space 2", "Model rockets", "Space track"),
    ("space-3-comms-satellites", "Space 3", "Radio and satellites", "Space track"),
    ("space-4-rover", "Space 4", "Rover", "Space track"),
    ("module-0-setup", "Module 0", "Setup", "Aircraft track"),
    ("module-1-electricity-wiring", "Module 1", "Electricity and wiring", "Aircraft track"),
    ("module-2-sensing-payloads", "Module 2", "Sensing and payloads", "Aircraft track"),
    ("module-3-propulsion-airframe", "Module 3", "Propulsion and airframe", "Aircraft track"),
    ("module-4-flight-control-autonomy", "Module 4", "Flight control and autonomy", "Aircraft track"),
    ("module-5-build-quality-test", "Module 5", "Build quality and test", "Aircraft track"),
    ("module-6-field-mission", "Module 6", "Field mission", "Aircraft track"),
    ("module-7-nasa-practice", "Module 7", "NASA practice (stretch)", "Aircraft track"),
    ("module-8-aircraft-design", "Module 8", "Aircraft design: multirotor, fixed wing, VTOL", "Aircraft track"),
    ("module-9-radio-mesh", "Module 9", "Radio and Meshtastic mesh", "Aircraft track"),
    ("module-10-forest-autonomy", "Module 10", "Autonomy in forests", "Aircraft track"),
    ("module-11-jungle-applications", "Module 11", "Autonomous systems in South American forests", "Aircraft track"),
]
REFERENCE = [
    "SPACE.md", "MISSION.md", "AIRCRAFT.md", "SAFETY.md", "PARTS.md", "VERIFY-FIRST.md",
    "faa-study/README.md", "faa-study/study-plan.md", "faa-study/rules-for-this-mission.md",
    "build-record/README.md", "PROGRESS.md", "BUILD_LOG.md",
]
SKIP = {"README.md", "AUTHORING.md"}


def tracked(pattern):
    out = subprocess.run(["git", "ls-files", pattern], cwd=ROOT, capture_output=True, text=True, check=True)
    return [p for p in out.stdout.splitlines() if p]


def slug(path):
    s = path[:-3] if path.endswith(".md") else path
    s = re.sub(r"^module-(\d+)-[a-z-]+?/", r"m\1-", s)
    s = re.sub(r"^space-(\d+)-[a-z-]+?/", r"s\1-", s)
    s = re.sub(r"[^A-Za-z0-9]+", "-", s).strip("-").lower()
    return "p-" + s


def title_of(text, fallback):
    m = re.search(r"^#\s+(.+)$", text, re.M)
    return re.sub(r"[*`]", "", m.group(1)).strip() if m else fallback


def short_title(title):
    t = re.sub(r"^(Module|Space) \d+[,:]?\s*", "", title)
    return t[:1].upper() + t[1:]


def render(path, text, slugs):
    base = posixpath.dirname(path)
    html = md.render(text)

    def fix(m):
        attr, url = m.group(1), m.group(2)
        if re.match(r"^(https?:|mailto:|tel:|data:)", url):
            return f'{attr}="{url}" target="_blank" rel="noopener"' if attr == "href" else m.group(0)
        if url.startswith("#"):
            return f'href="{url}" data-anchor="{url[1:]}"'
        target, _, frag = url.partition("#")
        full = posixpath.normpath(posixpath.join(base, target))
        if attr == "src":
            return f'src="assets/{full}"'
        if full in slugs:
            extra = f' data-anchor="{frag}"' if frag else ""
            return f'href="#{slugs[full]}"{extra}'
        if (ROOT / full / "README.md").is_file() and full + "/README.md" in slugs:
            return f'href="#{slugs[full + "/README.md"]}"'
        kind = "tree" if (ROOT / full).is_dir() else "blob"
        return f'href="{REPO}/{kind}/main/{full}" target="_blank" rel="noopener"'

    html = re.sub(r'(href|src)="([^"]*)"', fix, html)
    html = html.replace("<table>", '<div class="tablewrap"><table>').replace("</table>", "</table></div>")
    html = re.sub(r"<h1[^>]*>.*?</h1>", "", html, count=1, flags=re.S)
    return html


def main():
    all_md = [p for p in tracked("*.md") if p not in SKIP]
    slugs = {p: slug(p) for p in all_md}
    slugs["README.md"] = "home"
    pages, nav = [], []
    videos = json.loads((SRC / "videos.json").read_text())

    def add(path, group, kind):
        text = (ROOT / path).read_text()
        title = title_of(text, path)
        page = {"id": slugs[path], "path": path, "title": title, "short": short_title(title),
                "group": group, "kind": kind, "html": render(path, text, slugs)}
        vkey = re.sub(r"^(space-\d+)-[a-z-]+/(lesson-\d+)-.*$", r"\1/\2", path)
        vids = videos.get(path) or videos.get(vkey) or []
        if vids:
            page["videos"] = vids
        if kind == "session":
            n = re.search(r"lesson-(\d)", path)
            tutor = posixpath.join(posixpath.dirname(path), "tutor", f"lesson-{n.group(1)}.md") if n else None
            if tutor and (ROOT / tutor).is_file():
                body = (ROOT / tutor).read_text()
                page["tutor"] = body.split("\n---\n", 1)[-1].strip()
        pages.append(page)
        return page["id"]

    quiz = json.loads((SRC / "quiz.json").read_text())
    for folder, label, name, track in MODULES:
        if not (ROOT / folder / "README.md").is_file():
            continue
        files = [p for p in all_md if p.startswith(folder + "/")]
        readme = (ROOT / folder / "README.md").read_text()
        top = [p for p in files if p.count("/") == 1 and not p.endswith(("README.md", "TO-VERIFY.md", "PHOTOS-NEEDED.md", "/parts.md"))]
        order = []
        for m in re.finditer(r"\]\(([^)#]+\.md)", readme):
            p = posixpath.normpath(posixpath.join(folder, m.group(1)))
            if p in top and p not in order:
                order.append(p)
        order += sorted(p for p in top if p not in order)
        extras = sorted(p for p in files if p not in order and not p.endswith("/README.md") or
                        (p.endswith("/README.md") and p.count("/") > 1))
        entry = {"label": label, "name": name, "track": track, "badge": ("S" if track.startswith("Space") else "") + label.split()[-1],
                 "overview": add(folder + "/README.md", label, "overview"),
                 "sessions": [add(p, label, "session") for p in order],
                 "extras": [add(p, label, "extra") for p in extras]}
        nav.append(entry)
        area_file = ROOT / folder / "quiz-area.json"
        if area_file.is_file():
            area = json.loads(area_file.read_text())
            area["module"] = label
            area["lessons"] = [slugs[p] for p in order if re.search(r"/lesson-\d", p)]
            quiz["areas"].append(area)

    reference = [add(p, "Reference", "reference") for p in REFERENCE if p in slugs]
    done = {p["path"] for p in pages}
    for p in all_md:
        if p not in done:
            reference.append(add(p, "Reference", "reference"))

    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "assets").mkdir(parents=True)
    for pattern in ("*.svg", "*.png", "*.jpg"):
        for p in tracked(pattern):
            if p.startswith(("docs/", "site-src/")):
                continue
            dest = OUT / "assets" / p
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / p, dest)
    for name in ("index.html", "style.css", "app.js"):
        shutil.copyfile(SRC / name, OUT / name)
    (OUT / "quiz.json").write_text(json.dumps(quiz, ensure_ascii=False, indent=1))
    (OUT / ".nojekyll").write_text("")
    with open(OUT / "pages.json", "w") as f:
        f.write("[\n" + ",\n".join(json.dumps(p, ensure_ascii=False) for p in pages) + "\n]\n")
    (OUT / "nav.json").write_text(json.dumps({"modules": nav, "reference": reference}, indent=1))
    print(f"{len(pages)} pages, {sum(1 for _ in (OUT / 'assets').rglob('*') if _.is_file())} assets")


if __name__ == "__main__":
    main()
