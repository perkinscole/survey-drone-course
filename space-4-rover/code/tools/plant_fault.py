"""Build Session A fault hunt, simulator part: a fault you cannot see.

    python3 tools/plant_fault.py plant      picks one fault, hides which
    python3 tools/plant_fault.py run data/taped_course.seq
    python3 tools/plant_fault.py reveal

`run` shows only what the rover would downlink. Diagnose from that, write
your answer down, then reveal.

Rover part, on the Pi: one wrong number in rover_config.json, chosen for you.

    python3 tools/plant_fault.py config-plant
    python3 tools/plant_fault.py config-restore     says what it was, puts the file back
"""

import argparse
import base64
import copy
import json
import os
import random

import _common as c
from roverlab import sequence, telemetry
from roverlab.executive import Executive

SEALED = os.path.join(c.CODE, ".planted_fault")
FAULTS = {
    "motor_reversed_left": "The left motors' wires are swapped at the driver: commanded forward, they run backward.",
    "encoder_dead_right": "The right encoder gives no counts: sensor unplugged, or out of line with the disc.",
    "ticks_per_rev_wrong": "rover_config has 40 ticks per turn where the disc has 20: every distance is halved.",
    "wheel_diameter_wrong": "rover_config has a wheel diameter of 0.083 m where the wheel measures 0.063 m: every distance reads 32% long.",
    "gyro_sign": "The IMU is mounted upside down: left turns read as right turns.",
}


CONFIG_BACKUP = os.path.join(c.CODE, ".rover_config.sealed")
CONFIG_FAULTS = {
    "ticks_per_rev doubled": lambda cfg: {"ticks_per_rev": cfg.ticks_per_rev * 2},
    "wheel_diameter_m 30% too large": lambda cfg: {"wheel_diameter_m": round(cfg.wheel_diameter_m * 1.3, 4)},
    "use_gyro off and turn_scrub set to 1.0": lambda cfg: {"use_gyro": False, "turn_scrub": 1.0},
}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("action", choices=["plant", "run", "reveal", "config-plant", "config-restore"])
    ap.add_argument("file", nargs="?", default=os.path.join(c.CODE, "data", "taped_course.seq"))
    ap.add_argument("--seed", type=int)
    a = ap.parse_args(argv)
    if a.action == "config-plant":
        if os.path.exists(CONFIG_BACKUP):
            print("A config fault is already planted. Run config-restore first.")
            return 1
        if not os.path.exists(c.DEFAULT_CONFIG):
            print("No rover_config.json to change. Save yours first (Lesson 1).")
            return 1
        with open(c.DEFAULT_CONFIG) as f:
            raw = json.load(f)
        with open(CONFIG_BACKUP, "w") as f:
            json.dump(raw, f)
        name = random.Random(a.seed).choice(sorted(CONFIG_FAULTS))
        raw.update(CONFIG_FAULTS[name](c.load_config()))
        with open(CONFIG_BACKUP + ".name", "w") as f:
            f.write(base64.b64encode(name.encode()).decode())
        with open(c.DEFAULT_CONFIG, "w") as f:
            json.dump(raw, f)  # one line, so the changed value does not stand out
        print("One number in rover_config.json is now wrong. Do not open the file. Drive, measure, diagnose.")
        return 0
    if a.action == "config-restore":
        if not os.path.exists(CONFIG_BACKUP):
            print("No config fault planted.")
            return 1
        print("It was:", base64.b64decode(open(CONFIG_BACKUP + ".name").read()).decode())
        with open(CONFIG_BACKUP) as f:
            raw = json.load(f)
        with open(c.DEFAULT_CONFIG, "w") as f:
            json.dump(raw, f, indent=1)
        os.remove(CONFIG_BACKUP)
        os.remove(CONFIG_BACKUP + ".name")
        print("rover_config.json restored.")
        return 0
    if a.action == "plant":
        name = random.Random(a.seed).choice(sorted(FAULTS))
        with open(SEALED, "w") as f:
            f.write(base64.b64encode(name.encode()).decode())
        print("One fault planted. Run a sequence and read the downlink.")
        return 0
    if not os.path.exists(SEALED):
        print("Nothing planted. Run: plant")
        return 1
    name = base64.b64decode(open(SEALED).read()).decode()
    if a.action == "reveal":
        print(f"{name}: {FAULTS[name]}")
        os.remove(SEALED)
        return 0
    cfg = c.load_config()
    believed = copy.copy(cfg)  # what the rover's software believes
    faults = [name] if name in ("motor_reversed_left", "encoder_dead_right", "gyro_sign") else []
    if name == "ticks_per_rev_wrong":
        believed.ticks_per_rev = cfg.ticks_per_rev * 2
    if name == "wheel_diameter_wrong":
        believed.wheel_diameter_m = 0.083
    hw = c.make_rover(cfg, False, faults=faults)
    r = Executive(hw, believed).run(sequence.parse(open(a.file).read()))
    d = telemetry.parse_downlink(telemetry.build_downlink(r, 1, 200))
    t = hw.truth_pose()
    print(json.dumps({k: d[k] for k in ("mode", "fault", "commands_done", "commands_total", "x_m", "y_m",
                                        "heading_deg", "odometer_m", "seconds", "events")}, indent=1))
    print(f"You walk in with a tape measure. The rover is really at x {t.x:.2f} m, y {t.y:.2f} m, heading {t.heading_deg:.0f} deg.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
