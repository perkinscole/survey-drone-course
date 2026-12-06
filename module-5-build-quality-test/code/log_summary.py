#!/usr/bin/env python3
"""Pull a short flight summary from an ArduPilot Copter dataflash log (.bin).

STATUS: tested against a synthetic log built in test_log_summary.py, using the
message formats in the ArduPilot source. NOT YET TESTED AGAINST A REAL FLIGHT
LOG. Check its numbers by hand against Mission Planner's log browser on your
first real log (test card TC-05) before you rely on it.

Usage:
    python3 log_summary.py 00000012.BIN
    python3 log_summary.py 00000012.BIN --capacity-mah 5000

Reads these log messages (names from the ArduPilot Copter log message list):
    VIBE  VibeX, VibeY, VibeZ (m/s/s) and Clip (count of clipping events)
    BAT   Volt (V), Curr (A), CurrTot (consumed capacity)
    CTUN  ThO (throttle out, 0 to 1), Alt (m above home)
    GPS   NSats, HDop
    POWR  Vcc (autopilot board voltage)

Needs pymavlink (pip install pymavlink) to read a .bin file. The summary
functions themselves take plain dicts, so they run and test without it.
"""
import argparse
import statistics
import sys

# Limits. Sources are in lesson-3-test-cards.md.
LIMITS = {
    "vibe_ok": 30.0,       # m/s/s. ArduPilot: below 30 is normally acceptable
    "vibe_bad": 60.0,      # m/s/s. ArduPilot: above 60 nearly always has problems
    "clip_ok": 0,          # ArduPilot: clipping of 0 is good
    "hdop_good": 1.5,      # ArduPilot: below 1.5 is very good
    "hdop_bad": 2.0,       # ArduPilot: over 2.0 could mean bad position
    "nsats_min": 12,       # ArduPilot: falling below 12 is bad
    "vcc_swing": 0.15,     # V. ArduPilot: variations of 0.10 to 0.15 V are normal
    "hover_thr_max": 0.50, # AIRCRAFT.md design target
    "pack_land_now": 14.0, # V. AIRCRAFT.md land-now level for the 4S pack
}
FLYING_ALT_M = 0.5   # samples with CTUN.Alt above this count as flying
FLYING_THR = 0.10    # or throttle out above this, if there is no altitude


def read_bin(path, wanted=("VIBE", "BAT", "CTUN", "GPS", "POWR")):
    """Read a .bin log with pymavlink. Returns {message name: [dict, ...]}."""
    from pymavlink import mavutil  # imported here so the rest runs without it
    log = mavutil.mavlink_connection(path)
    out = {name: [] for name in wanted}
    while True:
        m = log.recv_match(type=list(wanted))
        if m is None:
            break
        out[m.get_type()].append(m.to_dict())
    return out


def _first_instance(rows, key):
    """Keep only instance 0 of a message that has several instances."""
    return [r for r in rows if r.get(key, 0) in (0, None)]


def flying_window(ctun):
    """Return (start_us, end_us) of the airborne part, or None if never airborne."""
    times = [r["TimeUS"] for r in ctun
             if r.get("Alt", 0.0) > FLYING_ALT_M and r.get("ThO", 0.0) > FLYING_THR]
    if not times:
        return None
    return min(times), max(times)


def _within(rows, window):
    if window is None:
        return []
    lo, hi = window
    return [r for r in rows if lo <= r["TimeUS"] <= hi]


def summarize(msgs):
    """Turn {name: [dict, ...]} into one flat dict of summary numbers.

    Any number that cannot be worked out is None.
    """
    s = {}
    ctun = msgs.get("CTUN", [])
    window = flying_window(ctun)
    s["airborne"] = window is not None
    s["flight_time_s"] = (window[1] - window[0]) / 1e6 if window else 0.0

    fly_ctun = _within(ctun, window)
    s["hover_throttle_median"] = (
        statistics.median(r["ThO"] for r in fly_ctun) if fly_ctun else None)
    s["max_alt_m"] = max((r.get("Alt", 0.0) for r in fly_ctun), default=None)

    vibe = _first_instance(msgs.get("VIBE", []), "IMU")
    fly_vibe = _within(vibe, window) or vibe
    for axis in ("VibeX", "VibeY", "VibeZ"):
        vals = [r[axis] for r in fly_vibe]
        s[axis + "_max"] = max(vals) if vals else None
        s[axis + "_mean"] = sum(vals) / len(vals) if vals else None
    all_vibe = msgs.get("VIBE", [])
    s["clip_total"] = max((r.get("Clip", 0) for r in all_vibe), default=None)

    bat = _first_instance(msgs.get("BAT", []), "Inst")
    fly_bat = _within(bat, window)
    s["volt_start"] = bat[0]["Volt"] if bat else None
    s["volt_min"] = min((r["Volt"] for r in (fly_bat or bat)), default=None)
    s["volt_sag"] = (s["volt_start"] - s["volt_min"]) if bat else None
    s["curr_max_a"] = max((r["Curr"] for r in (fly_bat or bat)), default=None)
    s["curr_mean_a"] = (
        sum(r["Curr"] for r in fly_bat) / len(fly_bat) if fly_bat else None)
    # CurrTot: the source comment says amp hours with a 0.001 multiplier, so the
    # stored number should be milliamp hours. Unverified against a real log.
    s["used_mah"] = bat[-1].get("CurrTot") if bat else None

    gps = _first_instance(msgs.get("GPS", []), "I")
    fly_gps = _within(gps, window) or gps
    s["nsats_min"] = min((r["NSats"] for r in fly_gps), default=None)
    s["hdop_max"] = max((r["HDop"] for r in fly_gps), default=None)

    powr = msgs.get("POWR", [])
    vcc = [r["Vcc"] for r in powr]
    s["vcc_min"] = min(vcc) if vcc else None
    s["vcc_swing"] = (max(vcc) - min(vcc)) if vcc else None
    return s


def check(s, limits=LIMITS):
    """Return a list of (name, verdict, detail). Verdict is OK, LOOK or STOP.

    LOOK means open the log and look at the plot before the next card.
    STOP means the next card is no-go until the cause is found.
    """
    out = []

    def add(name, verdict, detail):
        out.append((name, verdict, detail))

    vmax = [s.get(a + "_max") for a in ("VibeX", "VibeY", "VibeZ")]
    if None in vmax:
        add("vibration", "LOOK", "no VIBE data in log")
    else:
        worst = max(vmax)
        verdict = "OK" if worst < limits["vibe_ok"] else (
            "LOOK" if worst < limits["vibe_bad"] else "STOP")
        add("vibration", verdict, "worst axis peak %.1f m/s/s" % worst)

    clip = s.get("clip_total")
    if clip is not None:
        add("clipping", "OK" if clip <= limits["clip_ok"] else "STOP", "%d events" % clip)

    thr = s.get("hover_throttle_median")
    if thr is not None:
        add("hover throttle", "OK" if thr <= limits["hover_thr_max"] else "LOOK",
            "median throttle out %.2f while airborne" % thr)

    vmin = s.get("volt_min")
    if vmin is not None:
        add("battery minimum", "OK" if vmin > limits["pack_land_now"] else "STOP",
            "%.2f V lowest, sag %.2f V from start" % (vmin, s["volt_sag"]))

    if s.get("nsats_min") is not None:
        ok = s["nsats_min"] >= limits["nsats_min"]
        add("GPS satellites", "OK" if ok else "LOOK", "lowest count %d" % s["nsats_min"])
    if s.get("hdop_max") is not None:
        h = s["hdop_max"]
        verdict = "OK" if h < limits["hdop_good"] else (
            "LOOK" if h <= limits["hdop_bad"] else "STOP")
        add("GPS HDop", verdict, "highest %.2f" % h)

    if s.get("vcc_swing") is not None:
        add("board voltage", "OK" if s["vcc_swing"] <= limits["vcc_swing"] else "LOOK",
            "swing %.2f V, lowest %.2f V" % (s["vcc_swing"], s["vcc_min"]))
    return out


def check_mr7(s, capacity_mah=5000.0):
    """MR-7: a flight of 12 minutes or less that lands with at least 30% battery left.

    TODO(learner): write this check. Return a tuple (verdict, detail) where
    verdict is "OK" or "STOP".
      - Work out percent remaining from s["used_mah"] and capacity_mah.
      - Decide what you do when used_mah is None or zero (no current sensor data).
      - Compare with your charger's put-back figure after TC-06 and note any gap.
    Done looks like: test_mr7_check in test_log_summary.py runs (it is skipped
    until this function stops raising), and the result for your TC-06 log
    matches the percent you worked out by hand on the card.
    """
    raise NotImplementedError("TODO(learner): MR-7 reserve check")


def format_report(s, checks):
    lines = []
    if not s["airborne"]:
        lines.append("No airborne segment found (ground run or props-off log).")
    else:
        lines.append("Airborne time: %.0f s, highest altitude %.1f m"
                     % (s["flight_time_s"], s["max_alt_m"]))
    for name, verdict, detail in checks:
        lines.append("%-16s %-5s %s" % (name, verdict, detail))
    if s.get("curr_mean_a") is not None:
        lines.append("Mean current airborne: %.1f A, peak %.1f A"
                     % (s["curr_mean_a"], s["curr_max_a"]))
    if s.get("used_mah") is not None:
        lines.append("Consumed capacity (BAT.CurrTot): %.0f mAh (unit unverified, "
                     "compare with charger put-back)" % s["used_mah"])
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Summarize an ArduPilot Copter .bin log.")
    ap.add_argument("log_path")
    ap.add_argument("--capacity-mah", type=float, default=5000.0)
    args = ap.parse_args(argv)
    try:
        msgs = read_bin(args.log_path)
    except ImportError:
        print("pymavlink is not installed. Run: pip install pymavlink")
        return 2
    s = summarize(msgs)
    print("UNTESTED AGAINST REAL LOGS: confirm these numbers in a log viewer.\n")
    print(format_report(s, check(s)))
    try:
        verdict, detail = check_mr7(s, args.capacity_mah)
        print("%-16s %-5s %s" % ("MR-7 reserve", verdict, detail))
    except NotImplementedError:
        print("MR-7 reserve     ----  not written yet (TODO(learner) in check_mr7)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
