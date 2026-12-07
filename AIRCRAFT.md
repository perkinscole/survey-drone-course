# The aircraft

One aircraft for the whole course. Every lesson uses the names and numbers in this file. If a lesson and this file disagree, this file wins and the lesson gets fixed.

Exact part numbers, suppliers and prices are in [PARTS.md](PARTS.md).

## Baseline

| Item | Choice | Notes |
| --- | --- | --- |
| Type | Quadcopter (four rotors), about 500 mm motor to motor | Far under the 55 lb limit for small uncrewed aircraft |
| Frame | Holybro X500 V2 ARF kit (the version with motors, ESCs and propellers) | Arms, plates, landing gear and power distribution board come in the kit. The bare "frame kit" has no motors or ESCs. Holybro lists the frame at 610 g, with two 10 mm rails 250 mm long under it |
| Motors | Four 2216 size, 920 KV brushless motors | From the ARF kit, fitted to the arms. Holybro's X500 V2 page lists KV920. Read the label on your motors, because 880 KV motors have been reported in some kits |
| Speed controllers (ESCs) | Four 20 A ESCs (BLHeli S firmware) | From the ARF kit, fitted to the arms. Each has an XT30 power plug for the power distribution board |
| Propellers | 10 inch diameter, 4.5 inch pitch (written 1045) | Two clockwise, two counterclockwise. Each hub twists onto its motor's threaded shaft, with Holybro's clip-on retainer. The twist direction depends on the motor's thread |
| Battery | 4S lithium polymer, 5000 mAh, XT60 connector | 14.8 V nominal, 16.8 V full. Two packs |
| Autopilot | Holybro Pixhawk 6C with PM02 V3 power module and M10 GPS | Runs ArduPilot Copter firmware. Holybro ships it with PX4, so ArduPilot is loaded first. The PM02 V3 takes 2S to 12S, feeds the Pixhawk 5.2 V at up to 3 A, and its XT60 lead is rated 30 A continuous and 60 A for one minute |
| Ground station | Mission Planner or QGroundControl on a laptop | Talks to the aircraft over the telemetry radio |
| Telemetry radio | SiK radio pair, 915 MHz | Aircraft to laptop link |
| Radio control | ExpressLRS transmitter and receiver | The pilot's hand controller. Always able to take over. The receiver speaks CRSF, which needs a full serial port (TELEM3), not the RC input pins |
| Remote ID | A stand-alone broadcast Remote ID module with its own GPS, battery and serial number | Required for registered aircraft outside an FAA-recognized identification area. It is not wired to the autopilot. Its serial number goes on the FAA registration |
| Companion computer | Raspberry Pi 4 Model B, 2 GB | Runs the payload logger and the onboard detector |
| Camera | Raspberry Pi Camera Module 3, pointing straight down | 4608 x 2592 pixels, 4.74 mm lens, 1.4 micrometer pixels |
| Payload power | 5 V, 3 A regulator (BEC) fed from the battery through a fuse | The Pi does not share the autopilot's power supply |
| Simulator | ArduPilot SITL (software in the loop) | Runs the real autopilot code on a laptop with a simulated aircraft |

## Electrical limits

- Highest voltage on the aircraft: 16.8 V (4S pack, fully charged). The course limit is 24 V DC.
- Per cell: 4.20 V full, 3.70 V nominal, 3.80 V for storage, 3.50 V under load is the land-now level. Never below 3.30 V.
- Pack: 16.8 V full, 15.2 V storage, 14.4 V return-to-launch (the low battery failsafe set in Module 4), 14.0 V land-now.

## Wire list

Module 1 draws these and builds W2, W3 and W8. Later modules refer to them by ID.

| ID | From | To | Carries | Built by |
| --- | --- | --- | --- | --- |
| W1 | Battery (XT60) | PM02 power module, then power distribution board | Full battery current to the four ESCs | Kit |
| W2 | A spare XT30 output on the power distribution board (Holybro lists the board's XT30 plugs as for ESCs and peripherals. Module 1 Build Session A confirms it on your board) | Inline fuse (3 A), then 5 V BEC, then Pi header pins 4 (5 V) and 6 (ground) | Payload power | You |
| W3 | Pixhawk TELEM2 (JST-GH 6 pin, SERIAL2 in ArduPilot): pin 2 TX, pin 3 RX, pin 6 ground | Pi GPIO header: pin 10 (RXD), pin 8 (TXD), pin 14 (ground). TX, RX, ground only | MAVLink serial data between autopilot and Pi | You |
| W4 | Pi camera port | Camera Module 3 | Camera ribbon cable | Bought |
| W5 | Not used | Not used | ID retired. The Remote ID module is stand-alone and has no wire to the aircraft | None |
| W6 | Pixhawk GPS1 port (JST-GH 10 pin, SERIAL3 in ArduPilot) | M10 GPS on its mast | GPS, compass, safety switch | Kit |
| W7 | Pixhawk TELEM1 (SERIAL1 in ArduPilot) | SiK telemetry radio | MAVLink to the laptop | Kit |
| W8 | Pixhawk TELEM3 (JST-GH 6 pin, SERIAL5 in ArduPilot): pin 1 5 V, pin 2 TX, pin 3 RX, pin 6 ground. Pins 4 and 5 stay empty | ExpressLRS receiver | Pilot commands and radio link data (CRSF protocol) | You (short cable) |
| W9 | Pixhawk main outputs 1 to 4 | ESC signal leads | Motor commands | Kit |
| W10 | Pixhawk GPS2 port (SERIAL4) | Forward lidar rangefinder | 5 V, ground, TX, RX. Added in Module 10 only | You, in Module 10 |

Wire sizes for the harness you build, as set in Module 1: W2 is 20 AWG from the power board to the BEC and 22 AWG from the BEC to the Pi. W3 and W8 are 28 AWG, the size of the pre-crimped JST-GH leads. Read the size printed on your own wire before you pick a pull-test row.

W3 never carries power. The Pi's 5 V pin and the Pixhawk's 5 V pin are not connected to each other.

## Learner-built parts

- **Harness**: W2, W3 and W8, with labels at both ends, from your own schematic.
- **Payload pod**: holds the Pi, camera and BEC under the frame. Made twice in Module 3, once 3D printed and once as a fiberglass layup, then compared.
- **Thrust stand**: a 5 kg bar load cell (Adafruit product 4541) with an HX711 amplifier read by a Raspberry Pi Pico, plus an inline watt meter for volts and amps. Built in Module 3.
- **Test coupons**: small sample parts loaded to failure in Module 3 and again in the Module 5 improvement study.

## Software

| Piece | Choice |
| --- | --- |
| Autopilot firmware | ArduPilot Copter, current stable release (4.7.3 on 2026-12-06) |
| Autopilot to Pi protocol | MAVLink (the standard message format between autopilots, ground stations and companion computers) |
| Pi language and library | Python 3 with pymavlink and picamera2 |
| Stitching | OpenDroneMap (ODM), run with Docker on the laptop |
| Stretch module framework | NASA F Prime, running on the Pi |

Starter code lives in each module's `code/` folder. Code that later modules reuse:

- `module-2-sensing-payloads/code/payload_logger/`: takes photos and writes one CSV row per photo with time, latitude, longitude, height and file name.
- `module-4-flight-control-autonomy/code/`: SITL mission scripts and the onboard detector.
- `module-6-field-mission/code/`: turns logs and photos into a patch table and a map.

## Autopilot settings the lessons rely on

Read on the ArduPilot and Holybro pages and in the Copter 4.7.3 source on 2026-12-06. The current stable release that day was **Copter 4.7.3**. If your firmware is not 4.7.x, check each name in your own parameter list before you type a value. Site values (fence radius) and your corrected battery multiplier go in `build-record/parameters/`.

| What | Parameter and value | Set in |
| --- | --- | --- |
| Firmware | ArduPilot Copter, loaded over the PX4 the Pixhawk ships with | Module 2 Lesson 1 |
| Frame | `FRAME_CLASS` 1 (quad), `FRAME_TYPE` 1 (X) | Module 4 Lesson 1 |
| Serial ports | TELEM1 is SERIAL1, TELEM2 is SERIAL2, GPS1 is SERIAL3, TELEM3 is SERIAL5 | Fixed by the board |
| Pi link on TELEM2 (W3) | `SERIAL2_PROTOCOL` 2, `SERIAL2_BAUD` 921 | Module 2 Lesson 1 |
| Receiver on TELEM3 (W8) | `SERIAL5_PROTOCOL` 23, `SERIAL5_OPTIONS` 0, `RSSI_TYPE` 3, `RC_OPTIONS` bit 13 set | Module 4 Lesson 1 |
| Battery monitor (PM02 on POWER1) | `BATT_MONITOR` 4, `BATT_VOLT_PIN` 8, `BATT_CURR_PIN` 4, `BATT_VOLT_MULT` 18.182 (then corrected against your multimeter), `BATT_AMP_PERVLT` 36.364, `BATT_CAPACITY` 5000 | Module 4 Lesson 1 |
| Arming checks | `ARMING_SKIPCHK` 0 on 4.7 and later (`ARMING_CHECK` 1 before). With the fence enabled, arming needs a GPS position | Module 4 Lesson 1 |
| Radio failsafe | `FS_THR_ENABLE` 1 (RTL) | Module 4 Lesson 3 |
| Ground station failsafe | `FS_GCS_ENABLE` 1 (RTL), `FS_GCS_TIMEOUT` 5, `MAV_GCS_SYSID` 255 | Module 4 Lesson 3 |
| Battery failsafe | `BATT_LOW_VOLT` 14.4, `BATT_LOW_MAH` 1500, `BATT_FS_LOW_ACT` 2 (RTL), `BATT_CRT_VOLT` 14.0, `BATT_FS_CRT_ACT` 1 (Land) | Module 4 Lesson 3 |
| Fence | `FENCE_ENABLE` 1, `FENCE_TYPE` 3, `FENCE_ALT_MAX` 100, `FENCE_RADIUS` for the site, `FENCE_ACTION` 1, `FENCE_OPTIONS` bit 0 clear so the pilot's Loiter fallback works | Module 4 Lesson 3, checked on TC-10 |
| Return height | `RTL_ALT_M` 60, in meters, on Copter 4.7 and later. On 4.6 and earlier it is `RTL_ALT` 6000, in centimeters | Module 4 Lesson 3 |
| Survey speed | `WP_SPD` 5 (m/s), so the aircraft resumes at survey speed after a Brake pause. The default is 10 | Module 4 Lesson 3 |
| Motor thrust scaling | `MOT_BAT_VOLT_MAX` 16.8, `MOT_BAT_VOLT_MIN` 13.2, `MOT_HOVER_LEARN` 2 | Module 4 Lesson 3 |
| MAVLink system IDs on the Pi | The MAVProxy router runs with `--source-system=250`, the payload logger is system 1, the detector is system 2. **No program on the Pi sends heartbeats as system 255.** That is the ground station's ID, and it would hide a lost ground station link from the failsafe | Module 4 Lesson 4 |

In the simulator, each SITL TCP port (5760, 5762, 5763) takes one client. Extra programs connect through a MAVProxy output.

## Numbers the lessons use

These are design targets. Module 3 measures the real ones and writes them into the build record.

| Quantity | Target |
| --- | --- |
| Takeoff weight | 2.0 kg or less (MR-8) |
| Hover throttle | 50% or less |
| Thrust to weight at full throttle | 2 to 1 or more |
| Survey speed | 5 m/s |
| Survey height | 60 m (MR-3) |
| Ground sample distance at 60 m | About 1.8 cm per pixel (60 m x 1.4 micrometers / 4.74 mm) |
| Photo footprint at 60 m | About 82 m x 46 m |

## Test target

Outdoor flights in Modules 4 and 5 happen on open ground, away from the marsh. They use a **2 m x 2 m brown tarp** as a stand-in for a tan reed stand. The onboard detector in Module 4 is developed against the tarp.
