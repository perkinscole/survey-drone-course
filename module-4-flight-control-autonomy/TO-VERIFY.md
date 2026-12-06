# To verify: Module 4

Written 2026-12-06. The authoring machine could run web searches but could not open pages on ardupilot.org, faa.gov, mavlink.io, github.com or firmware.ardupilot.org. So every item below was taken from a search result summary of the linked page, or from memory where marked, and **none was read at the source**. Check each one before relying on it, and tick it off here with the date and what you found.

For ArduPilot parameters the authority is the full parameter list in your ground station, which is generated from the firmware on your Pixhawk. Write your firmware version here first: `Copter ______`.

## Not done at all

- [ ] **ArduPilot SITL was never run.** All MAVLink code was tested against `code/sitl_helpers/fake_autopilot.py`. First real check is Lesson 2. Unproven against ArduPilot: arming in Guided then Auto then `MAV_CMD_MISSION_START` on the ground; `MAV_CMD_DO_SET_MODE` being accepted from a second MAVLink system; Brake followed by Auto resuming the mission at the same waypoint (`MIS_RESTART` 0); Brake holding height within 2 m; `MAV_CMD_SET_MESSAGE_INTERVAL` giving RC_CHANNELS on SERIAL2.
- [ ] **The Module 2 payload logger was not run against SITL or the fake.** Its command line in Lesson 2 was read from its argument parser while that module was still being written.

## Parameter names and values (search results only)

Check name, unit and allowed values in the ground station's parameter list. Copter 4.7 renamed many parameters.

| Used in | Parameter and value | Source page | Note |
| --- | --- | --- | --- |
| L1 | `FRAME_CLASS` 1 = Quad, `FRAME_TYPE` 1 = X | [Frame class and type](https://ardupilot.org/copter/docs/frame-type-configuration.html) | Values seen on QuadPlane and forum pages, not on the Copter page itself |
| L1 | Motor order for quad X: 1 front right CCW, 2 rear left CCW, 3 front left CW, 4 rear right CW. Motor test order A to D clockwise from front right | [Connect ESCs and motors](https://ardupilot.org/copter/docs/connect-escs-and-motors.html) | From memory. The diagram `l1-quad-x-motor-order.svg` depends on it |
| L1 | TELEM3 is SERIAL5 on the Pixhawk 6C. `SERIAL5_PROTOCOL` 23, `SERIAL5_OPTIONS` 0 for CRSF, `RSSI_TYPE` 3 | [Pixhawk 6C](https://ardupilot.org/copter/docs/common-holybro-pixhawk6C.html), [ELRS](https://ardupilot.org/copter/docs/common-tbs-rc.html), [ExpressLRS guide](https://www.expresslrs.org/quick-start/ardupilot-setup) | One forum reply disputed SERIAL5 for the 6C. Confirm on the board page |
| L1 | TELEM3 pin order and W8 pin numbers | Holybro Pixhawk 6C pinout page | Not looked up here. The W8 diagram shows signal names only. Use the Module 1 drawing |
| L1 | `FLTMODE_CH` 5. Three-position switch lands on `FLTMODE1`, `FLTMODE4`, `FLTMODE6` | [Flight modes](https://ardupilot.org/copter/docs/flight-modes.html), parameter list | Search confirmed only the FLTMODE1 and FLTMODE2 PWM ranges. Positions 4 and 6 are from memory. Read the mode off the screen for each position |
| L1 | Mode numbers: Stabilize 0, Auto 3, Guided 4, Loiter 5, RTL 6, Land 9, Brake 17 | parameter list | The code takes these from pymavlink, not from this table |
| L1 | RTL on a second switch through an `RCx_OPTION` value | [Auxiliary functions](https://ardupilot.org/copter/docs/common-auxiliary-functions.html) | Value not confirmed. Pick "RTL" from the ground station's drop-down |
| L1, L4 | `RC8_OPTION` 0 = no function | Auxiliary functions | From memory |
| L1 | `BATT_MONITOR` 4, `BATT_VOLT_PIN` 8, `BATT_CURR_PIN` 4, `BATT_VOLT_MULT` 18.182, `BATT_AMP_PERVLT` 36.364 | Pixhawk 6C page | Listed there as a sample configuration. Confirm they are the PM02 values on Holybro's PM02 page |
| L1 | Pack capacity parameter (`BATT_CAPACITY`, mAh) | parameter list | Name from memory |
| L1 | `ESC_CALIBRATION` 3 = semi-automatic. Kit ESCs are BLHeli_S 20 A and take PWM. `MOT_PWM_TYPE` 0 = normal PWM | [ESC calibration](https://ardupilot.org/copter/docs/esc-calibration.html) | ESC model from a reseller listing, marked superseded on one page. Read the label on your ESCs. If they support DShot, ArduPilot says no calibration is needed, but DShot on the Pixhawk 6C main outputs has its own conditions |
| L1 | `ARMING_SKIPCHK` 0 on 4.7 and later, `ARMING_CHECK` 1 before | [4.7.0 release notes](https://discuss.ardupilot.org/t/copter-4-7-0-released/144650) | Latest stable release on 2026-12-06 not confirmed. 4.7.0 was the newest found |
| L1 | `SERIAL2_PROTOCOL` 2, `SERIAL2_BAUD` 921 | [Raspberry Pi via MAVLink](https://ardupilot.org/dev/docs/raspberry-pi-via-mavlink.html) | |
| L3 | `FS_THR_ENABLE` 1 = RTL. `FS_OPTIONS` 0 | [Radio failsafe](https://ardupilot.org/copter/docs/radio-failsafe.html) | |
| L3 | Radio failsafe on the ground at zero throttle disarms instead of starting RTL | Radio failsafe page | Search result described this for the battery failsafe. Your ground test is the check |
| L3 | `FS_GCS_ENABLE` 1 = RTL, default timeout 5 s, a `FS_GCS_TIMEOUT` parameter | [GCS failsafe](https://ardupilot.org/copter/docs/gcs-failsafe.html) | Timeout parameter confirmed only for Rover |
| L3 | `BATT_LOW_VOLT`, `BATT_CRT_VOLT`, `BATT_LOW_MAH`, `BATT_FS_LOW_ACT` 2 = RTL, `BATT_FS_CRT_ACT` 1 = Land, 10 s low timer | [Battery failsafe](https://ardupilot.org/copter/docs/failsafe-battery.html) | |
| L3 | `FENCE_ENABLE` 1, `FENCE_TYPE` 3 = ceiling + circle, `FENCE_ALT_MAX` in m, `FENCE_RADIUS` in m (30 minimum), `FENCE_ACTION` 1 = RTL or Land | [Fences](https://ardupilot.org/copter/docs/common-geofencing-landing-page.html) | |
| L3 | Return height parameter: `RTL_ALT` in cm before 4.7 | parameter list | From memory. Name and unit may have changed in 4.7 |
| L3 | `MOT_HOVER_LEARN` 2, `MOT_THST_HOVER`, about 30 s to learn | [Initial tuning flight](https://ardupilot.org/copter/docs/initial-tuning-flight.html) | |
| L4 | Brake holds position and height, ignores sticks, needs GPS | [Flight modes](https://ardupilot.org/copter/docs/flight-modes.html) | |
| L4 | `MIS_RESTART` 0 resumes the mission on re-entering Auto | parameter list, [Auto mode](https://ardupilot.org/copter/docs/auto-mode.html) | |
| L4 | `MAV_CMD_DO_PAUSE_CONTINUE` as an alternative to the Brake and Auto mode changes | [Mission commands](https://ardupilot.org/copter/docs/common-mavlink-mission-command-messages-mav_cmd.html) | A 2021 forum thread said Copter did not support it. Not used. Check if a later release does |

## SITL (search results and memory)

- [ ] Install commands in Lesson 2: `install-prereqs-ubuntu.sh -y`, `. ~/.profile`, `install-prereqs-mac.sh` (search results). The `git clone --recurse-submodules` line came from an archived page. Check the current [Linux](https://ardupilot.org/dev/docs/building-setup-linux.html), [WSL](https://ardupilot.org/dev/docs/building-setup-windows11.html) and [macOS](https://ardupilot.org/dev/docs/building-setup-mac.html) pages.
- [ ] `sim_vehicle.py -v copter --console --map -w` (search result).
- [ ] Release tag naming `Copter-*` and the need to update submodules after checkout (memory).
- [ ] MAVProxy commands `mode guided`, `arm throttle`, `takeoff 10`, `mode rtl`, `param set`, `param show SIM_*`, `rc 8 2000`, `rc 3 1000`, `set heartbeat 0` (`set heartbeat 0` from a forum answer, the rest from memory). Check the [MAVProxy documentation](https://ardupilot.org/mavproxy/).
- [ ] Ports: TCP 5760 SERIAL0, 5762 SERIAL1, 5763 SERIAL2, UDP 14550 to the ground station (search result).
- [ ] SITL default start location -35.363261, 149.165230 (memory). The files in `code/missions/` use it. If your map opens elsewhere, regenerate them.
- [ ] `SIM_RC_FAIL` 1, `SIM_GPS1_ENABLE` 0, `SIM_WIND_SPD`, `SIM_WIND_DIR`, `SIM_BATT_VOLTAGE` (search results). GPS glitch parameter names `SIM_GPS1_GLTCH_X` or `SIM_GPS_GLITCH_X` not confirmed for current releases. `inject_failure.py` tries both.
- [ ] Whether `SIM_BATT_VOLTAGE` changes the voltage of a flight already in progress. A forum post reported it interacting with battery monitor parameters.
- [ ] Ground station failsafe in SITL with MAVProxy: which heartbeats ArduPilot counts as "the ground station" when two MAVLink systems are connected.

## File format

- [ ] QGC WPL 110 column order from [MAVLink file formats](https://mavlink.io/en/file_formats/) (search result). The example row quoted from that page appears to put longitude before latitude. `survey_grid.py` writes latitude first and was checked by loading its output with pymavlink's `mavwp.MAVWPLoader`. Confirm by loading a file in your ground station and looking at the map.
- [ ] `MAV_CMD_DO_CHANGE_SPEED` parameters in a Copter mission: p1 = 1 for ground speed, p2 = m/s (memory).

## FAA

- [ ] Recreational exception requirements as listed in the README ([FAA recreational flyers](https://www.faa.gov/uas/recreational_flyers), [AC 91-57D](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_91-57D.pdf), search results). The search also turned up an FAA statement that education and research can count as recreational in some settings. This course's position, that test flights for a survey delivered to a land trust are not strictly recreational, is a conservative reading and not legal advice. Read `faa-study/rules-for-this-mission.md` and ask the FAA if in doubt.
- [ ] Remote ID: stand-alone broadcast module serial number entered on the registration ([FAA Remote ID](https://www.faa.gov/uas/getting_started/remote_id), via PARTS.md).
- [ ] The eCFR links to 14 CFR 107.51 and 43.13 (URLs written from memory).

## Industry references (titles from memory unless noted)

- [ ] ASTM F3269-21 title and scope (search result, store page).
- [ ] SAE EIA-649 (configuration management), SAE ARP4761 (safety assessment), NASA NPR 7150.2 and its link, FAA AC 90-89 (flight testing handbook): cited by name from memory. Confirm each exists under that number and says what the industry note says before quoting it anywhere else.

## Things found that affect other files

- **MR-4, MR-5, MR-7 and the 5 m/s survey speed do not fit together.** A 6 hectare rectangle (300 m x 200 m) at 60 m with 65% side overlap needs 9 lines: 2,900 m of track, 9.7 minutes at 5 m/s before climb, transit, turns and landing. `survey_grid.py` estimates about 14 minutes against the 12 in MR-7. Lesson 2 has the learner find this in SITL and split the site into two 3 hectare flights. MISSION.md has since been changed: MR-4 is now 3 hectares per flight.
- **A pause over a lodge lengthens time overhead**, which touches MR-10. Lesson 4 keeps the companion disabled at the survey site until the biologist agrees.
- **14.4 V low battery level** was this module's choice. AIRCRAFT.md now lists it.
- Only the radio failsafe can be triggered on the ground with props off. Battery and fence are tested in SITL in Lesson 3. SAFETY.md now says this.

## Sharing the serial link (added after the modules were written)

- [ ] `code/deploy/mavlink-share.service` was never run. Its MAVProxy options (`--master`, `--baudrate`, `--out`, `--non-interactive`, `--daemon`) worked on a laptop with MAVProxy 1.8.75 over UDP against the fake autopilot. Confirm them with `mavproxy.py --help` on the Pi, and confirm the path to `mavproxy.py` inside your virtual environment.
- [ ] MAVProxy sends its own heartbeat to the autopilot as a ground station. Check what that does to the ground station failsafe (`FS_GCS_ENABLE`) on your firmware before relying on that failsafe with the router running.
- [ ] The Pi 4's load with MAVProxy, the logger and the detector all running was not measured. Watch `top` during the props-off run and check the photo interval still holds.
