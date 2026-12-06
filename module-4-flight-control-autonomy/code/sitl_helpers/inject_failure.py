#!/usr/bin/env python3
"""Inject one failure into a running SITL flight and record what the autopilot does.

    python3 -m sitl_helpers.inject_failure rc_loss      --connect tcp:127.0.0.1:5762
    python3 -m sitl_helpers.inject_failure low_battery  --volts 14.3
    python3 -m sitl_helpers.inject_failure wind         --speed 8 --direction 270
    python3 -m sitl_helpers.inject_failure gps_glitch
    python3 -m sitl_helpers.inject_failure gps_loss
    python3 -m sitl_helpers.inject_failure clear

Failures are made by setting SITL's SIM_ parameters, which exist only in the
simulator. Names are documented at
https://ardupilot.org/dev/docs/SITL_simulation_parameters.html
Some SIM_ names changed between releases, so each failure lists candidate names
and the script uses the first one your SITL build has. If none exist it stops
and tells you to run `param show SIM_*` in MAVProxy.

Ground station link loss is not done here. With MAVProxy running, MAVProxy is
the ground station. Type `set heartbeat 0` at the MAVProxy prompt to stop its
heartbeats, and `set heartbeat 1` to bring them back.
"""
from __future__ import annotations

import argparse
import sys
import time

from .link import Link

# newest name first
CANDIDATES = {
    "rc_fail": ["SIM_RC_FAIL"],
    "batt_volt": ["SIM_BATT_VOLTAGE"],
    "wind_spd": ["SIM_WIND_SPD"],
    "wind_dir": ["SIM_WIND_DIR"],
    "gps_enable": ["SIM_GPS1_ENABLE"],
    "gps_disable_old": ["SIM_GPS_DISABLE"],
    "glitch_x": ["SIM_GPS1_GLTCH_X", "SIM_GPS_GLITCH_X"],
    "glitch_y": ["SIM_GPS1_GLTCH_Y", "SIM_GPS_GLITCH_Y"],
}


class ParamNotFound(RuntimeError):
    pass


def _set(link: Link, key: str, value: float) -> str:
    name = link.first_existing_param(CANDIDATES[key])
    if name is None:
        raise ParamNotFound(
            f"none of {CANDIDATES[key]} exist on this build. Run `param show SIM_*` in MAVProxy, "
            f"find the current name and add it to CANDIDATES in inject_failure.py")
    if not link.set_param(name, value):
        raise RuntimeError(f"{name} was not accepted")
    return f"{name}={value:g}"


def inject(link: Link, failure: str, volts: float = 14.3, speed: float = 8.0,
           direction: float = 270.0, glitch_deg: float = 0.001) -> list[str]:
    """Apply one failure. Returns the parameter changes made, for the test card."""
    if failure == "rc_loss":
        return [_set(link, "rc_fail", 1)]       # 1 = no RC pulses at all
    if failure == "low_battery":
        return [_set(link, "batt_volt", volts)]
    if failure == "wind":
        return [_set(link, "wind_dir", direction), _set(link, "wind_spd", speed)]
    if failure == "gps_glitch":
        # 0.001 degrees of latitude is about 111 m
        return [_set(link, "glitch_x", glitch_deg)]
    if failure == "gps_loss":
        try:
            return [_set(link, "gps_enable", 0)]
        except ParamNotFound:
            return [_set(link, "gps_disable_old", 1)]
    if failure == "clear":
        done = []
        for key, value in (("rc_fail", 0), ("batt_volt", 16.8), ("wind_spd", 0), ("glitch_x", 0),
                           ("glitch_y", 0), ("gps_enable", 1)):
            try:
                done.append(_set(link, key, value))
            except ParamNotFound:
                pass
        return done
    raise ValueError(f"unknown failure {failure!r}")


def observe(link: Link, seconds: float) -> list[tuple[float, str, str]]:
    """Record mode changes and status texts for a while after the injection."""
    start = time.monotonic()
    out = [(0.0, "mode", link.state.mode)]
    n = len(link.state.statustexts)
    mode = link.state.mode
    while time.monotonic() - start < seconds:
        link.pump(0.1)
        t = time.monotonic() - start
        if link.state.mode != mode:
            mode = link.state.mode
            out.append((t, "mode", mode))
        for _, _, text in link.state.statustexts[n:]:
            out.append((t, "statustext", text))
        n = len(link.state.statustexts)
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("failure", choices=["rc_loss", "low_battery", "wind", "gps_glitch", "gps_loss", "clear"])
    ap.add_argument("--connect", default="tcp:127.0.0.1:5762")
    ap.add_argument("--volts", type=float, default=14.3)
    ap.add_argument("--speed", type=float, default=8.0, help="wind speed m/s (MR-9 limit is 8)")
    ap.add_argument("--direction", type=float, default=270.0, help="direction the wind comes from")
    ap.add_argument("--observe", type=float, default=30.0, help="seconds to watch afterwards")
    a = ap.parse_args(argv)
    link = Link(a.connect)
    if not link.wait_heartbeat(30):
        print("no heartbeat", file=sys.stderr)
        return 2
    link.pump(1.0)
    before = (link.state.mode, link.state.rel_alt_m)
    changes = inject(link, a.failure, a.volts, a.speed, a.direction)
    print(f"before: mode {before[0]}, height {before[1]:.0f} m")
    print("set:", ", ".join(changes))
    for t, kind, value in observe(link, a.observe):
        print(f"{t:6.1f} s  {kind:10s} {value}")
    print(f"after: mode {link.state.mode}, height {link.state.rel_alt_m:.0f} m")
    return 0


if __name__ == "__main__":
    sys.exit(main())
