# To verify: Module 3

Written 2026-12-06. In the authoring environment, pages on ardupilot.org, docs.holybro.com, docs.px4.io, raspberrypi.com, sparkfun.com, tmotor.com, ecfr.gov and openscad.org could not be opened. Web search worked, and so did reading files in the ArduPilot, ArduPilot wiki, PX4, MAVLink and robert-hh GitHub repositories.

"Checked" below means read from one of those repositories. Everything else is listed here as unchecked. Check each item at the place named before relying on it.

## Checked (for reference)

- ArduPilot QUAD X motor numbers, directions and Motor Test letters: wiki page source `copter/source/docs/connect-escs-and-motors.rst`, its drawing `m_01_01_quad_x.svg`, and `libraries/AP_Motors/AP_MotorsMatrix.cpp`.
- Motor Test location in Mission Planner, props off, raise throttle to 10% then 15% if motors do not turn, reversing a motor by swapping two leads: same wiki page and `set-motor-range.rst`.
- Motor Test is refused until the radio is calibrated, ends on a timeout, and maps percent straight onto the ESC signal range: `ArduCopter/motor_test.cpp`.
- `FRAME_CLASS` 1 is Quad and `FRAME_TYPE` 1 is X: `ArduCopter/Parameters.cpp` and `AP_Motors_Class.h`.
- `MOT_THST_EXPO` and the request for thrust stand data: wiki page source `motor-thrust-scaling.rst`.
- X500 V2 assembly order, 16 arm screws (M3 x 38) with flanged locknuts, motors pre-fitted on the arms, rails with hangers and rubber rings, GPS mount: PX4 page source `holybro_x500v2_pixhawk6c.md`.
- HX711 clocking method: `robert-hh/hx711`, file `hx711_gpio.py`.

## Unchecked: frame and kit

| Claim | Where it is used | Check at |
| --- | --- | --- |
| Rail center-to-center spacing. Not found anywhere. `rail_spacing = 60` in the pod file is a placeholder | Lesson 3, `cad/payload_pod.scad` | Measure with calipers. Holybro X500 V2 documentation for a drawing |
| Two 10 mm rails, 250 mm long. Platform board has a 49 x 58 mm Raspberry Pi 4 hole pattern | Lesson 3 | [Holybro X500 V2 docs](https://docs.holybro.com/drone-development-kit/px4-development-kit-x500v2). From search results only |
| Frame structure weighs 610 g | Weight budget template, tutor prompt 1 | Holybro docs. From a retailer listing in search results. Weigh it |
| Kit motor is 920 KV. One PX4 page describing an earlier X500 V2 kit is reported to list 880 KV motors | All lessons, via AIRCRAFT.md | The label on your motors and the Holybro product page |
| No torque value published for the arm screws or other frame fasteners | Build Session A | Holybro docs or support. Until found, the lessons use "firm contact, do not crush, witness mark" |
| Whether the ESC to motor wires have connectors that can be swapped, or are soldered or sealed in the arm | Lesson 2 step 3, Build Session A step 9, fault picker card `phase-swap` | Look at your kit |
| Reversing motor direction in the ESC's settings (the kit ESCs are reported to run BLHeli_S firmware) | Build Session A step 9 | Holybro docs for the ESC, and ArduPilot's BLHeli passthrough page |
| Whether the kit propellers can physically be fitted to the wrong motor | Fault picker card `wrong-prop` | Look at your kit. The PX4 page says props and motors are color matched |
| Height under the rails with the landing gear fitted (a retailer lists 215 mm gear height) and free rail length for the pod | Lesson 3 | Measure |
| Whether the ESCs need calibration or a protocol setting before Motor Test percent means the same on all four | Lesson 2, Build Session A | [ArduPilot ESC calibration](https://ardupilot.org/copter/docs/esc-calibration.html). Module 4 owns this. If the ESC range changes later, repeat the thrust sweep's top steps |
| Mission Planner's Motor Test screen has a Duration field and a stop button in the current version | Lesson 2 | Open Mission Planner. The wiki text says a test runs five seconds |

## Unchecked: thrust data

| Claim | Where it is used | Check at |
| --- | --- | --- |
| Holybro publishes no thrust table for the 2216 920 KV motor with the 1045 propeller | Lesson 1 | Holybro product and docs pages |
| T-Motor AIR2216 II KV920 with T1045 at 16 V: 30% 210 g 23 W, 35% 259 g 30 W, 40% 309 g 37 W | Lesson 1 | [T-Motor store page](https://store.tmotor.com/goods.php?id=1220). From search results. A different maker's motor, guide only |
| 7.0 g/W at hover and 10 W for electronics | Lesson 1, `weight_budget.py` defaults | Your thrust stand and watt meter. These are guesses |
| Reasoned ranges in the tutor prompts (full thrust 800 to 1300 g, 6 to 9 g/W, printed and fiberglass coupon loads) | Tutor prompts 2 and 4 | Your own measurements. Not published data |

## Unchecked: electronics and pinouts

| Claim | Where it is used | Check at |
| --- | --- | --- |
| Pico physical pins: GP16 is pin 21, GP17 is pin 22, 3V3(OUT) is pin 36, GND is pin 38 | Lesson 2 diagram, `pico/main.py`, code README | [Raspberry Pi Pico pinout](https://datasheets.raspberrypi.com/pico/Pico-R3-A4-Pinout.pdf) |
| Load cell lead colors (red E+, black E-, white A-, green A+) and bolt sizes (M5 and M4) | Lesson 2 | [SparkFun TAL220B page](https://www.sparkfun.com/load-cell-5kg-straight-bar-tal220b.html) and its data sheet |
| The SparkFun HX711 board has separate VCC and VDD pins and runs at 3.3 V | Lesson 2 | SparkFun HX711 hookup guide |
| HX711 sleeps when its clock is high for more than 60 microseconds, and 25 pulses select channel A at gain 128 | `pico/hx711.py` | HX711 data sheet. Consistent with the robert-hh driver, which was read |
| `select.poll` on `sys.stdin` works on the Pico's USB serial in current MicroPython | `pico/main.py` | Run it. This file was not run on a Pico |

## Unchecked: payload dimensions

| Claim | Where it is used | Check at |
| --- | --- | --- |
| Pi 4 board 85 x 56 mm, holes 58 x 49 mm, first row 3.5 mm from the edge, M2.5 | `cad/payload_pod.scad` | [Pi 4 mechanical drawing](https://datasheets.raspberrypi.com/rpi4/raspberry-pi-4-mechanical-drawing.pdf) |
| Camera Module 3 holes 21 x 12.5 mm, M2, lens in line with one hole row, about 25 x 24 x 11.5 mm | `cad/payload_pod.scad` | [Camera Module 3 mechanical drawing](https://datasheets.raspberrypi.com/camera/camera-module-3-standard-mechanical-drawing.pdf) |
| BEC size 45 x 20 mm | `cad/payload_pod.scad` | Measure yours |
| The `payload_pod.scad` tray prints without supports and fits the parts | Lesson 3 | The file compiles in OpenSCAD with its placeholder dimensions (preview in `cad/payload_pod_preview.png`). It has not been printed or test-fitted. Enter your measured rail spacing, check the preview, and test-fit before flight |

## Unchecked: standards and rules cited in industry notes

| Claim | Where it is used | Check at |
| --- | --- | --- |
| AIAA S-120A covers mass properties control with growth allowances | Lesson 1 | AIAA standards catalog |
| UIUC Propeller Data Site publishes wind tunnel data for small propellers | Lesson 2 | [m-selig.ae.illinois.edu/props](https://m-selig.ae.illinois.edu/props/propDB.html) |
| SAE AS9102 is the first article inspection standard | Build Session A | SAE |
| FAA AC 21-26A covers quality systems for composite manufacture. CMH-17 covers composite allowables | Lessons 3 and 4 | FAA advisory circulars page, cmh17.org |
| ASTM D790 and D7264 are three-point bend methods for plastics and composites | Lesson 4 | ASTM |
| 14 CFR 25.303 sets a 1.5 factor of safety and 25.305 requires no detrimental permanent deformation at limit load | Build Session B | [eCFR Part 25](https://www.ecfr.gov/current/title-14/part-25) |
| Thread locker can crack some plastics | Lesson 3 | The technical data sheet for your thread locker |

## Design values chosen for this course, not looked up

These are the author's choices. Change them with a reason.

- 2 m minimum distance and 12 mm plywood shield for the thrust stand.
- 2 x takeoff weight for the static load test, 5 minutes held, 1 mm return.
- Center of gravity within 10 mm of the motor diagonal crossing.
- 60 g target for the payload pod.
- Remote ID module at least 50 mm from the M10 GPS.
- Coupon size 120 x 20 mm, span 100 mm, 250 g load steps.

## Finding for the course owner

With the template estimates (1847 g) and a guessed 7.0 g/W, hover time to the 30% reserve is about 11.3 minutes, under the 12 minutes MR-7 allows a flight to last. At the MR-8 limit of 2000 g it is about 10.5 minutes at the same grams per watt, and less in practice because grams per watt falls with load. MR-7, MR-8 and the single 5000 mAh pack may not all hold together. Lesson 1 makes the learner face this and Lesson 2 measures it. MISSION.md may need a shorter planned flight time.
