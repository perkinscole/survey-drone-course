# To verify: Module 4

First written 2026-12-06 from search results and memory. Checked the same day against the source pages, which were downloaded and read in full: ardupilot.org, mavlink.io, faa.gov, docs.holybro.com, and the ArduPilot (tag `Copter-4.7.3`) and MAVProxy source on GitHub. The stable Copter release that day was **4.7.3**.

No simulator was run for this check. Everything below marked "source" was read in the code, not seen happening. Your Lesson 2 SITL session is the first real run.

Write your firmware version here: `Copter ______`. If it is not 4.7.x, open the parameter list for your version and check every name in Lessons 1 and 3 again.

Short names for the pages cited most:

- **PARAMS**: [Copter 4.7.3 parameter list](https://ardupilot.org/copter/docs/parameters-Copter-stable-V4.7.3.html)
- **SRC**: `https://github.com/ArduPilot/ardupilot/blob/Copter-4.7.3/` followed by the path given
- **6C**: [ArduPilot Pixhawk 6C page](https://ardupilot.org/copter/docs/common-holybro-pixhawk6C.html)

## Still unverified

- [ ] **ArduPilot SITL was never run.** All MAVLink code was tested against `code/sitl_helpers/fake_autopilot.py` only. Reason: running a simulator was not permitted in the checking session. Safe step: Lesson 2 build task step 1 has a table of what failure of each script looks like and the likely fix. Do not fly the real aircraft on any behavior you have not seen in SITL yourself.
- [ ] **The ground station failsafe test in Lesson 4 step 7 was never run.** The reasoning comes from source. Safe step: do that props-off test and time it. If the aircraft does not react when you cut the laptop link, the failsafe is not protecting you. Do not fly with the Pi connected until it does.
- [ ] **The Module 2 payload logger was not run against SITL.** Reason: same as above. Safe step: run it in Lesson 2 and check that `photos.csv` gets rows.
- [ ] **`code/deploy/mavlink-share.service` was never run on a Pi.** Its MAVProxy options were read in the MAVProxy source and run on a laptop with MAVProxy 1.8.75 against the fake. Safe step: run `mavproxy.py --help` on the Pi, check the path to `mavproxy.py` in your virtual environment, and do the Lesson 4 bench run with props off.
- [ ] **The Pi 4's load** with MAVProxy, the logger and the detector running was not measured. Safe step: watch `top` during the props-off run and check the photo interval holds.
- [ ] **Which firmware your Pixhawk 6C ships with.** Not found on the Holybro pages read for this module. The Module 1 check read on Holybro's X500 V2 kit page that the autopilot comes with PX4, and AIRCRAFT.md now says so. What is on your own board is still unread until you connect it. Safe step: Module 2 Lesson 1 and Lesson 1 here have you flash ArduPilot Copter whatever is on it, then read the version off the ground station screen.
- [ ] **Your ESCs.** Holybro's X500 V2 page lists "BLHeli S ESC 20A". Kits change. Safe step: Lesson 1 has you read the label on your ESCs before calibrating.
- [ ] **ExpressLRS's own ArduPilot setup page** (expresslrs.org) could not be reached. The CRSF settings were confirmed on ArduPilot's pages instead. Safe step: in Lesson 1 you see the RC bars move in the ground station before going on.
- [ ] **QGroundControl survey pattern page** (docs.qgroundcontrol.com) could not be reached. It is linked as further reading only.
- [ ] **ASTM F3269-21, SAE EIA-649, SAE ARP4761, NASA NPR 7150.2**: titles and scope not confirmed, sites not reachable. They appear in industry notes only. Do not quote them elsewhere until you have opened each one.
- [ ] **eCFR page addresses.** The text of 14 CFR 107.51(b) and 43.13 was read through the eCFR data service (issue date 2026-11-23). The human-readable page addresses in the lessons could not be opened from the checking machine. Safe step: click each link once.

## Corrected

Each of these was wrong or missing in the first version. Read 2026-12-06.

| What | Was | Now | Source |
| --- | --- | --- | --- |
| Return height parameter (L3) | `RTL_ALT`, centimeters, "find the current name" | `RTL_ALT_M` = 60, in meters, on 4.7. `RTL_ALT` = 6000 in cm before 4.7 | PARAMS, [parameter name changes](https://ardupilot.org/copter/docs/common-param-name-changes.html) |
| Parameter list link (L1, L3, L4, README) | `parameters.html`, which is the development (4.8) list | The versioned 4.7.3 list | PARAMS |
| ESC semi-automatic calibration (L1) | Set `ESC_CALIBRATION` 3, power cycle | Set 3, disconnect battery and USB, connect battery, press the safety switch until solid red, wait for the tones, disconnect, power up normally | [ESC calibration](https://ardupilot.org/copter/docs/esc-calibration.html) |
| TELEM3 pins 4 and 5 (W8 diagram, L1) | Not stated | Not connected. Leave empty. On some units they carry I2C | [Holybro Pixhawk 6C ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| ELRS baud setting (L1) | Not stated | `RC_OPTIONS` bit 13 for ELRS at 420 kbaud | [Crossfire and ELRS](https://ardupilot.org/copter/docs/common-tbs-rc.html), PARAMS |
| Compass calibration (L1) | "Turn through all directions" | Six sides, GPS fix, reboot after | [Compass calibration](https://ardupilot.org/copter/docs/common-compass-calibration-in-mission-planner.html) |
| MAVProxy router heartbeat (service file, L3, L4) | Router ran as system 255. Open question | Router runs with `--source-system=250`. ArduPilot counts any heartbeat from system `MAV_GCS_SYSID` (default 255) as the ground station, whatever its type. On 255 the router would stop the ground station failsafe from ever triggering | SRC `libraries/GCS_MAVLink/GCS_Common.cpp` (`handle_heartbeat`), SRC `libraries/GCS_MAVLink/GCS.cpp` (`sysid_is_gcs`), [MAVProxy source](https://github.com/ArduPilot/MAVProxy/tree/master/MAVProxy) |
| Ground station failsafe test in SITL (L3) | `set heartbeat 0`, stop `fly_mission.py` | Stop `fly_mission.py`, close any ground station, then `set heartbeat 0`. All of them send as system 255. The failsafe is also off until a ground station has been seen once | same, and [GCS failsafe](https://ardupilot.org/copter/docs/gcs-failsafe.html) |
| `inject_failure.py` connection (L2, L3, session A) | `tcp:127.0.0.1:5762` while `fly_mission.py` used the same port | `output add 127.0.0.1:14551` in MAVProxy, script listens on `udpin:127.0.0.1:14551`. A SITL TCP port takes one client | SRC `libraries/AP_HAL_SITL/UARTDriver.cpp` |
| Telemetry in the scripts | Assumed ArduPilot streams position and status unasked | Scripts request each message with `MAV_CMD_SET_MESSAGE_INTERVAL`. Copter's default stream rates are 0 | SRC `ArduCopter/Parameters.cpp`, `libraries/GCS_MAVLink/GCS_MAVLink_Parameters.cpp`, [Requesting data](https://ardupilot.org/dev/docs/mavlink-requesting-data.html) |
| Entering Guided (`fly_mission.py`) | One attempt | Retries until the timeout. Guided is refused until there is a position estimate | SRC `ArduCopter/mode.cpp`, `ArduCopter/mode_guided.cpp` |
| Battery failsafe in SITL (L3, session A) | Thresholds 14.4 V and 14.0 V on SITL's default battery | `param set SIM_BATT_VOLTAGE 16.8` first. SITL's default is 12.6 V, which is already below both | SRC `libraries/SITL/SITL.cpp` |
| Speed after a pause (L3, L4, session A) | Assumed the mission's 5 m/s carried on | `WP_SPD` = 5. On re-entering Auto, Copter flies at `WP_SPD` (default 10 m/s). The earlier `DO_CHANGE_SPEED` is not run again | SRC `ArduCopter/mode_auto.cpp`, `libraries/AC_WPNav/AC_WPNav.cpp`, PARAMS |
| Motor voltage scaling (L3) | Missing | `MOT_BAT_VOLT_MAX` 16.8, `MOT_BAT_VOLT_MIN` 13.2 for 4S | [Setting up for tuning](https://ardupilot.org/copter/docs/setting-up-for-tuning.html) |
| macOS install (L2) | Run `install-prereqs-mac.sh` | `xcode-select --install`, Homebrew, then `install-prereqs-mac.sh -y` | [macOS setup](https://ardupilot.org/dev/docs/building-setup-mac.html) |
| WSL (L2) | Not stated | Clone inside the WSL file system, not under `/mnt/c` | [Windows 11 WSL setup](https://ardupilot.org/dev/docs/building-setup-windows11.html) |
| `MAV_CMD_DO_PAUSE_CONTINUE` | "Copter does not support it" | Copter 4.7.3 does handle it in Auto. Still not used here: the Brake and Auto design is what the tests cover | SRC `ArduCopter/GCS_MAVLink_Copter.cpp` |
| Recreational exception (module README) | Own summary | FAA's wording quoted. Flying for a non-profit as a volunteer is FAA's own example of non-recreational. Education counts only for qualifying educational organizations | [Recreational flyers](https://www.faa.gov/uas/recreational_flyers), [Educational users](https://www.faa.gov/uas/educational_users), [AC 91-57D](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_91-57D.pdf) |
| FAA flight testing handbook | "AC 90-89" | AC 90-89C, dated 2/14/23 | faa.gov advisory circular PDF |

## Confirmed

All read 2026-12-06.

| Used in | Fact | Source |
| --- | --- | --- |
| L1 | `FRAME_CLASS` 1 = Quad, `FRAME_TYPE` 1 = X | PARAMS, [Frame class and type](https://ardupilot.org/copter/docs/frame-type-configuration.html) |
| L1 | Quad X motor order: 1 front right CCW, 2 rear left CCW, 3 front left CW, 4 rear right CW. Motor test A to D goes clockwise from front right | [Connect ESCs and motors](https://ardupilot.org/copter/docs/connect-escs-and-motors.html), SRC `libraries/AP_Motors/AP_MotorsMatrix.cpp` |
| L1 | TELEM1 = SERIAL1, TELEM2 = SERIAL2, GPS1 = SERIAL3, **TELEM3 = SERIAL5**. `SERIAL5_PROTOCOL` 23, `SERIAL5_OPTIONS` 0, `RSSI_TYPE` 3. Power the transmitter before the receiver | 6C, SRC `libraries/AP_HAL_ChibiOS/hwdef/Pixhawk6C/hwdef.dat`, [Crossfire and ELRS](https://ardupilot.org/copter/docs/common-tbs-rc.html) |
| L1 | TELEM3 pin order: 1 5 V, 2 TX, 3 RX, 6 ground | [Holybro Pixhawk 6C ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| L1 | `FLTMODE_CH` 5. Low, middle, high land on `FLTMODE1`, `FLTMODE4`, `FLTMODE6` | PARAMS, [Flight modes](https://ardupilot.org/copter/docs/flight-modes.html) |
| L1 | Mode numbers: Stabilize 0, Auto 3, Guided 4, Loiter 5, RTL 6, Land 9, Brake 17 | PARAMS |
| L1, L4 | `RCx_OPTION` 0 = do nothing, 4 = RTL | PARAMS, [Auxiliary functions](https://ardupilot.org/copter/docs/common-auxiliary-functions.html) |
| L1 | PM02: `BATT_MONITOR` 4, `BATT_VOLT_PIN` 8, `BATT_CURR_PIN` 4, `BATT_VOLT_MULT` 18.182, `BATT_AMP_PERVLT` 36.364. `BATT_CAPACITY` in mAh | 6C, [Holybro analog power module setup](https://docs.holybro.com/power-module-and-pdb/power-module/analog-power-module-setup), PARAMS |
| L1 | `ESC_CALIBRATION` 3 = semi-automatic. `MOT_PWM_TYPE` 0 = normal PWM. Kit lists "BLHeli S ESC 20A" | [ESC calibration](https://ardupilot.org/copter/docs/esc-calibration.html), PARAMS, [Holybro X500 V2](https://docs.holybro.com/drone-development-kit/px4-development-kit-x500v2) |
| L1 | `ARMING_SKIPCHK` 0 = skip nothing on 4.7. `ARMING_CHECK` 1 = all checks before. The meaning is inverted | PARAMS, [parameter name changes](https://ardupilot.org/copter/docs/common-param-name-changes.html) |
| L1 | `SERIAL2_PROTOCOL` 2, `SERIAL2_BAUD` 921 | [Raspberry Pi via MAVLink](https://ardupilot.org/dev/docs/raspberry-pi-via-mavlink.html), PARAMS |
| L3 | `FS_THR_ENABLE` 1 = RTL, `FS_OPTIONS` 0, `RC_FS_TIMEOUT` default 1 s. Armed and landed: disarms at once | [Radio failsafe](https://ardupilot.org/copter/docs/radio-failsafe.html), PARAMS, SRC `ArduCopter/events.cpp` |
| L3 | `FS_GCS_ENABLE` 1 = RTL, `FS_GCS_TIMEOUT` default 5 s. `MAV_GCS_SYSID` default 255 | [GCS failsafe](https://ardupilot.org/copter/docs/gcs-failsafe.html), PARAMS |
| L3 | `BATT_LOW_VOLT`, `BATT_CRT_VOLT`, `BATT_LOW_MAH`, `BATT_FS_LOW_ACT` 2 = RTL, `BATT_FS_CRT_ACT` 1 = Land, `BATT_LOW_TIMER` 10 s | [Battery failsafe](https://ardupilot.org/copter/docs/failsafe-battery.html), PARAMS |
| L3 | `FENCE_ENABLE` 1, `FENCE_TYPE` 3 = ceiling and circle, `FENCE_ALT_MAX` in m, `FENCE_RADIUS` in m with a 30 m minimum, `FENCE_ACTION` 1 = RTL or Land | PARAMS, [Fences](https://ardupilot.org/copter/docs/common-geofencing-landing-page.html), [Cylindrical fence](https://ardupilot.org/copter/docs/common-ac2_simple_geofence.html) |
| L3 | `MOT_HOVER_LEARN` 2, `MOT_THST_HOVER`, about 30 s of hover. AutoTune prerequisites | [Initial tuning flight](https://ardupilot.org/copter/docs/initial-tuning-flight.html), [AutoTune](https://ardupilot.org/copter/docs/autotune.html) |
| L4 | Brake stops, holds position and height, ignores the sticks, needs a position estimate | [Brake mode](https://ardupilot.org/copter/docs/brake-mode.html), SRC `ArduCopter/mode_brake.cpp` |
| L4 | `MIS_RESTART` 0 resumes at the same waypoint on re-entering Auto | PARAMS, [Auto mode](https://ardupilot.org/copter/docs/auto-mode.html) |
| L4 | `MAV_CMD_DO_SET_MODE` (param1 = 1, param2 = mode number) is accepted from a second MAVLink system (source) | SRC `libraries/GCS_MAVLink/GCS_Common.cpp`, [MAVLink common](https://mavlink.io/en/messages/common.html) |
| L2 | `MAV_CMD_MISSION_START` is accepted in Auto on the ground when the first item is a takeoff (source) | SRC `ArduCopter/GCS_MAVLink_Copter.cpp`, `ArduCopter/mode_auto.cpp` |
| L2, L4 | Command and message numbers and field order used by the scripts: 176, 178, 300, 400, 511; messages 1, 33, 42, 65, 73, 76. `DO_CHANGE_SPEED` p1 = 1 ground speed, p2 = m/s | [MAVLink common](https://mavlink.io/en/messages/common.html), [Mission protocol](https://mavlink.io/en/services/mission.html) |
| L2 | Linux install commands, `sim_vehicle.py -v copter --console --map -w`, `Copter-4.7.3` tag | [Linux setup](https://ardupilot.org/dev/docs/building-setup-linux.html), [SITL on Linux](https://ardupilot.org/dev/docs/setting-up-sitl-on-linux.html) |
| L2 | TCP 5760 = SERIAL0, 5762 = SERIAL1, 5763 = SERIAL2, UDP 14550 from MAVProxy | [SITL serial mapping](https://ardupilot.org/dev/docs/sitl-serial-mapping.html), [Using SITL](https://ardupilot.org/dev/docs/using-sitl-for-ardupilot-testing.html) |
| L2 | SITL default start -35.363261, 149.165230 | SRC `Tools/autotest/locations.txt` |
| L2, L3 | MAVProxy: `mode`, `arm throttle`, `takeoff`, `param set`, `param show`, `rc N pwm`, `set heartbeat 0`, `output add`. Options `--master`, `--baudrate`, `--out`, `--source-system`, `--non-interactive`, `--daemon` | [MAVProxy source](https://github.com/ArduPilot/MAVProxy/tree/master/MAVProxy), [Copter SITL MAVProxy tutorial](https://ardupilot.org/dev/docs/copter-sitl-mavproxy-tutorial.html) |
| L3 | `SIM_RC_FAIL` (1 = no pulses), `SIM_BATT_VOLTAGE`, `SIM_WIND_SPD`, `SIM_WIND_DIR`, `SIM_GPS1_ENABLE`, `SIM_GPS1_GLTCH_X`, `_Y`, `_Z` | SRC `libraries/SITL/SITL.cpp`, `libraries/SITL/SIM_GPS.cpp`, [SITL parameters](https://ardupilot.org/dev/docs/SITL_simulation_parameters.html) |
| L3 | Changing `SIM_BATT_VOLTAGE` in flight resets the simulated battery to that voltage (source) | SRC `libraries/SITL/SIM_Frame.cpp` |
| L2 | QGC WPL 110 field order: latitude, then longitude. The example row on the page has them the other way round. Do not copy the example | [MAVLink file formats](https://mavlink.io/en/file_formats/) |
| L1 | Remote ID broadcast module serial number goes on the registration | [FAA Remote ID](https://www.faa.gov/uas/getting_started/remote_id) |
| L3 | 14 CFR 107.51(b): 400 ft above ground. 14 CFR 43.13 exists as cited | eCFR data service at www.ecfr.gov, issue date 2026-11-23 |

## Things found that affect other files

- **MR-4, MR-5, MR-7 and the 5 m/s survey speed do not fit together.** A 6 hectare rectangle (300 m x 200 m) at 60 m with 65% side overlap needs 9 lines: 2,900 m of track, 9.7 minutes at 5 m/s before climb, transit, turns and landing. `survey_grid.py` estimates about 14 minutes against the 12 in MR-7. Lesson 2 has the learner find this in SITL and split the site into two 3 hectare flights. MISSION.md has since been changed: MR-4 is now 3 hectares per flight.
- **A pause lengthens time overhead**, which touches MR-10. Lesson 4 enables the pause and burst at the survey site only after the learner's own MR-10 check finds no active nest within 200 m. The target is a reed stand, which does not react to a hovering aircraft.
- **14.4 V low battery level** was this module's choice. AIRCRAFT.md now lists it.
- Only the radio failsafe can be triggered on the ground with props off. Battery and fence are tested in SITL in Lesson 3. SAFETY.md now says this.
- **Any program that sends a MAVLink heartbeat as system 255 to the Pixhawk hides a lost ground station link.** That includes a second MAVProxy and any pymavlink script left at its default. The Module 2 logger sends as system 1, which is safe. Keep it that way.
- **`WP_SPD` must be 5 m/s** on the aircraft, or the survey speed after any mode change back to Auto is 10 m/s and the photo overlap is lost.
