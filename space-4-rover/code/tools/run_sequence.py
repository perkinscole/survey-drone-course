"""Run a sequence in the simulator, and then, only if you ask, on the rover.

    python3 tools/run_sequence.py data/square.seq
    python3 tools/run_sequence.py data/square.seq --world data/course_rock.json
    python3 tools/run_sequence.py data/square.seq --rover        (on the Pi)

The rover run is refused unless the same file has just passed validation
and finished in the simulator without a safe mode entry.
"""

import argparse

import _common as c
from roverlab import sequence
from roverlab.executive import Executive


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--world", help="JSON file of obstacles for the simulator")
    ap.add_argument("--config")
    ap.add_argument("--rover", action="store_true", help="after the simulator, run on the real rover")
    ap.add_argument("--fault", action="append", default=[], help="simulator fault, for example motor_reversed_left")
    a = ap.parse_args(argv)
    cfg = c.load_config(a.config)
    try:
        with open(a.file) as f:
            seq = sequence.parse(f.read())
    except sequence.SequenceError as e:
        print(f"REJECTED on the ground: {e}")
        return 2
    problems = sequence.validate(seq, cfg)
    if problems:
        print("REJECTED on the ground:")
        for p in problems:
            print("  " + p)
        return 2
    packed = sequence.encode(seq)
    est = sum(sequence.estimate_seconds(seq, cfg))
    print(f"valid: {len(seq.commands)} commands, {len(packed)} bytes packed, about {est:.0f} s to run")
    print("--- simulator ---")
    hw = c.make_rover(cfg, False, a.world, a.fault)
    r = Executive(hw, cfg).run(seq)
    c.print_result(r, hw.truth_pose())
    if not a.rover:
        return 0
    if r.mode == "SAFE":
        print("Not sent to the rover: the simulator run ended in safe mode.")
        return 3
    input("Rover on the floor, wheels clear, you ready to lift it? Press Enter to run, Ctrl-C to stop. ")
    print("--- rover ---")
    hw = c.make_rover(cfg, True)
    try:
        r = Executive(hw, cfg).run(seq)
    finally:
        hw.close()
    c.print_result(r)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
