# Lesson 2: Simulation: flying complete missions in software first

**Goal.** The whole survey mission flies in ArduPilot SITL on your laptop, from takeoff to landing, with the payload logger recording simulated photo positions.

**Serves.** MR-3 (height), MR-4 (coverage), MR-5 (overlap), MR-6 (position stamp), MR-7 (flight time). Design rule 3: simulate before you fly.

**You need**

- Laptop: Linux, or Windows with WSL2, or macOS. About 5 GB of free disk
- Ground station (Mission Planner or QGroundControl)
- Python 3 with `pymavlink` and `pytest`
- The Module 2 payload logger code
- Pencil and paper for the grid arithmetic

No battery, no props and no aircraft in this lesson. It is all on the laptop, so there is no safety block. The 60 minutes of hands-on time is the simulated flying in parts 3, 4 and 5.

The install steps, commands, ports and parameter names here were checked against ardupilot.org and the Copter 4.7.3 and MAVProxy source on 2026-12-06. Nobody has yet run this module's scripts against real SITL. You are the first, and build task step 1 tells you what a failure looks like.

## 1. On the job (3 min)

A survey crew drives two hours to a marsh with a mission planned the night before on a map. On site the aircraft climbs, flies four of nine lines, and turns for home on low battery. Nobody had added up the line lengths. A simulator would have shown the same thing in ten minutes at a desk, and the crew would have arrived with two shorter missions and two charged packs.

## 2. Concept (12 min)

**SITL** means software in the loop. The real ArduPilot flight code is compiled for your laptop instead of the Pixhawk. A physics model stands in for the airframe, and simulated sensors feed the code the readings a real aircraft would produce. The flight code cannot tell the difference. Modes, mission logic, failsafes and parameters behave as they will on the aircraft.

What SITL does not know: your real motors, your real battery sag, your real compass interference, your real wind. It tells you whether the logic is right. It does not tell you whether the airframe is.

![SITL architecture](diagrams/l2-sitl-architecture.svg)

SITL offers its serial ports as network ports. **MAVLink**, the message format you met in Module 2, runs over them unchanged. So the same Python that will talk to the Pixhawk over W3 can talk to SITL over TCP. A **ground station** connects the same way.

A **mission** is a numbered list of commands stored in the autopilot: take off to a height, fly to a waypoint (a latitude, longitude and height), change speed, return to launch. In Auto mode the autopilot works down the list.

A **survey grid** is a mission whose waypoints are the ends of parallel lines, flown back and forth like mowing a lawn. Two numbers fix the grid:

- **Line spacing** is how far apart the lines are. Neighboring photo strips must share 65% of their width (MR-5 side overlap) so the stitching software can match them. So spacing = footprint across the line x (1 - 0.65).
- **Photo interval** is how far the aircraft flies between photos. Photos must share 75% along the line (MR-5). So interval = footprint along the line x (1 - 0.75).

The footprint is the patch of ground one photo covers: about 82 m x 46 m from 60 m (AIRCRAFT.md). Module 2 mounted the camera with the 82 m side across the flight line. The grid math in this module uses 81 m, rounded down, so side overlap never falls under 65%. That choice of mounting matters. Turned the other way the spacing would be 16 m instead of 28 m and the mission would take nearly twice as long.

Missions are saved in a plain text format, headed `QGC WPL 110`, one tab-separated row per command. Both ground stations and ArduPilot's tools read it. You will write one from Python.

**Picture it.** Think of a driving simulator at a driving school. The driver is real and so are the wheel and pedals, but the road is a screen and the bumps are a moving seat. The driver is the real ArduPilot flight code, the screen and seat are the physics model and simulated sensors, and the cable from the wheel is MAVLink over a network port in place of W3. What the driver does at a red light is tested for real, and what the tires do on ice is not, just as SITL proves the mission logic and failsafes and knows nothing about your motors, battery sag, compass or wind. Where the picture breaks: a person knows it is a simulator and may drive differently on the road, while the flight code cannot tell the difference and runs exactly the same.

## 3. Bench demo (20 min)

### Stage 1: install SITL and make one flight

Install by the path ArduPilot documents for your system. The commands below are what those pages gave on 2026-12-06.

**Linux (Ubuntu), and Windows after installing WSL2 with Ubuntu:**

```
sudo apt-get update
sudo apt-get install git
git clone --recurse-submodules https://github.com/ArduPilot/ardupilot.git
cd ardupilot
Tools/environment_install/install-prereqs-ubuntu.sh -y
. ~/.profile
```

Log out and back in so the path change sticks. The script does not support Ubuntu releases that are past standard support. On Windows, first follow ArduPilot's WSL page for your Windows version (links in Sources). It tells you how to install WSL2 and Ubuntu. Clone inside the WSL file system, not under `/mnt/c`, or the build is very slow.

**macOS:** run `xcode-select --install` first. On an Apple Silicon Mac install Homebrew before the next step. Clone the same way, then run `Tools/environment_install/install-prereqs-mac.sh -y` from the `ardupilot` folder, not with sudo, and reopen the terminal. ArduPilot's page says the script works on an Intel Mac only if Homebrew is already installed.

Check out the same stable Copter release as the firmware on your Pixhawk, so parameter names match. The tag names are listed by `git tag -l "Copter-*"`. For Copter 4.7.3 that is `git checkout Copter-4.7.3`. After `git checkout` of a tag, run `git submodule update --init --recursive`.

Start the simulator:

```
sim_vehicle.py -v copter --console --map -w
```

The first run compiles the code and takes several minutes. `-w` wipes parameters to defaults. A console and a map open, and you get a MAVProxy prompt (MAVProxy is ArduPilot's command line ground station). SITL's defaults are not your aircraft's: its frame is a quad in plus layout and its simulated pack is 12.6 V (3 cells).

![First simulated flight](diagrams/l2-first-sim-flight.svg)

At the prompt, wait for the console to show the position estimate is ready, then type, one line at a time:

```
mode guided
arm throttle
takeoff 10
mode rtl
```

Before you type `mode rtl`, write down what you expect the height to do on the way home. Then watch.

### Stage 2: the grid arithmetic by hand

![Grid math](diagrams/l2-grid-math.svg)

On paper, for a 6 hectare rectangle 300 m long and 200 m wide at 60 m (twice the 3 hectares MR-4 allows in one flight, to show why the limit is there):

1. Line spacing: 81 x (1 - 0.65) = ?
2. Number of gaps across 200 m, rounded up, and so the number of lines.
3. Total length of the lines plus the short crossovers between them.
4. Time at 5 m/s, in minutes.

Now run the script and compare:

```
cd module-4-flight-control-autonomy/code
python3 survey_grid.py --home -35.363261 149.165230 --corner -35.362361 149.165230 \
    --heading 0 --length 300 --width 200 -o missions/my_6ha.waypoints
```

The coordinates are SITL's default start location (confirmed in the SITL source). Open [code/survey_grid.py](code/survey_grid.py) and find `line_spacing`, `line_count` and `grid_points`. The whole grid is about 30 lines of arithmetic.

### Stage 3: the same grid from the ground station's survey tool

![The 6 hectare grid](diagrams/l2-survey-grid-6ha.svg)

Connect your ground station to SITL (UDP port 14550. Under WSL2, `sim_vehicle.py` sends this output to the Windows side, so a ground station on Windows hears it). In Mission Planner: Plan screen, right-click, Draw Polygon, add the four corners, then right-click, Auto WP, Survey (Grid). In QGroundControl: Plan view, Pattern, Survey. Enter the camera (4608 x 2592 pixels, 4.74 mm lens, 1.4 micrometer pixels, or sensor size 6.45 mm x 3.63 mm), height 60 m, 75% front and 65% side overlap, and set the camera's long side across the lines.

Compare the tool's line spacing and line count with yours. If they differ, find out why before going on. Different tools place the first line at the edge or half a spacing in.

## 4. Build task (35 min)

Fly the survey in simulation with the payload attached.

1. **Fly the 6 hectare mission.** With SITL running:

   ```
   python3 -m sitl_helpers.fly_mission --connect tcp:127.0.0.1:5762 \
       missions/sitl_survey_6ha.waypoints --log run-6ha.csv
   ```

   The script uploads the mission, arms in Guided, switches to Auto and starts. Watch the map. Write down the flight time it prints. SITL runs in real time, so this takes as long as the flight.

   This is the first time this script meets real ArduPilot. It was tested only against the stand-in in `code/sitl_helpers/fake_autopilot.py`, which arms at once, accepts every mode and streams every message unasked. Real ArduPilot does none of those. If a script fails, find the line it prints in this table:

   | Script says or does | What it means on real ArduPilot | Fix |
   | --- | --- | --- |
   | `no heartbeat` | Nothing answered on that port. A SITL TCP port serves one client at a time | Check SITL is running. Stop any other script on the same port |
   | `mission upload was not accepted` | ArduPilot refused or timed out on an item | Run it again. If it repeats, load the file in the ground station and read the console message |
   | `could not enter GUIDED` | No position estimate yet. Guided needs one | Wait until `mode guided` works at the MAVProxy prompt, then rerun. About half a minute after start |
   | `would not arm. Last messages: ...` | A pre-arm check failed. The message names it | Fix what the message names. Most likely a battery level set above the simulated 12.6 V, or still no position |
   | `could not enter AUTO` | No mission stored, or the aircraft disarmed itself while waiting on the ground | Rerun from a fresh SITL. Read the console message |
   | `MAV_CMD_MISSION_START was refused` | Auto could not start | Read the console message. Type `mode auto` then `long MAV_CMD_MISSION_START 0 0 0 0 0 0 0` by hand to see ArduPilot's answer |
   | Flies, but prints `highest 0 m` and no `mission_item` lines | Position messages are not arriving. Copter sends only heartbeats until rates are requested | Check `link.request_streams()` is still called in `fly_mission.py` |
   | `position_logger` writes 0 rows | Same cause, or the aircraft never passed `--min-height` in Auto | Same check. Then check the height in the console |
   | `inject_failure` (Build Session A): `no heartbeat` | It listens on a MAVProxy output that does not exist yet | Type `output add 127.0.0.1:14551` at the MAVProxy prompt |
   | `inject_failure`: `none of [...] exist` | That `SIM_` name is not in your build | `param show SIM_*`, add the name to `CANDIDATES` |
   | `detector.companion` (Lesson 4) never pauses | Channel 8 is low, or it stood down | `rc 8 2000` before takeoff. Read `events.csv` for STAND DOWN |

   Write every failure and its fix in [TO-VERIFY.md](TO-VERIFY.md) under "Still unverified". When a script and SITL disagree, SITL is right.

2. **Compare with MR-7.** MR-7 allows 12 minutes. The flight lines alone are 2,700 m, which is 9 minutes at 5 m/s before any climb, transit, turn or landing. Your SITL time will be over the limit. This is why MR-4 is set at 3 hectares per flight: a 6 hectare box, MR-5, MR-7 and the 5 m/s survey speed do not all fit in one flight. You do not get to relax a requirement on your own. Record the 6 hectare time in `build-record/mission/` as the evidence, and plan a 6 hectare site as **two flights of 3 hectares each**. The speed option (faster flight, shorter photo interval) needs Module 2's measured camera cycle time and Module 3's measured endurance, and goes to the Module 5 requirements review.

3. **Fly the 3 hectare mission** (`missions/sitl_survey_3ha.waypoints`) and record its time.

4. **Attach the payload logger.** SITL's SERIAL2 on TCP port 5763 plays the part of TELEM2. Only one program can use port 5763 at a time. Start a fresh SITL, then in a second terminal:

   ```
   cd module-2-sensing-payloads/code/payload_logger
   python3 -m payload_logger --source mavlink --device tcp:127.0.0.1:5763 \
       --camera fake --min-height 50 --out ./sitl-survey
   ```

   Then fly the 3 hectare mission again. If your Module 2 logger is not ready, use the stand-in: `python3 -m sitl_helpers.position_logger --connect tcp:127.0.0.1:5763 --out sim_photos.csv`.

5. **Check the log.** Open `photos.csv`. Count the rows. Check the height column and the distance between consecutive rows.

6. **Fix the estimate.** In `survey_grid.py`, `estimate_flight_time_s` has a `TODO(learner)`: replace the guessed climb, descent and turn numbers with what you just measured.

7. Save the two mission files and the run logs in `build-record/mission/`.

**Definition of done**

- The 3 hectare mission completes in SITL: takeoff, every line, return to launch, landed and disarmed, with no pilot input.
- Its SITL flight time is written down and is **under 12 minutes**. The 6 hectare time is written down beside it.
- `photos.csv` has one row per simulated photo with height **60 m plus or minus 2 m** and consecutive rows **11 to 13 m** apart along the lines.
- The script's time estimate is within **10%** of the SITL time after your fix.

## 5. Predict and explain (10 min)

Before step 4, write down how many rows `photos.csv` will have for the 3 hectare mission. Work it from the line lengths and the photo interval, and decide whether the crossovers and the transit from home will add rows. Then count.

Explain aloud what is real and what is simulated in the run you just did, and what the 6 hectare result means for the survey plan. Use [tutor/lesson-2.md](tutor/lesson-2.md).

## 6. Industry note (5 min)

Flight software teams test in layers. Software in the loop runs the flight code against a model on a desktop. Hardware in the loop runs it on the real flight computer with simulated sensors wired in, which also catches timing and interface faults. Both come before any flight, and NASA's software engineering requirements (NPR 7150.2) call for testing against simulations that are themselves checked. The common weak point is that the simulation is trusted more than it has earned: nobody compares it with flight data afterwards.

One improvement: after each real flight, replay the same mission in SITL and compare time, battery used and track. Write the differences down. A simulator you have calibrated against your own aircraft is worth far more than a default one. You start this in Module 5.

## 7. Log entry (5 min)

One line in [BUILD_LOG.md](../BUILD_LOG.md): what would not install or connect, and what fixed it. One photo: a screenshot of the SITL map with the flown grid. Fill in the [PROGRESS.md](../PROGRESS.md) row with the two flight times.

### Sources

- [ArduPilot: Setting up the build environment (Linux/Ubuntu)](https://ardupilot.org/dev/docs/building-setup-linux.html)
- [ArduPilot: Setting up the build environment on Windows 11 using WSL](https://ardupilot.org/dev/docs/building-setup-windows11.html) and [Windows 10](https://ardupilot.org/dev/docs/building-setup-windows10_new.html)
- [ArduPilot: Setting up the build environment (MacOSX)](https://ardupilot.org/dev/docs/building-setup-mac.html)
- [ArduPilot: Setting up SITL on Linux](https://ardupilot.org/dev/docs/setting-up-sitl-on-linux.html)
- [ArduPilot: Using SITL](https://ardupilot.org/dev/docs/using-sitl-for-ardupilot-testing.html), [SITL simulator overview](https://ardupilot.org/dev/docs/sitl-simulator-software-in-the-loop.html) and [SITL serial mapping](https://ardupilot.org/dev/docs/sitl-serial-mapping.html) (ports 5760, 5762, 5763 and 14550)
- [ArduPilot: Requesting data from the autopilot](https://ardupilot.org/dev/docs/mavlink-requesting-data.html) (message rates must be requested)
- [MAVProxy source](https://github.com/ArduPilot/MAVProxy/tree/master/MAVProxy) (the `mode`, `arm throttle`, `takeoff`, `rc`, `param`, `output` and `set heartbeat` commands)
- [ArduPilot: Copter SITL/MAVProxy tutorial](https://ardupilot.org/dev/docs/copter-sitl-mavproxy-tutorial.html)
- [ArduPilot: Auto mode](https://ardupilot.org/copter/docs/auto-mode.html)
- [MAVLink: File formats](https://mavlink.io/en/file_formats/) (the QGC WPL 110 text format)
- [MAVLink: Mission protocol](https://mavlink.io/en/services/mission.html)
- [ArduPilot: Mission Planner flight plan screen](https://ardupilot.org/planner/docs/mission-planner-flight-plan.html)
- [QGroundControl: Survey pattern](https://docs.qgroundcontrol.com/master/en/qgc-user-guide/plan_view/pattern_survey.html)
- [NASA NPR 7150.2, Software Engineering Requirements](https://nodis3.gsfc.nasa.gov/displayDir.cfm?t=NPR&c=7150&s=2D)

The ardupilot.org and mavlink.io pages above were opened and read on 2026-12-06, together with the Copter 4.7.3 and MAVProxy source on GitHub. The QGroundControl and NASA pages were not reachable. What was confirmed and corrected is in [TO-VERIFY.md](TO-VERIFY.md).
