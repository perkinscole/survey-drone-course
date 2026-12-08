#!/usr/bin/env python3
"""Plant blind faults on your mesh nodes, reveal them, and restore the baseline (Build Session A).

Needs the meshtastic command line tool and a baseline file you wrote in Lesson 2:

  {"preset": "LONG_FAST",
   "channel_url": "https://meshtastic.org/e/#...",
   "nodes": {"A": {"role": "CLIENT"}, "B": {"role": "CLIENT"}, "M": {"role": "CLIENT"}}}

Usage:
  python3 tools/plant_fault.py plant mesh-baseline.json --count 2
  python3 tools/plant_fault.py reveal
  python3 tools/plant_fault.py restore mesh-baseline.json

The script asks you to plug in each node in turn, so one USB cable is enough.
It touches every node, including the healthy ones, so that you cannot tell
from the prompts which node got a fault. Every antenna stays on throughout.
"""
import argparse
import json
import os
import random
import subprocess
import sys

import _path  # noqa: F401
from commslab import faults

SEALED = ".mesh-planted"


def cli(args, port=None, runner=subprocess.run):
    cmd = ["meshtastic"] + (["--port", port] if port else []) + list(args)
    return runner(cmd, capture_output=True, text=True, timeout=120)


def load_baseline(path):
    with open(path, encoding="utf-8") as f:
        baseline = json.load(f)
    faults.validate_baseline(baseline)
    return baseline


def plant(baseline, count, rng, port=None, runner=subprocess.run, ask=input, out=sys.stdout, sealed=SEALED):
    if os.path.exists(sealed):
        print("Faults are already planted. Run reveal and restore first.", file=out)
        return 1
    plan = dict((node, key) for key, node in faults.choose(baseline, count, rng))
    with open(sealed, "w", encoding="utf-8") as f:
        f.write(faults.seal([(key, node) for node, key in plan.items()]))
    for node in baseline["nodes"]:
        ask(f"Plug in node {node}, antenna on, and press Enter. ")
        args = faults.FAULTS[plan[node]].args if node in plan else ("--get", "lora.region")
        result = cli(args, port, runner)
        print(f"node {node}: done" if result.returncode == 0 else f"node {node}: the command failed, run restore", file=out)
    print(f"{count} fault(s) planted. Find them, write them down, then run reveal and restore.", file=out)
    return 0


def reveal(out=sys.stdout, sealed=SEALED):
    if not os.path.exists(sealed):
        print("Nothing is planted.", file=out)
        return 1
    with open(sealed, encoding="utf-8") as f:
        for key, node in faults.unseal(f.read()):
            print(f"node {node}: {key}. {faults.FAULTS[key].what}", file=out)
    return 0


def restore(baseline, port=None, runner=subprocess.run, ask=input, out=sys.stdout, sealed=SEALED):
    failed = False
    for node in baseline["nodes"]:
        ask(f"Plug in node {node}, antenna on, and press Enter. ")
        for args in faults.restore_args(baseline, node):
            result = cli(args, port, runner)
            failed = failed or result.returncode != 0
        print(f"node {node}: baseline written", file=out)
    if failed:
        print("At least one command failed. Check each node with 'meshtastic --info' against your settings record.", file=out)
        return 1
    if os.path.exists(sealed):
        os.remove(sealed)
    print("Restored. Confirm with a probe to every node.", file=out)
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="command", required=True)
    p = sub.add_parser("plant")
    p.add_argument("baseline")
    p.add_argument("--count", type=int, default=2)
    p.add_argument("--port")
    p.add_argument("--seed", type=int, default=None)
    sub.add_parser("reveal")
    r = sub.add_parser("restore")
    r.add_argument("baseline")
    r.add_argument("--port")
    args = ap.parse_args(argv)
    if args.command == "reveal":
        return reveal()
    baseline = load_baseline(args.baseline)
    if args.command == "plant":
        return plant(baseline, args.count, random.Random(args.seed), args.port)
    return restore(baseline, args.port)


if __name__ == "__main__":
    raise SystemExit(main())
