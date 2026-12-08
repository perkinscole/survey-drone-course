"""The ground station: one planning cycle per run.

    python3 tools/ground.py data/waypoint.seq --link sim --world data/course_rock.json
    python3 tools/ground.py plan.seq --link tcp --host rover.local --delay 240 --bps 100
    python3 tools/ground.py plan.seq --link mesh --port /dev/ttyUSB0 --delay 240
    python3 tools/ground.py --resume --link tcp --host rover.local

What it does, in order: validate the plan, run it in the simulator from where
the last downlink said the rover is, refuse to send a plan that the simulator
ends in safe mode, uplink it through the delayed slow link, wait, and save the
downlink in sols/sol_NNN/. With --link sim the rover is simulated too and the
clock is jumped, so a 20 minute light time costs you nothing.
"""

import argparse
import json
import os
import time

import _common as c
from roverlab import link, sequence, station
from roverlab.executive import Executive
from roverlab.odometry import Pose
import math


def last_downlink(sol_dir):
    if not os.path.isdir(sol_dir):
        return None, 0
    names = sorted(n for n in os.listdir(sol_dir) if n.startswith("sol_"))
    for name in reversed(names):
        path = os.path.join(sol_dir, name, "downlink.json")
        if os.path.exists(path):
            with open(path) as f:
                return json.load(f), len(names)
    return None, len(names)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", nargs="?")
    ap.add_argument("--resume", action="store_true", help="send RESUME (leave safe mode) in place of a plan")
    ap.add_argument("--status", action="store_true", help="ask for a health report only")
    ap.add_argument("--link", choices=["sim", "tcp", "mesh"], default="sim")
    ap.add_argument("--host", default="rover.local")
    ap.add_argument("--tcp-port", type=int, default=5005)
    ap.add_argument("--port", help="serial port of the ground Meshtastic node")
    ap.add_argument("--delay", type=float, default=240.0, help="one-way delay in seconds")
    ap.add_argument("--bps", type=float, default=100.0, help="bit rate limit in bits per second")
    ap.add_argument("--world", help="simulator obstacles (the rover does not know them)")
    ap.add_argument("--sols", default="sols", help="folder for the sol records")
    ap.add_argument("--config")
    ap.add_argument("--force", action="store_true", help="send even if the simulator run ends in safe mode")
    ap.add_argument("--timeout", type=float, default=3600.0)
    a = ap.parse_args(argv)
    cfg = c.load_config(a.config)
    prev, count = last_downlink(a.sols)
    start = Pose(prev["x_m"], prev["y_m"], math.radians(prev["heading_deg"])) if prev else Pose()

    if a.resume or a.status:
        payload, label = (station.RESUME, "RESUME") if a.resume else (station.STATUS, "STATUS")
        text = label + "\n"
    else:
        if not a.file:
            ap.error("give a sequence file, or --resume, or --status")
        with open(a.file) as f:
            text = f.read()
        try:
            seq = sequence.parse(text)
        except sequence.SequenceError as e:
            print(f"REJECTED on the ground: {e}")
            return 2
        problems = sequence.validate(seq, cfg)
        if problems:
            print("REJECTED on the ground:\n  " + "\n  ".join(problems))
            return 2
        if prev and prev["mode"] == "SAFE":
            print(f"The rover reported safe mode (fault {prev['fault']}). It will reject a sequence. "
                  "Work out why, then send --resume.")
            if not a.force:
                return 3
        # Simulate before you send: from where the rover said it is, with no
        # obstacles except the hazards it has already reported.
        from roverlab.sim import SimRover, World
        known = [(h[0], h[1], 0.10) for h in (prev["hazards"] if prev else [])]
        pre = SimRover(cfg, World(obstacles=known), start=start)
        rr = Executive(pre, cfg, pose=start).run(seq)
        print("--- ground simulation, from the last reported position ---")
        c.print_result(rr)
        if rr.mode == "SAFE" and not a.force:
            print("Not sent: the simulation ended in safe mode.")
            return 3
        payload, label = sequence.encode(seq), f"sequence {seq.seq_id}"

    sol_dir = os.path.join(a.sols, f"sol_{count + 1:03d}")
    os.makedirs(sol_dir, exist_ok=True)
    with open(os.path.join(sol_dir, "plan.seq"), "w") as f:
        f.write(text)

    if a.link == "sim":
        clock = station.FakeClock()
        g_end, r_end = link.LoopbackChannel.pair()
        ground = station.GroundStation(link.DelayedChannel(g_end, a.delay, a.bps, clock))
        state = os.path.join(a.sols, "sim_rover_state.json")
        truth_path = os.path.join(a.sols, "sim_truth.json")
        truth = Pose()
        if os.path.exists(truth_path):
            with open(truth_path) as f:
                truth = Pose(*json.load(f))
        hw = c.make_rover(cfg, False, a.world, start=truth)
        rover = station.RoverNode(hw, cfg, r_end, state_path=state)
        down, tl = station.simulated_cycle(ground, rover, clock, payload)
        with open(truth_path, "w") as f:
            t = hw.truth_pose()
            json.dump([t.x, t.y, t.heading], f)
    else:
        if a.link == "tcp":
            inner = link.TcpChannel.connect(a.host, a.tcp_port)
        else:
            inner = link.MeshtasticChannel(a.port)
        ground = station.GroundStation(link.DelayedChannel(inner, a.delay, a.bps))
        t0 = time.monotonic()
        up_bytes, _ = ground.uplink(payload)
        tl = {"uplink_bytes": up_bytes}
        print(f"uplinked {label}: {up_bytes} bytes. One-way delay {a.delay:g} s at {a.bps:g} bit/s. Waiting...")
        down = None
        while time.monotonic() - t0 < a.timeout and down is None:
            got = ground.collect()
            if got:
                down = got[-1]
                tl["downlink_received_s"] = time.monotonic() - t0
                tl["downlink_bytes"] = down["bytes"]
            time.sleep(0.5)
        inner.close()

    with open(os.path.join(sol_dir, "timeline.json"), "w") as f:
        json.dump(tl, f, indent=1)
    if down is None:
        print("NO DOWNLINK. You know nothing new about the rover. Decide what to send next: --status is the cheapest.")
        return 4
    with open(os.path.join(sol_dir, "downlink.json"), "w") as f:
        json.dump(down, f, indent=1)
    print(f"--- downlink, {down['bytes']} bytes, {tl['downlink_received_s']:.0f} s after you pressed send ---")
    print(f"sol {down['sol']}: {down['commands_done']} of {down['commands_total']} commands, mode {down['mode']}"
          f"{', fault ' + down['fault'] if down['fault'] else ''}")
    print(f"rover believes: x {down['x_m']:.2f} m, y {down['y_m']:.2f} m, heading {down['heading_deg']:.0f} deg, "
          f"odometer {down['odometer_m']:.2f} m, motor pack {down['battery_v']:.2f} V")
    for t, name, value in down["events"]:
        print(f"  {t:5d} s  {name:<12} {value}")
    if down["hazards"]:
        print("hazards seen at:", ", ".join(f"({x:.2f}, {y:.2f})" for x, y in down["hazards"]))
    if down["science_ranges_m"]:
        print("science scan (m):", " ".join(f"{x:.2f}" for x in down["science_ranges_m"]))
    print(f"saved in {sol_dir}/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
