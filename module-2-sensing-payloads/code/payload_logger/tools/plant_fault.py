#!/usr/bin/env python3
"""Plant payload software faults for Build Session B without telling you which.

You work alone, so the script is your second person. It picks faults at
random, applies them to the logger's settings file, and keeps the answer in a
file you agree not to read until you have found them by measurement and logs.

    sudo python tools/plant_fault.py plant --count 2
    sudo systemctl restart payload-logger      # then go hunting
    sudo python tools/plant_fault.py reveal    # after you have written your findings down
    sudo python tools/plant_fault.py restore   # puts everything back, always run this last

Every fault here is safe: it changes a setting or uses up disk space, and
`restore` undoes it. Nothing touches wiring, voltages or the autopilot.
Hardware faults are planted by hand from the cards in build-session-b.md.
"""

from __future__ import annotations

import argparse
import base64
import json
import os
import random
import shutil
import sys

DEFAULT_ENV = "/etc/payload-logger/payload-logger.env"
FILLER_NAME = "zz_filler.bin"
LEAVE_FREE_MB = 100  # never fill the card completely


def read_env(path: str) -> dict[str, str]:
    env: dict[str, str] = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                env[k.strip()] = v.strip()
    return env


def set_env(path: str, key: str, value: str) -> None:
    """Change or add one KEY=value line, keeping comments and order."""
    with open(path, encoding="utf-8") as f:
        lines = f.read().splitlines()
    for i, line in enumerate(lines):
        if line.strip().startswith(key + "="):
            lines[i] = f"{key}={value}"
            break
    else:
        lines.append(f"{key}={value}")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


def fault_baud(env_path: str, env: dict, rng: random.Random) -> str:
    current = env.get("PAYLOAD_BAUD", "921600")
    wrong = rng.choice([b for b in ("57600", "115200", "460800") if b != current])
    set_env(env_path, "PAYLOAD_BAUD", wrong)
    return f"PAYLOAD_BAUD changed from {current} to {wrong}. The autopilot's SERIAL2_BAUD no longer matches."


def fault_device(env_path: str, env: dict, rng: random.Random) -> str:
    set_env(env_path, "PAYLOAD_DEVICE", "/dev/serial1")
    return "PAYLOAD_DEVICE changed to /dev/serial1, which is not the UART on GPIO 14 and 15."


def fault_trigger(env_path: str, env: dict, rng: random.Random) -> str:
    current = env.get("PAYLOAD_TRIGGER_DISTANCE_M", "")
    wrong = f"{float(current) * 2:.2f}" if current else "23.00"
    set_env(env_path, "PAYLOAD_TRIGGER_DISTANCE_M", wrong)
    return f"PAYLOAD_TRIGGER_DISTANCE_M set to {wrong}. Photos are too far apart for MR-5."


def fault_time(env_path: str, env: dict, rng: random.Random) -> str:
    set_env(env_path, "PAYLOAD_TIME_SOURCE", "pi")
    return "PAYLOAD_TIME_SOURCE set to pi. Rows are stamped from the Pi clock, not GPS time."


def fault_exposure(env_path: str, env: dict, rng: random.Random) -> str:
    set_env(env_path, "PAYLOAD_EXPOSURE_US", "20000")
    return "PAYLOAD_EXPOSURE_US set to 20000. That is several pixels of motion blur at 5 m/s."


def fault_disk(env_path: str, env: dict, rng: random.Random) -> str:
    out = env.get("PAYLOAD_OUT", ".")
    os.makedirs(out, exist_ok=True)
    free_mb = shutil.disk_usage(out).free // 1_000_000
    size_mb = max(0, free_mb - LEAVE_FREE_MB)
    path = os.path.join(out, FILLER_NAME)
    with open(path, "wb") as f:
        if size_mb:
            os.posix_fallocate(f.fileno(), 0, size_mb * 1_000_000)
    return f"{size_mb} MB filler file written to {path}. Free space is under the logger's limit."


FAULTS = {
    "baud": fault_baud,
    "device": fault_device,
    "trigger": fault_trigger,
    "time": fault_time,
    "exposure": fault_exposure,
    "disk": fault_disk,
}
# These two both stop the serial link, so planting both hides one behind the other.
EXCLUSIVE = {"baud", "device"}


def choose(count: int, rng: random.Random, allowed: list[str]) -> list[str]:
    names = sorted(allowed)
    rng.shuffle(names)
    picked: list[str] = []
    for n in names:
        if n in EXCLUSIVE and EXCLUSIVE & set(picked):
            continue
        picked.append(n)
        if len(picked) == count:
            break
    return picked


def _paths(env_path: str) -> tuple[str, str]:
    return env_path + ".before-faults", env_path + ".sealed-answer"


def plant(env_path: str, count: int, seed: int | None, allowed: list[str]) -> int:
    backup, sealed = _paths(env_path)
    if os.path.exists(backup):
        print("Faults are already planted. Run restore first.", file=sys.stderr)
        return 1
    rng = random.Random(seed)
    shutil.copy2(env_path, backup)
    picked = choose(count, rng, allowed)
    answers = []
    for name in picked:
        answers.append({"fault": name, "what": FAULTS[name](env_path, read_env(backup), rng)})
    data = base64.b64encode(json.dumps(answers).encode()).decode()
    with open(sealed, "w", encoding="utf-8") as f:
        f.write(data + "\n")
    print(f"{len(picked)} fault(s) planted. Restart the service, then find them. Do not open {sealed}.")
    return 0


def reveal(env_path: str) -> int:
    _, sealed = _paths(env_path)
    if not os.path.exists(sealed):
        print("Nothing is planted.", file=sys.stderr)
        return 1
    with open(sealed, encoding="utf-8") as f:
        answers = json.loads(base64.b64decode(f.read().strip()))
    for a in answers:
        print(f"{a['fault']}: {a['what']}")
    return 0


def restore(env_path: str) -> int:
    backup, sealed = _paths(env_path)
    if not os.path.exists(backup):
        print("Nothing to restore.", file=sys.stderr)
        return 1
    out = read_env(backup).get("PAYLOAD_OUT", ".")
    filler = os.path.join(out, FILLER_NAME)
    if os.path.exists(filler):
        os.remove(filler)
    shutil.move(backup, env_path)
    if os.path.exists(sealed):
        os.remove(sealed)
    print("Settings restored and filler file removed. Restart the service and run a clean check.")
    return 0


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("action", choices=("plant", "reveal", "restore"))
    p.add_argument("--env", default=DEFAULT_ENV, help="the logger's settings file")
    p.add_argument("--count", type=int, default=2, help="how many faults to plant")
    p.add_argument("--seed", type=int, default=None, help="for tests only: makes the choice repeatable")
    p.add_argument("--only", nargs="+", choices=sorted(FAULTS), default=sorted(FAULTS),
                   help="limit the choice to these faults")
    args = p.parse_args(argv)
    if args.action == "plant":
        return plant(args.env, args.count, args.seed, args.only)
    if args.action == "reveal":
        return reveal(args.env)
    return restore(args.env)


if __name__ == "__main__":
    sys.exit(main())
