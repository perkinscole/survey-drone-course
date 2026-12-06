# Verify first

The writers of this course could not open official FAA, NASA, ArduPilot or manufacturer pages. This is the short list of unchecked items that could damage parts, break a rule, hurt someone or waste money. It is ordered by when you need each one.

Tick a box only after you have read the official page or taken the measurement yourself. If what you find differs from the course, fix the lesson and note it in [BUILD_LOG.md](BUILD_LOG.md). The full lists are in [PARTS.md](PARTS.md) and in each module's `TO-VERIFY.md`.

## Before ordering parts

- [ ] No price, stock level or part number in the parts list was checked on a product page. Open every link first. The list is already over the $1,800 ceiling. See [PARTS.md](PARTS.md).
- [ ] Buy the Holybro X500 V2 **ARF Kit**, not the bare Frame Kit. The Frame Kit has no motors or ESCs. Read the motor label when it arrives: it should say 920 KV. See [PARTS.md](PARTS.md) and [module-3-propulsion-airframe/TO-VERIFY.md](module-3-propulsion-airframe/TO-VERIFY.md).
- [ ] Check that the Pixhawk 6C set with the PM02 power module and M10 GPS can still be bought. If it cannot, AIRCRAFT.md needs a new autopilot before Module 1. See [PARTS.md](PARTS.md).
- [ ] Look up the Remote ID module on the FAA Declaration of Compliance list by maker and model, before you buy and again before you register. A module that is not on the list does not make the aircraft legal. See [PARTS.md](PARTS.md) and [module-0-setup/TO-VERIFY.md](module-0-setup/TO-VERIFY.md).
- [ ] Confirm the PM02 input range covers a 4S pack (16.8 V full), and that its connector is XT60. See [PARTS.md](PARTS.md).
- [ ] Confirm the 5 V regulator (BEC) accepts 16.8 V in and gives 3 A continuous out. Check any substitute for both. See [PARTS.md](PARTS.md).
- [ ] If you cannot find a 4S 5000 mAh XT60 pack and buy a different capacity, the 1C charge current in SAFETY.md and the 1,500 mAh reserve in Module 4 change with it. See [PARTS.md](PARTS.md).
- [ ] Stay with the Raspberry Pi 4. A Pi 5 needs a different camera cable and more current than W2 is sized for. See [PARTS.md](PARTS.md).
- [ ] Confirm the JST-GH housing part numbers, and that your 28 AWG wire fits the contact. The course uses factory-crimped leads to avoid this. See [module-1-electricity-wiring/TO-VERIFY.md](module-1-electricity-wiring/TO-VERIFY.md).
- [ ] The torque driver range in the parts list is a guess, and no maker's torque value was found. Do not buy it until you have read Module 5 Lesson 2. See [module-5-build-quality-test/TO-VERIFY.md](module-5-build-quality-test/TO-VERIFY.md).
- [ ] The FAA test fee (about $175) and registration fee ($5) come from training sites, not the FAA. See [faa-study/TO-VERIFY.md](faa-study/TO-VERIFY.md).
- [ ] Do not order mission-specific parts until a biologist or land manager has confirmed the mission and you know you can get permission to fly a site. See [MISSION.md](MISSION.md) and [module-0-setup/mission-brief.md](module-0-setup/mission-brief.md).

## Before Module 1 wiring

- [ ] **Pixhawk 6C TELEM2 and TELEM3 pinouts**, and which end of the socket is pin 1, on Holybro's pinout page. The course assumes pin 1 is 5 V, pin 2 TX, pin 3 RX, pin 6 ground, and that TELEM3 matches TELEM2. Nobody opened the page. See [module-1-electricity-wiring/TO-VERIFY.md](module-1-electricity-wiring/TO-VERIFY.md) and [Lesson 3](module-1-electricity-wiring/lesson-3-schematics.md).
- [ ] **Raspberry Pi header**: pins 2 and 4 are 5 V, pins 6 and 14 are ground, pin 8 is TXD, pin 10 is RXD, and no GPIO pin tolerates 5 V. Check the diagram on raspberrypi.com with the board in your hand. See [module-1-electricity-wiring/TO-VERIFY.md](module-1-electricity-wiring/TO-VERIFY.md).
- [ ] **W3 carries no 5 V wire.** The Pi's 5 V pin and the Pixhawk's 5 V pin must never be joined. See [AIRCRAFT.md](AIRCRAFT.md) and [Module 2 Lesson 4](module-2-sensing-payloads/lesson-4-position-stamped-logging.md).
- [ ] **ExpressLRS receiver pads**: names, order, that it runs from 5 V and that its serial pins are 3.3 V. Pad order differs between models. See [module-1-electricity-wiring/TO-VERIFY.md](module-1-electricity-wiring/TO-VERIFY.md).
- [ ] **BEC pads and output voltage** on the maker's page. Measure the output before the Pi is ever connected to it. See [module-1-electricity-wiring/TO-VERIFY.md](module-1-electricity-wiring/TO-VERIFY.md).
- [ ] **Where W2 taps the power distribution board.** AIRCRAFT.md leaves it open. You find it on the board in [Build Session A](module-1-electricity-wiring/build-session-a.md) and record it.
- [ ] The fuse and its holder are rated 32 V DC or more, and the fuse is 3 A. See [module-1-electricity-wiring/TO-VERIFY.md](module-1-electricity-wiring/TO-VERIFY.md).
- [ ] The 0.1 inch contacts on the Pi plug are rated for the current W2 puts through one contact (about 1.3 A in the course sums). See [module-1-electricity-wiring/TO-VERIFY.md](module-1-electricity-wiring/TO-VERIFY.md).
- [ ] The crimp pull-test values in Lesson 4 are course numbers, not from a standard. See [module-1-electricity-wiring/TO-VERIFY.md](module-1-electricity-wiring/TO-VERIFY.md).

## Before first power-up

- [ ] Charger set to LiPo, 4S, 1C or less, balance lead connected, pack in the metal box. See [SAFETY.md](SAFETY.md).
- [ ] The smoke stopper is in line, and you know how it behaves with your loads. Its behavior was not checked on a product page. See [module-1-electricity-wiring/TO-VERIFY.md](module-1-electricity-wiring/TO-VERIFY.md).
- [ ] The power module settings in Module 4 Lesson 1 (`BATT_VOLT_MULT` 18.182, `BATT_AMP_PERVLT` 36.364) are sample values. Confirm them for the PM02, then compare the reading with your multimeter. Every battery failsafe depends on this reading. See [module-4-flight-control-autonomy/TO-VERIFY.md](module-4-flight-control-autonomy/TO-VERIFY.md).
- [ ] On the ArduPilot Pixhawk 6C page: TELEM3 is SERIAL5, and `SERIAL5_PROTOCOL` 23 is the setting for the receiver. Forum posts disagree on the port. See [PARTS.md](PARTS.md) and [module-4-flight-control-autonomy/TO-VERIFY.md](module-4-flight-control-autonomy/TO-VERIFY.md).
- [ ] Thrust stand: the Pico pin numbers were written from memory, and the code was never run on a Pico. Check the official pinout before wiring. See [module-3-propulsion-airframe/TO-VERIFY.md](module-3-propulsion-airframe/TO-VERIFY.md) and [the code README](module-3-propulsion-airframe/code/README.md).
- [ ] Thrust stand: the 2 m distance and the 12 mm plywood shield are course choices, not from a standard. A propeller at full throttle can injure you. Treat them as a minimum. See [module-3-propulsion-airframe/TO-VERIFY.md](module-3-propulsion-airframe/TO-VERIFY.md).
- [ ] Whether the kit ESCs need calibration before motor test percentages mean the same on all four motors. See [module-3-propulsion-airframe/TO-VERIFY.md](module-3-propulsion-airframe/TO-VERIFY.md).
- [ ] No published torque value was found for the frame or motor screws, and how the kit propellers lock on was not confirmed. See [module-5-build-quality-test/TO-VERIFY.md](module-5-build-quality-test/TO-VERIFY.md).

## Before first flight

- [ ] Every Part 107, Part 48 and Part 89 rule in the course is a paraphrase from memory or search results. Read each one on eCFR before you rely on it. See [faa-study/TO-VERIFY.md](faa-study/TO-VERIFY.md) and [faa-study/rules-for-this-mission.md](faa-study/rules-for-this-mission.md).
- [ ] Certificate held, aircraft registered and marked, Remote ID module serial number on the registration and seen broadcasting, written permission for the field. See [SAFETY.md](SAFETY.md).
- [ ] Failsafe parameter names and values on ardupilot.org for your firmware version: `FS_THR_ENABLE`, `FS_GCS_ENABLE`, `BATT_LOW_VOLT`, `BATT_CRT_VOLT`, `BATT_LOW_MAH`, `BATT_FS_LOW_ACT`, `BATT_FS_CRT_ACT` and the `FENCE_` set. See [module-4-flight-control-autonomy/TO-VERIFY.md](module-4-flight-control-autonomy/TO-VERIFY.md).
- [ ] The return height parameter changed name and unit between releases (`RTL_ALT` in centimeters, `RTL_ALT_M` in meters). A wrong unit gives a return height 100 times off. See [module-5-build-quality-test/TO-VERIFY.md](module-5-build-quality-test/TO-VERIFY.md).
- [ ] The ExpressLRS receiver's own failsafe setting: what it sends when the link drops. Prove it with the props-off ground test in [TC-03](module-5-build-quality-test/test-cards/TC-03-failsafes-ground.md).
- [ ] The 14.4 V low battery level is a course starting value. Check it against your Module 3 thrust stand data and your first hover logs. See [Module 4 Lesson 3](module-4-flight-control-autonomy/lesson-3-tuning-failsafes.md).
- [ ] How the fence behaves in Loiter and in AltHold on your firmware was not confirmed. See [module-5-build-quality-test/TO-VERIFY.md](module-5-build-quality-test/TO-VERIFY.md).
- [ ] The writers never ran ArduPilot SITL. The Module 4 scripts were tested only against a stand-in autopilot. Your first SITL runs are the real test of them. See [module-4-flight-control-autonomy/TO-VERIFY.md](module-4-flight-control-autonomy/TO-VERIFY.md).
- [ ] If the Module 4 first flights were deferred, Module 5 sets the order: M4-A is flown with TC-05, and M4-B waits until TC-10 has passed. See [the test card list](module-5-build-quality-test/test-cards/README.md).
- [ ] The payload logger and the Module 4 detector share the autopilot link through a MAVLink router ([mavlink-share.service](module-4-flight-control-autonomy/code/deploy/mavlink-share.service)). That was tested on a laptop against a stand-in autopilot only. Prove it on the Pi with props off before you enable the detector in flight: both services running, the logger still writing rows, and the detector reporting mode switch changes. See [Module 4 Lesson 4](module-4-flight-control-autonomy/lesson-4-onboard-autonomy.md).

## Before the survey

- [ ] The wildlife limits in MR-3 and MR-10 are placeholders written without a biologist. Get them confirmed or replaced in writing. See [MISSION.md](MISSION.md) and [Module 6 Lesson 1](module-6-field-mission/lesson-1-mission-planning.md).
- [ ] Land rules for the site. State, town, land trust and federal rules were not looked up. The Massachusetts notes are from secondary sites that disagree. Ask the office that manages the land. See [module-6-field-mission/TO-VERIFY.md](module-6-field-mission/TO-VERIFY.md) and [module-0-setup/TO-VERIFY.md](module-0-setup/TO-VERIFY.md).
- [ ] The safety event reporting rule (14 CFR 107.9: 10 days, and what counts) and the separate NTSB duty were not read at the source. See [module-6-field-mission/TO-VERIFY.md](module-6-field-mission/TO-VERIFY.md).
- [ ] Airspace authorization for the site, if it is controlled airspace, through LAANC or FAADroneZone. Lead times can be long. See [faa-study/TO-VERIFY.md](faa-study/TO-VERIFY.md).
- [ ] The cold weather battery rules come from vendor summaries. The pack limits on the go or no-go sheet (16.6 V, cells within 0.05 V) are starting values. Replace them with your Module 5 numbers. See [the go or no-go sheet](module-6-field-mission/templates/go-no-go.md).
- [ ] The photo footprint is about 82 m x 46 m. The Module 4 grid tool plans with 81 m, rounded down, and Module 6 uses 28 m line spacing. Check the real overlap with `check_coverage.py` on the rehearsal flight before the survey. See [Module 6 Lesson 2](module-6-field-mission/lesson-2-flying-the-survey.md).
- [ ] The payload logger writes `photos.csv`. The Module 6 scripts expect a copy named `flight.csv` with the photos in a `photos` folder. Try the copy step on the rehearsal data first. See [the Module 6 code README](module-6-field-mission/code/README.md).

## Stretch module

- [ ] Which revision of NASA-STD-8739.4 is current, and its crimp pull-force and tie spacing tables. The lessons cite no clause numbers. Take acceptance numbers from the standard itself. See [module-7-nasa-practice/TO-VERIFY.md](module-7-nasa-practice/TO-VERIFY.md).
- [ ] Never pull-test a cable that will fly. Use sample crimps only. See [Build Session 3A](module-7-nasa-practice/build-session-3a.md).
- [ ] Nothing in Module 7 was run on a Raspberry Pi, against SITL or against a Pixhawk. Three F Prime components are designs only. Plan extra sessions and do not fly this software. See [module-7-nasa-practice/TO-VERIFY.md](module-7-nasa-practice/TO-VERIFY.md).
- [ ] Stop the Python logger service before starting F Prime on the Pi. Start it again and run the Module 2 link check before the aircraft flies another survey. See [Build Session 4B](module-7-nasa-practice/build-session-4b.md).
