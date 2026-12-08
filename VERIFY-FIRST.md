# What was checked and what was not

This page is a status report, not a task list. On 2026-12-06 the course was checked against official sources, module by module, and the lessons were corrected. You are not expected to repeat that research. Where something could not be checked, the lessons cover it with a measurement, a label you read, or a ground test. This page tells you which steps those are, so you know not to skip them.

The full record is in each module's `TO-VERIFY.md`, in [faa-study/TO-VERIFY.md](faa-study/TO-VERIFY.md) and in [PARTS.md](PARTS.md).

## Counts by area

Counts are rows in the `TO-VERIFY.md` files. One row can cover several facts.

| Area | Confirmed | Corrected | Still unverified | Sources read | Record |
| --- | --- | --- | --- | --- | --- |
| Parts and prices | 19 prices | Whole list rebuilt | 40 prices are estimates | Adafruit and PiShop product pages, Holybro documentation, the FAA Remote ID compliance list. Most other sellers refuse automated requests | [PARTS.md](PARTS.md) |
| Wiring and pinouts | 50 | 16 | 43 | Holybro documentation, Raspberry Pi documentation files, ArduPilot hardware pages | Modules [1](module-1-electricity-wiring/TO-VERIFY.md), [2](module-2-sensing-payloads/TO-VERIFY.md), [3](module-3-propulsion-airframe/TO-VERIFY.md) |
| Autopilot settings | 48 | 25 | 19 | ArduPilot documentation, the Copter 4.7.3 source code, the MAVProxy source code, the MAVLink documentation | Modules [4](module-4-flight-control-autonomy/TO-VERIFY.md), [5](module-5-build-quality-test/TO-VERIFY.md) |
| Flight rules | 39 | 12 | 6 | The regulations as published in the eCFR, FAA pages and FAA documents | [faa-study](faa-study/TO-VERIFY.md) |
| Field permissions and field work | 21 | 12 | 32 | FAA pages, the eCFR, OpenDroneMap documentation. The Massachusetts state website could not be opened | Modules [0](module-0-setup/TO-VERIFY.md), [6](module-6-field-mission/TO-VERIFY.md) |
| NASA references | 33 | 19 | 12 | NASA standards and reports, the F Prime repository | Module [7](module-7-nasa-practice/TO-VERIFY.md) |
| Code | 223 tests pass, 5 skipped | | Never run on the real hardware | Tests on a laptop only, on 2026-12-06 | See "What has never been run" below |

The settings the lessons rely on are in one table in [AIRCRAFT.md](AIRCRAFT.md), with the firmware version they were read for (ArduPilot Copter 4.7.3).

## Could not be checked, and matters for safety or money

Each row names the step that covers it. Do that step with care and write the result in your build record.

| What could not be checked | Why it matters | The step that covers it |
| --- | --- | --- |
| Prices of the two Holybro boxes (frame kit, Pixhawk 6C set). The seller pages refuse automated requests | They are over a third of the budget | Order 1 in [PARTS.md](PARTS.md): price these two first. The reserve list there says when to stop (the two together above $505) |
| Pad names, pad order and supply voltage of your ExpressLRS receiver | Pad order differs between models. A wrong wire can destroy the receiver | [Module 1 Lesson 3](module-1-electricity-wiring/lesson-3-schematics.md), bench demo step 7: read the pads with a magnifier before you draw W8 |
| BEC pad names and its real output voltage | The BEC feeds the Pi. Too many volts destroys it | [Module 1 Build Session A](module-1-electricity-wiring/build-session-a.md): measure node N7 before the Pi is ever connected |
| Which contact of the spare XT30 socket is plus | Reversed power destroys the BEC | [Module 1 Build Session A](module-1-electricity-wiring/build-session-a.md): the continuity check before you solder W2-P1 |
| Voltage rating of the fuse and holder you receive | A fuse rated too low can fail to open safely | [Module 1 Lesson 2](module-1-electricity-wiring/lesson-2-power-and-batteries.md): read the rating on the fuse or its packet (32 V DC or more) |
| How the smoke stopper behaves with your loads | It is your protection at every first power-up | [Module 1 Build Session A](module-1-electricity-wiring/build-session-a.md): the N1 and N2 readings |
| That plug P-PI sits on the right Pi header pins | One pin off puts 5 V on a signal pin | [Module 2 Build Session A](module-2-sensing-payloads/build-session-a.md), step 1: the continuity check with the battery off |
| Motor KV and ESC type of the kit you receive | Thrust, current and flight time sums all assume 920 KV | [Module 3 Lesson 2](module-3-propulsion-airframe/lesson-2-thrust-stand.md): read the motor label. [Module 4 Lesson 1](module-4-flight-control-autonomy/lesson-1-autopilot-setup.md): read the ESC label |
| Load cell hole and thread sizes | Wrong bolts cost a second order | [Module 3 Lesson 2](module-3-propulsion-airframe/lesson-2-thrust-stand.md): measure the holes before you buy bolts |
| The 2 m distance and 12 mm plywood shield at the thrust stand | A propeller at full throttle can injure you. These are course choices, not from a standard | [Module 3 Lesson 2](module-3-propulsion-airframe/lesson-2-thrust-stand.md): treat both as a minimum |
| Thrust stand code on a real Pico | A dead readout wastes a session | [Module 3 Lesson 2](module-3-propulsion-airframe/lesson-2-thrust-stand.md): the bench check and calibration, before any propeller is fitted |
| Rail spacing, camera hole spacing and pod fit | A pod that does not fit wastes a print, and a loose pod can fall | [Module 3 Lesson 3](module-3-propulsion-airframe/lesson-3-structures.md): caliper measurements and the printed drill template, then a test fit |
| The battery monitor multiplier for your PM02 | Every battery failsafe depends on this reading | [Module 4 Lesson 1](module-4-flight-control-autonomy/lesson-1-autopilot-setup.md), step 5: compare with the multimeter and correct it |
| Whether the ground station failsafe still works with the MAVLink router on the Pi | If it does not, losing the laptop link does nothing | [Module 4 Lesson 4](module-4-flight-control-autonomy/lesson-4-onboard-autonomy.md), step 7: the timed props-off test |
| What your receiver sends when the radio link drops | The radio failsafe depends on it | [TC-03](module-5-build-quality-test/test-cards/TC-03-failsafes-ground.md): props off, on the ground |
| Torque for the frame and motor screws. Holybro publishes none | Loose screws shed parts. Overtight screws crush carbon | [Module 5 Lesson 2](module-5-build-quality-test/lesson-2-torque-weight-balance.md): the lever arm measurement on a spare joint |
| Cold weather battery limits. Vendor pages could not be opened | A cold pack sags and can trigger a failsafe early | [Go or no-go sheet](module-6-field-mission/templates/go-no-go.md): pack voltage after the first hover |
| State, town and landowner rules for the site | Flying without permission can bring a fine and loses the site | [Module 6 Lesson 1](module-6-field-mission/lesson-1-mission-planning.md): the written permission names the rule that applies |
| The exact FAA test fee. The FAA says "approximately $175" | Small budget risk | The test center's booking screen shows it before you pay |

## What has never been run

The tests pass on a laptop. None of the following has happened yet. Your first run is the real test, so plan time for it.

- **Module 4 scripts on ArduPilot SITL.** They were tested against a stand-in autopilot only. [Module 4 Lesson 2](module-4-flight-control-autonomy/lesson-2-simulation.md) is the first real run. The Module 2 payload logger was not run against SITL either.
- **Anything on a Raspberry Pi, a Pixhawk or a camera.** That includes the camera code in Module 2 and the thrust stand code on the Pico.
- **The MAVLink router service** ([mavlink-share.service](module-4-flight-control-autonomy/code/deploy/mavlink-share.service)). Its options were tried on a laptop, never on a Pi.
- **A real flight log through `log_summary.py`.** It was tested with a made-up log. [Module 5 Lesson 3](module-5-build-quality-test/lesson-3-test-cards.md) has you compare its numbers with a log viewer on your first real log.
- **The payload pod.** [payload_pod.scad](module-3-propulsion-airframe/cad/payload_pod.scad) has never been printed.
- **Module 7 on the Pi.** The F Prime cross-compile was not run, and three components are designs only. Do not fly this software.

## Decisions that are still yours

- **Applying the wildlife limits.** The mission is chosen and needs nobody's confirmation. MR-3 and MR-10 in [MISSION.md](MISSION.md) are conservative starting values. You apply them yourself by looking at the site before every flight. If someone who knows the site gives you stricter limits, use theirs.
- **Whether to trust the research behind the mission.** The research sources in [MISSION.md](MISSION.md) were read as search summaries only, not as full pages. The claim that Massachusetts state parks (DCR) land needs a special use permit for takeoff and landing comes from secondary sources. Open each source yourself before you cite it or rely on it.
- **The site and its written permission.** That includes state and local rules, which only the office that manages the land can settle.
- **The budget margin.** The expected total is $1,839.19, which is $39.19 over the $1,800 ceiling. The range is $1,568.76 to $2,211.13, because 40 of 59 prices are estimates. The reserve list in [PARTS.md](PARTS.md) says where to save first. It never saves on the safety rows.

## Modules 8 to 11

Written on 2026-12-07. Their tests pass, but:

- **Nothing was run on real hardware**: no Meshtastic radio, no lidar rangefinder, no glider.
- **Every price is an estimate.** Read the seller's page before you order.
- **Module 9**: no board's FCC certification was checked. Lesson 2 has you read the FCC ID off each board. Transmit power and weights are measured by you, not taken from the lessons.
- **Module 10**: the lidar's supply voltage and wire colors came from the PX4 project's documentation, not the maker's. Lesson 1 has you read the datasheet and use the meter before connecting it. The research papers were read as search summaries.
- **Module 11**: every claim about a state, force or organization was read as a search summary, except one NASA page. Lessons 1 and 2 have you open each source before you rely on it. Brazil's drone rules and the US export control history were also summaries only. Nothing in that module is legal advice.
- **Module 8**: treating a hand-thrown balsa glider as outside Part 107 is the course's reading. No FAA page was found that names it.

## Space track

Written on 2026-12-08. The tests pass, but:

- **Nothing was run on real hardware.** No rocket was flown, no radio or receiver was used, no rover was built.
- **Every price is an estimate.** Most seller pages could not be opened.
- **Space 1**: the published orbit figures the code is checked against are listed in its TO-VERIFY.md with where each was read.
- **Space 2**: the NAR safety code was read in a 2012 reprint, not on nar.org. The club (CMASS), its schedule and fees, and the Massachusetts rules (M.G.L. c.148 s.9A, 527 CMR 1.00) were read as search summaries. Whether your town needs a launch permit is unknown: ask the club. The stability equations were not checked against their original source, and no simulation was compared with a real flight. Motor maximum liftoff weights are read by you from the maker's sheet. The capstone: 14 CFR 101.22 was read at the source (125 g of propellant and 1,500 g at liftoff for a model rocket). Ten motors stay under that only with 18 mm motors of class C or smaller, and ten C motors sit close to the propellant limit, so you add up the package figures yourself. The high power thresholds, NFPA 1122 and 1127, and the standoff distance for clusters were not read at the source: ask the range safety officer.
- **Space 3**: the satellite target (Meteor-M N2-4 on 137.9 MHz) was confirmed only from one hobbyist's repository. Lesson 4 Step 1 has you check the satellite's current state before every attempt. No board's FCC certification was checked.
- **Space 4**: the wiring was written from documentation, not from a built rover. The lessons have you measure before you connect.
- **Videos**: every video link came from search results and none was played. A link may be dead or off topic.
