# Module 10: facts to verify

Written 2026-12-07. Two kinds of checking were possible, and this file keeps them apart. **Confirmed** means the page itself was opened and read that day. **Still unverified** means the fact came from a search summary, from a page that could not be opened, or from reasoning that nobody has tested on real hardware.

**No procedure in this module has been run on a real aircraft or a real TFmini Plus.** The code runs and its tests pass. The bench and field steps were written from documentation.

## Confirmed

Each was read at the linked page on 2026-12-07.

| Claim | Source opened 2026-12-07 |
| --- | --- |
| The stable release is ArduPilot Copter 4.7.3. The Pixhawk 6C stable build includes proximity, rangefinder, avoidance and the path planners | [firmware.ardupilot.org, Pixhawk6C features.txt](https://firmware.ardupilot.org/Copter/stable/Pixhawk6C/features.txt) |
| `SERIAL4_PROTOCOL` 9 is Rangefinder. `SERIAL4_BAUD` 115 is 115200. `RNGFND1_TYPE` 20 is the Benewake TFmini serial driver (27 is the TF-Luna). `RNGFND1_MIN` and `RNGFND1_MAX` are in meters. `RNGFND1_ORIENT` 0 is forward and 25 is down | [Copter 4.7.3 parameter list](https://ardupilot.org/copter/docs/parameters-Copter-stable-V4.7.3.html) |
| `RNGFNDx_MIN_CM` and `RNGFNDx_MAX_CM` (centimeters) became `RNGFNDx_MIN` and `RNGFNDx_MAX` (meters). `LOIT_SPEED` (cm/s) became `LOIT_SPEED_MS`. `AVOID_ANGLE_MAX` became `AVOID_ANG_MAX` | [Parameter name changes](https://ardupilot.org/copter/docs/common-param-name-changes.html) and the parameter list above |
| TFmini Plus as ArduPilot describes it: 12 m indoor range, 7 m outdoor, 11 g. Set `RNGFND1_MAX` to 6 outdoors and 10 indoors. Read the distance as `rangefinder1` in the Status view | [Benewake TFmini and TFmini Plus lidar](https://ardupilot.org/copter/docs/common-benewake-tfmini-lidar.html) |
| The warning about setting `RNGFNDx_MAX` beyond what the sensor can do, and the restart after changing a type | [Rangefinders](https://ardupilot.org/copter/docs/common-rangefinder-landingpage.html), [RangeFinders Setup Overview](https://ardupilot.org/copter/docs/common-rangefinder-setup.html) |
| SERIAL4 on the Pixhawk 6C is UART8, the GPS2 port | [ArduPilot: Pixhawk 6C](https://ardupilot.org/copter/docs/common-holybro-pixhawk6C.html) |
| GPS2 pinout: pin 1 VCC 5 V, pin 2 UART8 TX (out), pin 3 UART8 RX (in), pin 4 I2C2 SCL, pin 5 I2C2 SDA, pin 6 GND, 3.3 V signals | [Holybro: Pixhawk 6C ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| TFmini Plus as the PX4 project documents it: 5 V within 0.5 V, 110 mA average and 140 mA peak, UART at 115200 with 3.3 V signals, 3.6 degree field of view, 5 cm accuracy below 5 m, 12 m at 90% reflectivity and 4 m at 10%, wires red +5 V, white RX, green TX, black ground, no over-voltage or reverse polarity protection | [PX4 documentation: Benewake TFmini LiDAR](https://github.com/PX4/PX4-Autopilot/blob/main/docs/en/sensor/tfmini.md). **This is PX4's page, not the maker's.** See the first row of the next table |
| `PRX1_TYPE` 4 is RangeFinder and needs a restart. `AVOID_ENABLE` is a bitmask: bit 0 fence, bit 1 proximity, bit 2 beacon. `AVOID_MARGIN` 1 to 10 m, default 2. `AVOID_BEHAVE` 0 slide, 1 stop. `AVOID_BACKUP_SPD` 0 to 2 m/s, default 0.75, 0 disables. `RCx_OPTION` 40 is Proximity Avoidance Enable. `LOIT_SPEED_MS`, `LOG_DISARMED`, `PRX_LOG_RAW` exist | [Copter 4.7.3 parameter list](https://ardupilot.org/copter/docs/parameters-Copter-stable-V4.7.3.html) |
| Simple avoidance works in Loiter (and, per the page, AltHold), with stop and slide behaviors, and the page advises being able to switch it off in flight | [Simple object avoidance](https://ardupilot.org/copter/docs/common-simple-object-avoidance.html) |
| The proximity picture has 8 sectors of 45 degrees. In Loiter the autopilot uses its speed, the distance and its maximum deceleration | [Developer page: Copter object avoidance](https://ardupilot.org/dev/docs/code-overview-object-avoidance.html) |
| In the Copter 4.7.3 source, `AP_AVOIDANCE_ALTHOLD_ENABLED` is 0, so the AltHold lean-away behavior is not in standard builds. The rangefinder proximity driver maps a horizontal orientation to the sector at orientation x 45 degrees and drops distances outside the rangefinder's minimum and maximum | ArduPilot source at tag Copter-4.7.3 on GitHub: [AC_Avoidance_config.h](https://github.com/ArduPilot/ardupilot/blob/Copter-4.7.3/libraries/AC_Avoidance/AC_Avoidance_config.h), [AP_Proximity_RangeFinder.cpp](https://github.com/ArduPilot/ardupilot/blob/Copter-4.7.3/libraries/AP_Proximity/AP_Proximity_RangeFinder.cpp), and the features.txt above |
| `OA_TYPE` 0 disabled, 1 BendyRuler, 2 Dijkstra, 3 both. BendyRuler works in AUTO, GUIDED and RTL only. Dijkstra's "does not support avoiding objects sensed with lidar or proximity sensors" | [BendyRuler](https://ardupilot.org/copter/docs/common-oa-bendyruler.html), [Dijkstra's](https://ardupilot.org/copter/docs/common-oa-dijkstras.html) |
| `EK3_SRC1_POSXY` 3 GPS and 0 none, `EK3_SRC1_VELXY` 3 GPS and 5 optical flow, `EK3_SRC1_POSZ` 1 barometer, `EK3_SRC1_YAW` 1 compass. `FLOW_TYPE` and `VISO_TYPE` exist | [EKF source selection](https://ardupilot.org/copter/docs/common-ekf-sources.html), parameter list |
| "Low-cost IMUs on their own are not sufficient for estimating position" | [Non-GPS navigation](https://ardupilot.org/copter/docs/common-non-gps-navigation-landing-page.html) |
| Optical flow source values, and in-flight calibration at 10 m or more with GPS | [Optical flow sensor testing and setup](https://ardupilot.org/copter/docs/common-optical-flow-sensor-setup.html) |
| Log messages. IMU: `TimeUS`, `GyrX` to `GyrZ` in rad/s, `AccX` to `AccZ` in m/s/s. RFND: `Dist`, `Stat`, `Orient`. PRX: `D0` to `D315`, `CAn`, `CDis` | [Onboard log messages](https://ardupilot.org/copter/docs/logmessages.html) |
| 14 CFR 107.31 requires the pilot or a visual observer to be able to see the aircraft throughout the flight. 107.200 sets the waiver policy. 107.205 lists 107.31 among the waivable sections | eCFR, title 14 as of 2026-11-23: [107.31](https://www.ecfr.gov/current/title-14/section-107.31), [107.200](https://www.ecfr.gov/current/title-14/section-107.200), [107.205](https://www.ecfr.gov/current/title-14/section-107.205) |
| scikit-learn installs from PyPI (version 1.9.1 that day) and its random forest gives scores close to the module's numpy one on the synthetic tiles | [PyPI](https://pypi.org/project/scikit-learn/), run in a scratch folder |
| All code in `code/` runs. `python3 -m pytest -q` gives 43 passed, 5 skipped. With reference solutions and `LEARNER=1`, all pass | Run on 2026-12-07 |

## Still unverified

### Safety, law and money: check these before you act

| Claim | Why it is unverified | What you do |
| --- | --- | --- |
| **TFmini Plus wire colors, 5 V supply and no reverse protection** | Benewake's own site could not be opened. The facts are from PX4's documentation | Lesson 1, Stage 1, step 1: read the datasheet that came in the box before any wire goes on. **The datasheet wins.** Meter T1 terminal 1 against 6 before connecting the sensor |
| **Every price in `parts.md`** (TFmini Plus about $52, foam board about $14, canes about $6, total about $72) | Read as search summaries only, or estimated. One seller's summary mentioned a possible tariff charge | Open the seller's page and write the price and date in `parts.md` before you order |
| **The FAA's proposed rule for flight beyond line of sight (Part 108)** was proposed in August 2025 and was not final in mid November 2026 | Read as a search summary only, from a trade site | Search the [Federal Register](https://www.federalregister.gov/) for the rule's status on the day you write your design. It does not change this module: you fly in sight under Part 107 |
| **The first flight of card M10-A behaves as the model says** | No part of Lesson 3 has been flown. The Python model is a few lines written from the developer page | The build-up order is the protection: bench board test, cart approach with props off, then 1 m/s at a foam panel with a stated abort. Do not skip a step |
| **Arming checks with `PRX1_TYPE` 4 set** | Not read. ArduPilot may refuse to arm if the proximity sensor is unhealthy | If the aircraft will not arm on M10-A, read the message, do not disable arming checks, and record it |
| **Simple avoidance also limits a climb or descent, or acts in other modes** | Only the Loiter horizontal stop was read closely | Treat the sensor as protection against the one panel in front and nothing else |
| **Taking the sensor on a survey flight** changes weight and balance and the configuration Module 5 tested | Reasoned, not tested | Lesson 3 gives the two choices: set the types back to 0 and unplug W10, or re-run the affected Module 5 cards |

### Ground station screens

| Claim | Why |
| --- | --- |
| Mission Planner opens a proximity window from the Flight Data screen with Ctrl-F and a **Proximity** button | The proximity page mentions the viewer. The exact button wording was not seen on a running program |
| Mission Planner shows the rangefinder distance in the Status tab, an **EKF** label on the Flight Data screen, and a **DataFlash Logs** tab with a download over MAVLink | Named in ArduPilot pages, not seen running |
| Onboard logs are in the `APM/LOGS` folder of the SD card | From memory of ArduPilot practice, not read on 2026-12-07 |
| QGroundControl's MAVLink Inspector shows `DISTANCE_SENSOR` for a forward rangefinder | Not read |
| A forward rangefinder writes RFND log messages while disarmed with `LOG_DISARMED` 1 | Not tested. `approach_log.py` accepts PRX as a fallback, and `PRX_LOG_RAW` exists |
| With fault R2 (`RNGFND1_MAX` 600) the far wall at 7 m to 10 m appears on the proximity display | Follows from the source code read above. Not tried |

### Sensor behavior

| Claim | Why |
| --- | --- |
| The usable range on bark, leaves and a 10 mm stick | Not measured by the course. Lesson 1 exists so you measure it. The sample readings are made up |
| Leaves reflect near infrared light well (tutor prompt, Lesson 1) | General plant science, not read for this module, and the TFmini Plus wavelength was not confirmed |
| The beam is about 6 cm across at 1 m and 38 cm at 6 m | Arithmetic from the 3.6 degree figure on PX4's page |

### Research, read as search summaries only

None of these papers could be opened. Each lesson says so beside the citation. Open the paper before you repeat a number from it.

| Claim | Where it is used |
| --- | --- |
| GPS receivers lose accuracy under tree canopy, more as the canopy closes ([PMC10016660](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10016660/), [PMC10056071](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10056071/)) | Lesson 1 |
| Loquercio and others, 2021: flight software trained only in simulation, flown in forests and snow. The press figure of 40 km/h is from a summary and is not quoted in the lessons as fact | Build Sessions A and B |
| Zhou and others, 2022: palm sized aircraft, everything on board, bamboo forest | Build Session B |
| Karjalainen and others, 2025 (arXiv 2501.12073): stereo camera and IMU, boreal forest, trunk diameters | Build Session B |
| ISPRS Archives XLVIII-2/W11, 2025, papers 183 and 55: most under-canopy drone work is still flown by hand | Build Session B |
| Brooks and others, 2021: object-based image analysis with a nearest neighbor classifier, dead Phragmites the weaker class. **Not a random forest** | Lesson 4 |
| Anderson and others, 2023: random forest compared with a neural network and a support vector machine on color drone images in Minnesota | Lesson 4 |
| Evans and others, 2024: color against multispectral cameras. The classifier used was not confirmed | Lesson 4 |
| The argument over testing maps on spatially separate data (de Bruin and others, citing Roberts 2017, Ploton 2020, Wadoux 2021) | Lesson 4 |

### The course's own models

| Claim | Why |
| --- | --- |
| The forest simulator's density at which each planner fails, and its speed limits | A teaching model with circles for trunks, perfect position knowledge and no wind. Never compared with a real flight. Use its numbers to compare options, not to predict an aircraft |
| Deceleration 2.5 m/s/s and delay 0.2 s to 0.3 s in the stopping sums | Assumed round values. Your own flight logs would give real ones |
| Scores on the synthetic tiles (location split precision 0.82, recall 0.75) | Describe made-up tiles. They show the method. They say nothing about real reed |
| A 128 pixel tile is about 2.3 m at 60 m | From the 1.8 cm per pixel figure in Module 2 and MISSION.md, which depends on your camera and height |

## Found in other files

Reported to the course author, not changed here.

- **AIRCRAFT.md** has no W10, does not list GPS2 (SERIAL4) as in use, and has no rows for the Lesson 1 and Lesson 3 settings.
- **PARTS.md** does not carry the Module 10 parts.
- **MISSION.md** and the brief for this module describe the Phragmites papers as using random forest. The summary read for Brooks 2021 says object-based analysis with a nearest neighbor classifier. Random forest appears in Anderson 2023.
- ArduPilot's simple avoidance page still describes the AltHold behavior, which the 4.7.3 source switches off in standard builds.
- Wire ID **W10** is claimed here. Check that Modules 8, 9 and 11 do not use the same ID for a different wire.
