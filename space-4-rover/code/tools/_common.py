"""Shared by the command line tools: load the config, a world, a rover."""

import json
import os

import _path  # noqa: F401
from roverlab.config import RoverConfig
from roverlab.odometry import Pose
from roverlab.sim import SimRover, World

CODE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_CONFIG = os.path.join(CODE, "rover_config.json")


def load_config(path=None):
    path = path or DEFAULT_CONFIG
    if os.path.exists(path):
        return RoverConfig.load(path)
    print(f"(no {os.path.basename(path)} yet: using the placeholder numbers in roverlab/config.py)")
    return RoverConfig()


def load_world(path):
    if not path:
        return World()
    with open(path) as f:
        raw = json.load(f)
    return World(obstacles=[tuple(o) for o in raw.get("obstacles", [])],
                 stuck_zones=[tuple(o) for o in raw.get("stuck_zones", [])],
                 tilt_zones=[tuple(o) for o in raw.get("tilt_zones", [])])


def make_rover(cfg, real, world_path=None, faults=None, start=None):
    if real:
        from roverlab.hardware import PiRover
        return PiRover(cfg)
    return SimRover(cfg, load_world(world_path), start=start or Pose(), faults=faults)


def print_result(r, truth=None):
    print(f"sequence {r.seq_id}: {r.commands_done} of {r.commands_total} commands done, "
          f"mode {r.mode}{', fault ' + r.fault if r.fault else ''}, {r.seconds:.0f} s")
    for t, name, value in r.events:
        print(f"  {t:7.1f} s  {name:<12} {value}")
    p = r.pose
    print(f"rover believes: x {p.x:.2f} m, y {p.y:.2f} m, heading {p.heading_deg:.0f} deg, odometer {r.odometer_m:.2f} m")
    if truth is not None:
        import math
        print(f"simulated truth: x {truth.x:.2f} m, y {truth.y:.2f} m, heading {truth.heading_deg:.0f} deg "
              f"(position error {math.hypot(p.x - truth.x, p.y - truth.y):.2f} m)")
