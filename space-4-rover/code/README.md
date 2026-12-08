# Space 4 code

Python 3.9 or newer. Standard library only on the laptop, plus `pytest` for the tests. The Raspberry Pi also needs `gpiozero`, `lgpio`, `adafruit-circuitpython-lsm6ds` and `adafruit-circuitpython-ina219` (all four were on PyPI on 2026-12-08). The optional Meshtastic link needs `meshtastic[cli]`.

## How this code was tested. Read this first

**No part of it has run on a rover.** No Raspberry Pi, motor or sensor was connected while this module was written.

What was run on 2026-12-08:

- `python3 -m pytest -q` in this folder: **55 passed, 4 skipped**. The four skips are your exercises (`LEARNER=1` turns them on). They were checked to be solvable: a reference solution passes all four.
- Every tool in `tools/` except `checkout.py` and `rover_main.py` was run by hand against the simulator.
- `TcpChannel` was tested through a local socket pair, not across Wi-Fi.

What that does not prove. Four things rest on reading documentation and source, not on a test with hardware:

1. `roverlab/hardware.py`: the gpiozero calls (`Motor`, `DigitalInputDevice`, `DistanceSensor`) were written from the gpiozero 2.0.1 source, and the sensor calls from the Adafruit library sources. Pin numbers were checked against gpiozero's own header table.
2. `tools/checkout.py` and `tools/rover_main.py`, which only make sense on the Pi.
3. `MeshtasticChannel` in `roverlab/link.py`: written from the meshtastic 2.7.11 library source. It has never sent a packet.
4. The simulator's numbers. Its slip, scrub and sensor noise are placeholders. It shows the right kinds of error. It does not predict the size of yours.

Each lesson checks one piece of hardware before the executive is allowed to use it. Where your rover disagrees with this code, the rover is right. Fix the code and note it in [../TO-VERIFY.md](../TO-VERIFY.md).

## Run the tests

```
cd space-4-rover/code
python3 -m pytest -q
LEARNER=1 python3 -m pytest tests/test_learner_exercises.py -v
```

## Files

| File | Use | Session |
| --- | --- | --- |
| `roverlab/config.py` | Every number that describes your rover. Saved as `rover_config.json` | 1, 2 |
| `roverlab/mobility.py` | Wheel speed, slope force, torque per wheel, the three slope limits | 1 |
| `roverlab/odometry.py` | Ticks to meters, one dead reckoning step, the odometer | 2 |
| `roverlab/sim.py` | The simulated rover and its world: obstacles, sand, slopes, faults | 2, A, 3, 4 |
| `roverlab/sequence.py` | Parse, validate, pack and unpack a command sequence | A |
| `roverlab/executive.py` | Runs a sequence: drive, turn, waypoint with avoidance, scan, events | A, 4 |
| `roverlab/fault.py` | Nine monitors, persistence, two responses | 4 |
| `roverlab/telemetry.py` | The downlink, packed to a byte budget in priority order | 3 |
| `roverlab/link.py` | Frames with checksums, and four channels: loopback, delayed, TCP, Meshtastic | 3 |
| `roverlab/budget.py` | Light time, link time, cycle time, energy per sol | 3 |
| `roverlab/station.py` | The rover node and the ground station around any channel | 3, B |
| `roverlab/groundplan.py` | A route around known hazards. Adapted from Module 10's `GridAStar` | B |
| `roverlab/hardware.py` | The real rover on a Raspberry Pi. Untested | 1, 2 |
| `learner_exercises.py` | Four functions for you to write | 1, 2, 3, 4 |

## Tools

| Tool | Does | Session |
| --- | --- | --- |
| `tools/mobility.py` | Speed and slope numbers for your mass, wheel and motor | 1 |
| `tools/checkout.py` | On the Pi: motors, timed drive, encoders, sonar, IMU, wheel speed, motor power, one at a time | 1, 2, 3 |
| `tools/square.py` | A square drive in the simulator or on the rover, with the closing error | 2 |
| `tools/run_sequence.py` | Validate, simulate, and with `--rover` run a sequence file | A |
| `tools/plant_fault.py` | Hide one fault in the simulator, show only the downlink | A |
| `tools/lighttime.py` | Light time table, and the time one cycle takes | 3 |
| `tools/sol_budget.py` | Energy per sol and sols per charge from your measured power | 3 |
| `tools/ground.py` | One planning cycle: validate, simulate, uplink through the delayed link, save the downlink | 3, 4, B |
| `tools/rover_main.py` | On the rover: wait for an uplink, run it, send one downlink | 3, 4, B |
| `tools/plan_route.py` | GOTO commands around the hazards the rover has reported | B |
| `tools/sol_report.py` | The mission table: commands, positions, bytes, faults, final error | B |

## The hardware interface

The executive talks to a rover through five methods. `SimRover` and `PiRover` both have them, and nothing else is shared.

| Method | Returns |
| --- | --- |
| `now()` | seconds |
| `set_motors(left, right)` | nothing. Each command is -1 to 1 |
| `read_ticks()` | `(left, right)` running totals. No direction: the encoder cannot tell |
| `read_sensors()` | dict with `range_m` (or None), `gyro_dps`, `tilt_deg`, `battery_v`, `motor_current_a` |
| `advance(dt)` | nothing. The simulator steps its world. The real rover sleeps |

## Sample data

`data/*.seq` are sequences used by the lessons. `unit_slip.seq` and `unit_slip_2.seq` are wrong on purpose. `data/course_*.json` are simulator worlds: a rock, a patch of sand where wheels spin, a slope steep enough to trip the tilt monitor. All of it is made up.
