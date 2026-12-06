#!/usr/bin/env python3
"""Turn a thrust stand recording into the Lesson 2 table.

Inputs
  stream CSV   what the Pico printed: time_ms,raw,grams,mark
               (lines starting with "#" are skipped)
  meter CSV    what you read off the inline watt meter and typed in:
               throttle_pct,volts,amps
               Include a row for throttle 0. That is the idle power of the
               autopilot and ESC with the motor stopped. It is subtracted so
               the table shows motor power only.

Output
  A table of throttle, thrust (g), volts, amps, watts, motor watts and
  grams per watt, a text plot, and the hover point for a given weight.

Examples
  python3 analyze.py record --port /dev/ttyACM0 --out my_stream.csv
  python3 analyze.py table --stream my_stream.csv --meter my_meter.csv
  python3 analyze.py table --stream sample_stream_SYNTHETIC.csv \
      --meter sample_meter_SYNTHETIC.csv --takeoff-g 1847
"""

import argparse
import csv
import statistics
import sys

PLATEAU_FRACTION = 0.8   # samples above this fraction of a step's peak count as steady
MOTORS = 4


def read_stream(path):
    """Return {mark: [grams, ...]} from a Pico recording."""
    by_mark = {}
    with open(path, newline="") as f:
        rows = (line for line in f if line.strip() and not line.startswith("#"))
        for row in csv.DictReader(rows):
            try:
                mark = float(row["mark"])
                grams = float(row["grams"])
            except (KeyError, TypeError, ValueError):
                continue  # a torn line from the serial port
            by_mark.setdefault(mark, []).append(grams)
    return by_mark


def read_meter(path):
    """Return {throttle_pct: (volts, amps)} from the hand-typed watt meter file."""
    readings = {}
    with open(path, newline="") as f:
        rows = (line for line in f if line.strip() and not line.startswith("#"))
        for row in csv.DictReader(rows):
            readings[float(row["throttle_pct"])] = (float(row["volts"]), float(row["amps"]))
    return readings


def steady_thrust(samples):
    """Median of the samples on the plateau of one throttle step.

    A step contains spin-up, a steady part and spin-down. Samples above
    PLATEAU_FRACTION of the peak are treated as the steady part.
    """
    if not samples:
        raise ValueError("no samples in this step")
    peak = max(samples)
    if peak <= 0:
        return statistics.median(samples)
    plateau = [s for s in samples if s >= PLATEAU_FRACTION * peak]
    return statistics.median(plateau)


def build_table(by_mark, meter):
    """Join thrust and watt meter readings into a list of row dicts, sorted by throttle."""
    idle_watts = 0.0
    if 0.0 in meter:
        idle_watts = meter[0.0][0] * meter[0.0][1]
    table = []
    for throttle in sorted(by_mark):
        if throttle == 0 or throttle not in meter:
            continue
        volts, amps = meter[throttle]
        watts = volts * amps
        motor_watts = watts - idle_watts
        thrust = steady_thrust(by_mark[throttle])
        table.append({
            "throttle_pct": throttle,
            "thrust_g": thrust,
            "volts": volts,
            "amps": amps,
            "watts": watts,
            "motor_watts": motor_watts,
            "g_per_w": thrust / motor_watts if motor_watts > 0 else 0.0,
        })
    return table


def interpolate(table, key_in, value, key_out):
    """Straight-line interpolation between the two table rows that bracket value."""
    rows = sorted(table, key=lambda r: r[key_in])
    for low, high in zip(rows, rows[1:]):
        if low[key_in] <= value <= high[key_in]:
            span = high[key_in] - low[key_in]
            if span == 0:
                return low[key_out]
            t = (value - low[key_in]) / span
            return low[key_out] + t * (high[key_out] - low[key_out])
    raise ValueError("%s=%s is outside the measured range" % (key_in, value))


def hover_point(table, takeoff_g):
    """What one motor does when the aircraft hovers at takeoff_g."""
    per_motor = takeoff_g / MOTORS
    return {
        "thrust_g": per_motor,
        "throttle_pct": interpolate(table, "thrust_g", per_motor, "throttle_pct"),
        "motor_watts": interpolate(table, "thrust_g", per_motor, "motor_watts"),
        "g_per_w": per_motor / interpolate(table, "thrust_g", per_motor, "motor_watts"),
    }


def thrust_to_weight(table, takeoff_g):
    max_thrust = max(row["thrust_g"] for row in table)
    return MOTORS * max_thrust / takeoff_g


def mission_verdict(table, takeoff_g):
    """TODO(learner): decide pass or fail against the targets in AIRCRAFT.md.

    Return a dict like
        {"thrust_to_weight_ok": True, "hover_throttle_ok": False}
    using thrust_to_weight() and hover_point(). The targets are thrust to
    weight of 2 to 1 or more and hover throttle of 50% or less.

    Before you write it, decide which "throttle" the 50% target means: the
    raw percent you typed into Motor Test, or the fraction of full thrust.
    Lesson 2 explains the difference. Write your choice in a comment.

    Done looks like: test_mission_verdict in test_analyze.py passes with
    your function, and the verdict for your own recording is in the build
    record.
    """
    raise NotImplementedError("TODO(learner): see the docstring")


def format_table(table):
    lines = ["throttle%  thrust_g   volts    amps   watts  motor_W   g/W"]
    for r in table:
        lines.append("%8.0f  %8.0f  %6.2f  %6.2f  %6.1f  %7.1f  %5.2f" % (
            r["throttle_pct"], r["thrust_g"], r["volts"], r["amps"],
            r["watts"], r["motor_watts"], r["g_per_w"]))
    return "\n".join(lines)


def text_plot(table, key, label, width=50):
    top = max(r[key] for r in table) or 1.0
    lines = ["%s against throttle" % label]
    for r in table:
        bar = "#" * int(round(width * r[key] / top))
        lines.append("%4.0f%% |%s %.1f" % (r["throttle_pct"], bar, r[key]))
    return "\n".join(lines)


def record(port, out_path, baud=115200):
    """Copy the Pico's serial output to a file. Type commands, Ctrl-C to stop.

    Needs pyserial, which is installed with pymavlink.
    """
    import threading
    import serial  # pyserial

    link = serial.Serial(port, baud, timeout=1)

    def pump():
        with open(out_path, "w") as out:
            while True:
                line = link.readline().decode("ascii", "replace")
                if not line:
                    continue
                out.write(line)
                out.flush()
                if line.startswith("#"):
                    print(line.strip())

    threading.Thread(target=pump, daemon=True).start()
    print("Recording to %s. Commands: tare | cal <grams> | mark <throttle percent>. Ctrl-C stops." % out_path)
    try:
        while True:
            link.write((input() + "\r\n").encode("ascii"))
    except (KeyboardInterrupt, EOFError):
        print("stopped")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    rec = sub.add_parser("record", help="save the Pico's output to a file")
    rec.add_argument("--port", required=True)
    rec.add_argument("--out", required=True)
    tab = sub.add_parser("table", help="print the table, plots and hover point")
    tab.add_argument("--stream", required=True)
    tab.add_argument("--meter", required=True)
    tab.add_argument("--takeoff-g", type=float, help="takeoff weight in grams from the weight budget")
    args = parser.parse_args(argv)

    if args.command == "record":
        record(args.port, args.out)
        return 0

    table = build_table(read_stream(args.stream), read_meter(args.meter))
    if not table:
        print("No throttle steps found in both files.", file=sys.stderr)
        return 1
    print(format_table(table))
    print()
    print(text_plot(table, "thrust_g", "Thrust (g)"))
    print()
    print(text_plot(table, "g_per_w", "Grams per watt"))
    if args.takeoff_g:
        print()
        print("Takeoff weight %.0f g, %d motors" % (args.takeoff_g, MOTORS))
        print("Thrust to weight at the highest step: %.2f to 1" % thrust_to_weight(table, args.takeoff_g))
        try:
            h = hover_point(table, args.takeoff_g)
            print("Hover: %.0f g per motor at about %.0f%% raw throttle, %.1f W per motor, %.2f g/W" % (
                h["thrust_g"], h["throttle_pct"], h["motor_watts"], h["g_per_w"]))
            print("Hover thrust is %.0f%% of the highest measured thrust" % (
                100 * h["thrust_g"] / max(r["thrust_g"] for r in table)))
        except ValueError as err:
            print("Hover point not found: %s" % err)
    return 0


if __name__ == "__main__":
    sys.exit(main())
