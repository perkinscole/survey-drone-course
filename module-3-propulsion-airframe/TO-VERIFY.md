# To verify: Module 3

Written 2026-12-06 without web access to most sources. Re-checked the same day with the network open: each item was read on the source named, and the lessons and code were corrected where they differed. You do not need to repeat these checks. Measurements the lessons ask for are still yours to take.

## Confirmed (read on the source, 2026-12-06)

| Claim | Source |
| --- | --- |
| ArduPilot QUAD X: motor 1 front right CCW (test A), 2 rear left CCW (C), 3 front left CW (D), 4 rear right CW (B). Motor Test starts front right and goes clockwise. Props off. Raise to 10% then 15% if no motor turns. Swapping two motor leads reverses a motor | https://ardupilot.org/copter/docs/connect-escs-and-motors.html and its QUAD X drawing |
| Holybro draws the same four motor positions and directions for this board | https://docs.holybro.com/autopilot/pixhawk-6c/sample-wiring-diagram |
| Kit motor is 2216 KV920, four fitted, with XT30 plugs. ESCs are BLHeli S 20 A. Six 1045 propellers. Recommended battery 4S 2000 to 5000 mAh | https://docs.holybro.com/drone-development-kit/px4-development-kit-x500v2 |
| Frame weight 610 g. Two 10 mm rails, 250 mm long. Landing gear height 215 mm. Platform board has mounting holes for a Raspberry Pi 4. Wheelbase 500 mm | Same page |
| Propellers attach by twisting the hub onto the motor's threaded shaft, with a clip-on retainer. The guide says the twist direction depends on the thread | https://docs.holybro.com/drone-development-kit/px4-development-kit-x500v2/propeller-retainer-installation-guide |
| Pico physical pins: GP16 is pin 21, GP17 is pin 22, 3V3(OUT) is pin 36, GND is pin 38 | https://github.com/raspberrypi/documentation/blob/develop/documentation/asciidoc/microcontrollers/pico-series/images/pico-pinout.svg and `about_pico.adoc` in the same folder tree |
| Pi hole pattern 58 x 49 mm, holes 3.5 mm from the edges, M2.5, board width 56 mm | https://github.com/raspberrypi/hats/blob/master/hat-board-mechanical.pdf |
| Camera Module 3: 4608 x 2592 pixels, 1.4 micrometer pixels, 4.74 mm focal length, about 25 x 24 x 11.5 mm, same board size and hole positions as Camera Module 2 | https://github.com/raspberrypi/documentation/tree/develop/documentation/asciidoc/accessories/camera (`hardware-specification.adoc`, `mechanical-drawings.adoc`) |
| Usual load cell colors: red E+, black E-, white and green on A- and A+. HX711 channel A has gain 64 or 128. The SparkFun board design has a split analog and digital supply | https://www.adafruit.com/product/5974 |
| 14 CFR 25.303: factor of safety 1.5 on limit load. 25.305: limit loads without detrimental permanent deformation | eCFR, title 14, sections 25.303 and 25.305, as of 2026-12-03 |
| FAA AC 21-26A is titled Quality Control for the Manufacture of Composite Structures | https://www.faa.gov/regulations_policies/advisory_circulars/ |
| `payload_pod.scad` compiles in OpenSCAD 2021.01 with its default values. The preview image was regenerated | Compiled here |
| Read earlier from source repositories and unchanged: `FRAME_CLASS` 1 and `FRAME_TYPE` 1, Motor Test timeout and radio calibration requirement, `MOT_THST_EXPO`, X500 V2 assembly order with 16 arm screws, HX711 clocking method | ArduPilot, PX4 and robert-hh repositories |

## Corrected (the course said something else)

| What changed | Where | Source |
| --- | --- | --- |
| "PX4 numbers motors differently" was wrong for this frame. Holybro's diagram and ArduPilot's QUAD X agree on all four positions and directions | Build Session A | Holybro sample wiring diagram, ArduPilot page |
| The 610 g frame weight is Holybro's own figure, not a retailer's | Weight budget template, tutor prompt 1, Lesson 1 | Holybro X500 V2 page |
| The propeller attachment is now described (threaded hub with retainer), with a tug check before the first run | Lesson 2 step 4 | Holybro retainer guide |
| Reversing a motor in the ESC settings: Holybro documents this only for its Tekko ESCs. The session now says to stop and ask Holybro before trying it on the kit ESC | Build Session A step 9 | https://docs.holybro.com/esc/motor-direction-setup-in-px4-and-ardupilot |
| Pico pin numbers and the Pi hole pattern are no longer marked as from memory | `code/README.md`, `cad/payload_pod.scad`, Lesson 3 | Sources above |

## Still unverified

Each of these is covered by a step where you measure or look at the part.

| Claim | Why it is open | What covers it |
| --- | --- | --- |
| Rail center-to-center spacing. `rail_spacing = 60` in the pod file is a placeholder | Holybro gives rail diameter and length only. The frame's 3D file could not be downloaded | Lesson 3 step 1: calipers, then the pod file |
| Whether your motors are 920 KV. 880 KV motors have been reported in some kits | Holybro's page says KV920 | Read the label on each motor in Lesson 2 before the sweep. The thrust stand measures what matters either way |
| Torque for the arm screws | Holybro's pages give none | Build Session A: firm contact, no crushing, witness marks |
| Whether the ESC to motor wires can be swapped, and whether a wrong-direction propeller can be fitted | Not stated by Holybro | Look at your kit. The fault picker skips cards your kit cannot do |
| Camera Module 3 hole spacing 21 x 12.5 mm and lens position | The drawing is on a site that could not be opened | Lesson 3 step 4: the printed drill template |
| Pi 4 board length 85 mm, BEC size 45 x 20 mm | Not on the HAT drawing | Lesson 3 step 2: calipers |
| Load cell lead colors and bolt sizes for the Adafruit 5 kg load cell (product 4541), which PARTS.md now buys in place of the SparkFun TAL220B | The Adafruit page gives no hole or thread sizes. The HX711 page states the usual colors | Lesson 2 "You need": measure the holes before buying bolts. Stage 1 step 5: press the bar and watch `raw` change. A wrong pair does no damage at 3.3 V |
| HX711 sleep time and the 25 pulse rule | Data sheet not opened. Matches the robert-hh driver | The bench check and calibration in Lesson 2 |
| `select.poll` on `sys.stdin` on the Pico | Not run on a Pico | Run it. The bench check shows at once if commands are ignored |
| ESC calibration need before Motor Test | ArduPilot says most ESCs need calibration and that it varies by brand | Module 4 owns this. Repeat the top sweep steps if the range changes |
| Mission Planner Motor Test field names | Not opened | The wiki says a test runs five seconds |
| T-Motor AIR2216 II thrust rows, 7.0 g/W, 10 W electronics, tutor ranges | Maker's store blocked, or guesses | Your thrust stand |
| AIAA S-120A, UIUC propeller site, SAE AS9102, CMH-17, ASTM D790 and D7264, thread locker on plastics | Not opened | Industry notes only |
| The pod prints without supports and fits | Never printed | Drill template first, then a test fit before flight |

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
