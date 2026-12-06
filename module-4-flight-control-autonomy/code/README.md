# Module 4 code

Python 3. Needs `pymavlink`, `numpy`, `Pillow` and `pytest`:

```
pip install pymavlink numpy Pillow pytest
```

Run everything from this `code/` folder.

## How this code was tested. Read this first

**It was not run against ArduPilot SITL.** No simulator was built or run while this module was written or checked. The MAVLink scripts were tested against `sitl_helpers/fake_autopilot.py`, a small stand-in written for this course that answers the same MAVLink messages (heartbeat, parameters, mission upload, mode change, arm, mission start) and moves a point along the mission.

What that proves: the scripts encode and decode MAVLink correctly with the real `pymavlink` library, the mission upload handshake is right, and the pause logic drives a mode-change interface end to end.

What it does not prove: that the scripts work against ArduPilot. On 2026-12-06 the scripts were compared line by line with the ArduPilot Copter 4.7.3 source and the MAVLink definitions. That reading confirmed the message fields, the command numbers, the `SIM_` parameter names, that `MAV_CMD_MISSION_START` is accepted in Auto on the ground when the first item is a takeoff, and that Brake then Auto resumes at the same waypoint. It also found four places where real ArduPilot differs from the fake, and the scripts were changed for each: ArduPilot sends no telemetry until asked (`Link.request_streams`), it refuses Guided until it has a position estimate (`fly_mission.py` retries), SITL takes one client per TCP port (`inject_failure.py` now connects through MAVProxy), and the speed after a pause comes from `WP_SPD`. Reading is not running. Arming delays, pre-arm messages and failsafe timing are unproven until you run them in SITL in Lesson 2, and Lesson 2 has a table of what each script's failure looks like. Where SITL disagrees with these scripts, SITL is right. Fix the script and note it in [../TO-VERIFY.md](../TO-VERIFY.md).

The fake's failsafe rules and status texts (all prefixed `FAKE:`) are its own. Never copy them onto a test card.

## Run the tests

```
python3 -m pytest -q
```

About two minutes, because the end-to-end tests fly short missions on the fake.

| Test file | What it covers |
| --- | --- |
| `test_survey_grid.py` | Spacing and line count arithmetic, grid geometry, MR-3 height limits, the file format, and that pymavlink's own mission reader (`mavwp.MAVWPLoader`) loads the output |
| `sitl_helpers/test_sitl_helpers.py` | Connect, parameters, mission upload, arm and start, flight to landing, each failure injection, the position logger. Against the fake |
| `detector/test_tarp_detector.py` | The detector on synthetic images, including a known false positive kept on purpose |
| `detector/test_state_machine.py` | Every path of the pause, burst, resume logic and the safety monitor. No I/O |
| `detector/test_companion.py` | The whole companion loop against the fake: pause at the same height, pilot override, enable switch |
| `fault_hunt/test_plant_fault.py` | Exactly one parameter changes, only parameters present in your file are used |

## survey_grid.py

Writes a lawnmower survey mission as a `QGC WPL 110` text file.

```
python3 survey_grid.py --home LAT LON --corner LAT LON --heading 0 \
    --length 300 --width 200 -o missions/survey.waypoints
```

`--corner` is where the first line starts. `--heading` is the direction of the first line in degrees true. `--width` extends to the right of that heading. Defaults are the AIRCRAFT.md numbers: 60 m, 81 m footprint across (about 82 m in AIRCRAFT.md, rounded down), 65% side overlap, 5 m/s. Heights outside 50 to 120 m are refused (MR-3) unless you lower `--min-height`, which is for the tarp test field only.

File format: one header line, then one tab-separated row per mission item: `index current frame command p1 p2 p3 p4 lat lon alt autocontinue`. Row 0 is home. Reference: [MAVLink file formats](https://mavlink.io/en/file_formats/). The field list on that page puts latitude before longitude, and this script does the same. The example row on the same page has a longitude-sized number first, so do not copy the example. pymavlink's reader takes latitude first (its `x` is latitude), and the test checks that.

The file carries a `MAV_CMD_DO_CHANGE_SPEED` item, but Copter forgets that speed when it leaves Auto. After a Brake pause it flies at `WP_SPD` (default 10 m/s). Set `WP_SPD` to the survey speed, as Lesson 4 says.

`TODO(learner)` in `estimate_flight_time_s`: replace the guessed climb, descent and turn numbers with your SITL measurements. Done: the estimate is within 10% of the SITL flight time.

`missions/` holds three ready files at SITL's default start location: `sitl_survey_6ha.waypoints`, `sitl_survey_3ha.waypoints` and `sitl_tarp_test_15m.waypoints`.

## sitl_helpers/

| File | Use |
| --- | --- |
| `link.py` | One small MAVLink client: heartbeat, parameters, mode, arm, mission upload, telemetry requests. It sends a heartbeat as system 255, which ArduPilot counts as a ground station |
| `mission_file.py` | Reads a QGC WPL 110 file |
| `fly_mission.py` | Upload, arm in Guided, switch to Auto, start, watch to landing, write an event CSV |
| `inject_failure.py` | `rc_loss`, `low_battery`, `wind`, `gps_glitch`, `gps_loss`, `clear`, by setting SITL's `SIM_` parameters. The names were checked against the 4.7.3 source. It still tries older names second |
| `position_logger.py` | Stand-in for the Module 2 payload logger: one CSV row per simulated photo |
| `fake_autopilot.py` | The test stand-in described above. Not ArduPilot |

With SITL running (`sim_vehicle.py -v copter --console --map -w`):

```
python3 -m sitl_helpers.fly_mission --connect tcp:127.0.0.1:5762 missions/sitl_survey_3ha.waypoints
```

Then, to inject a failure while that mission flies, type `output add 127.0.0.1:14551` at the MAVProxy prompt once and run:

```
python3 -m sitl_helpers.inject_failure rc_loss
```

Ports: MAVProxy holds TCP 5760. TCP 5762 and 5763 are SITL's SERIAL1 and SERIAL2. Each TCP port takes one client at a time. A second program that connects to a busy port gets no heartbeat. So `fly_mission.py` uses 5762, anything that stands in for the Pi uses 5763, and `inject_failure.py` goes through MAVProxy's extra UDP output on 14551 (its default is `udpin:127.0.0.1:14551`).

### The Module 2 payload logger

The real logger lives at `../../module-2-sensing-payloads/code/payload_logger/` and takes a pymavlink address, so it connects to SITL directly:

```
cd ../../module-2-sensing-payloads/code/payload_logger
python3 -m payload_logger --source mavlink --device tcp:127.0.0.1:5763 --camera fake \
    --min-height 50 --out ./sitl-survey
```

That logger was still being written when this module was finished, so this command line was read from its argument parser and not run. The two modules share only a file contract: `photos.csv` with the columns `time_utc`, `lat`, `lon`, `alt_m`, `filename`. `position_logger.py` writes those same five columns.

## detector/

| File | Use |
| --- | --- |
| `make_synthetic_images.py` | Draws the nine test images in `samples/`. Fixed seeds |
| `tarp_detector.py` | Color threshold, blobs, size filter from ground sample distance |
| `state_machine.py` | Pause, burst, resume logic and the safety monitor. No MAVLink, no camera |
| `companion.py` | The glue: photos in, MAVLink out, event log |

```
python3 -m detector.tarp_detector detector/samples/*.jpg --height 60
python3 -m detector.companion --connect tcp:127.0.0.1:5763 --sim-tarp LAT LON --events events.csv
```

Honest limits of the detector: it reports anything brown, compact and between 2 and 7 square meters. `samples/hard_brown_mound_tarp_sized.jpg` is such a thing and a test asserts the detector reports it, so the weakness stays visible. It misses a tarp in shadow or glare, and it is wrong whenever the logged height is wrong. The synthetic images are drawings. They exercise the code and say nothing about real photos.

One `TODO(learner)` item, and one hand-off that is already built:

1. `tarp_detector.py`, `Thresholds`: tune on 20 photos of your tarp and 20 of empty ground. Done: found in at least 18 of 20, false candidates counted and explained.
2. `companion.py`, `LoggerFrames`: the Module 2 logger owns the camera, so a burst is a request file (`burst_request.json`) that the logger serves. The logger takes the photos, marks their rows in the `burst_event` column and deletes the file. `test_companion.py` runs the two against each other. `LoggerFrames` skips burst rows, so the detector never pauses on its own burst photos.

## deploy/

`mavlink-share.service` runs MAVProxy on the Pi as a MAVLink router. Only one program can open `/dev/serial0`, so from Lesson 4 on the router owns it and gives the payload logger UDP port 14551 and the detector UDP port 14552. The install steps are at the top of the file.

The service starts MAVProxy with `--source-system=250`. Do not remove that option. MAVProxy sends a heartbeat once a second, by default as system 255. ArduPilot's ground station failsafe counts any heartbeat from system `MAV_GCS_SYSID` (default 255), so a router on 255 would keep that failsafe from ever triggering when the laptop link drops. With 250 the router's heartbeat does not count. Lesson 4 has a props-off ground test that proves it on your aircraft. Sources: [GCS.cpp](https://github.com/ArduPilot/ardupilot/blob/Copter-4.7.3/libraries/GCS_MAVLink/GCS.cpp) and [GCS_Common.cpp](https://github.com/ArduPilot/ardupilot/blob/Copter-4.7.3/libraries/GCS_MAVLink/GCS_Common.cpp), read 2026-12-06.

What was tested: on a laptop, with the fake autopilot in place of the Pixhawk, MAVProxy 1.8.75 fed the logger and the detector at the same time, a burst request was served, and a mode command sent on port 14552 reached the autopilot, and with `--source-system=250` the router's heartbeat left as system 250. What was not tested: the service file itself, MAVProxy on a Pi, and the real serial port. Your props-off bench run in Lesson 4 is that test.

What the companion may command: `set mode BRAKE` and `set mode AUTO`. Nothing else. It stands down for the rest of the flight if the pilot changes mode, if the enable switch on RC channel 8 is below 1800 microseconds, or if the autopilot's heartbeat stops.

## fault_hunt/

```
python3 -m fault_hunt.plant_fault good.param --out fault.param     # plant one, answer hidden
python3 -m fault_hunt.plant_fault --diff good.param suspect.param  # compare two files
python3 -m fault_hunt.plant_fault --reveal fault.param.answer      # show the answer
```

Props off. Reload `good.param` and get a diff of 0 before any flight.
