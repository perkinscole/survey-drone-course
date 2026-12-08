# Lesson 3: Test cards: ground test, hover test and expanding the flight envelope one step at a time

**Goal:** understand what a test card is, read a flight log against stated limits, and complete the four cards that need no flight: TC-01 to TC-04.

**Mission requirements served:** MR-7 (flight time with 30% reserve is proven by TC-06, not assumed), MR-3 (60 m is reached in steps), MR-9 and MR-11 (limits and legal gate are preconditions on every flight card), MR-10 (test flights stay away from wildlife).

**You need**

- The aircraft, props off, one charged battery, cell checker, smoke stopper
- Laptop with Mission Planner or QGroundControl, SITL, Python 3 with pymavlink
- Transmitter, telemetry radio
- The saved parameter baseline file from Module 4
- A way to hold the aircraft down for the motor run: two sandbags or straps over the landing gear onto a heavy board
- The cards in [test-cards/](test-cards/README.md), copied to `build-record/test-cards/`
- [code/log_summary.py](code/log_summary.py)

> **Safety check.** Do the power check in [SAFETY.md](../SAFETY.md) before connecting a battery. Props off.

## 1. On the job (3 min)

A flight test team has a new aircraft that hovers well. The schedule says fly the full mission tomorrow. The test lead says no: the card for today is a five minute hover, and the card after that depends on what today's log shows. On the hover the battery sags more than predicted. They find a high resistance connector on the ground, not at 60 m over a marsh.

## 2. Concept (12 min)

A **test card** is one page that controls one test. It is written before the test. Its parts:

- **Objective**: the one question the test answers.
- **Configuration**: exactly what is being tested. Firmware version, parameter file, takeoff weight, battery ID.
- **Preconditions**: what must already be true. Earlier cards passed, weather inside limits, legal gate met.
- **Steps**: numbered, one action each.
- **Expected result**: a number or behavior with a range, **written first**. If you write it after, your memory bends it to fit what you saw.
- **Limits and knock-it-off criteria**: the conditions that end the test at once, and what you do. "Knock it off" is the flight test call to stop. Decide these at a desk, because you decide badly with an aircraft in the air.
- **Actual result**, **deviations**, **go or no-go** for the next card, and **sign-off**.

**Build-up** means each test adds one new thing to what the last test proved. The order here: power on the ground, motors with props off, failsafes on the ground, the whole sequence in SITL, a low hover, a long hover, slow movement, height in steps to 60 m, return to launch (RTL) on a switch, the geofence at a small radius, then the survey pattern at reduced size. A card that fails sends you back down the staircase, never up.

The **flight envelope** is the set of conditions the aircraft has been shown to handle: heights, speeds, winds, durations. You expand it one edge at a time. A flight outside it is an experiment.

**The log is the evidence.** ArduPilot records a dataflash log on the autopilot's SD card for every armed flight. After each card you check four things against published guidance:

| Check | Log message and field | Guidance |
| --- | --- | --- |
| Vibration | VIBE: VibeX, VibeY, VibeZ | Below 30 m/s/s normally acceptable. Above 60 nearly always a problem |
| Clipping | VIBE: Clip | Zero is good |
| Battery | BAT: Volt, Curr | Stay above the 14.0 V land-now level under load |
| Hover throttle | CTUN: ThO | Usually 0.2 to 0.6. Your design target is 0.50 or less |
| GPS | GPS: NSats, HDop | HDop below 1.5 is very good, over 2.0 suspect. Below 12 satellites is bad |

![Build-up test sequence](diagrams/l3-build-up.svg)

**Picture it.** Think of walking out onto a frozen pond. You start at the bank and take one step beyond ice you have already stood on, never ten. The ice you have stood on is the flight envelope, each new step is the next test card, and the bank is the ground tests and SITL. Before you step you decide that any cracking sound means you go back toward the bank, which is the knock-it-off criterion written at a desk. Where the picture breaks: ice has one edge to push out, while the envelope has several (height, speed, wind, duration), and standing safely on one says nothing about the others.

## 3. Bench demo (20 min)

A simulated flight, run from a card, then read from its log. This is TC-04 in small.

**Stage 1: read a card and write an expectation (5 min).**

![Parts of a test card](diagrams/l3-demo-1-test-card.svg)

1. Open your copy of [TC-05](test-cards/TC-05-first-low-hover.md). Read every section.
2. Fill in the configuration block from your records: firmware version, parameter file name, takeoff weight from Lesson 2.
3. Find the blanks marked "from your Module 3 data". Fill in your predicted hover current and hover throttle now, in ink.

**Stage 2: fly it in SITL and read the log (15 min).**

![What to look at in the log](diagrams/l3-demo-2-log-traces.svg)

1. Start SITL with your Module 4 setup and load the same parameter baseline.
2. Fly TC-05's steps exactly as written: arm, climb to 2 m, hold 60 seconds, land, disarm.
3. Find the SITL dataflash log (a `.BIN` file in the SITL `logs` folder). Run `python3 code/log_summary.py path/to/log.BIN`.
4. Open the same log in Mission Planner (Dataflash logs, review a log) or another viewer. Plot VIBE.VibeZ, BAT.Volt, CTUN.ThO. Find each number the script printed on the plot. If they disagree, the script is wrong until shown otherwise: it is untested against real logs. Note the disagreement in `code/README.md`.
5. SITL vibration and battery numbers come from a model, not your airframe. The point of this stage is the routine: card, flight, log, numbers, decision.
6. Finish the `TODO(learner)` in `check_mr7()` and run the tests.

## 4. Build task (35 min)

Run the ground cards on the real aircraft. Props stay off for all of them. Write actual results on your copies as you go.

**TC-01 Ground power and configuration (10 min).** Follow [the card](test-cards/TC-01-ground-power.md). It powers up through the smoke stopper, compares every parameter against the saved baseline, and checks voltage calibration against the multimeter.

**TC-02 Motor run, props off (10 min).** Follow [the card](test-cards/TC-02-motor-run-props-off.md). Aircraft held down. Motor order and direction against the Lesson 2 diagram, each motor run alone, then all four for 60 seconds. Feel each motor and ESC for heat afterward. Download the log and check VIBE with props off as a baseline.

**TC-03 Failsafes on the ground (10 min).** Follow [the card](test-cards/TC-03-failsafes-ground.md). Radio loss with the transmitter switched off, the RTL switch changing the reported mode, battery failsafe settings read back, fence enabled.

**TC-04 SITL rehearsal (5 min now, the rest as carry over).** [The card](test-cards/TC-04-sitl-rehearsal.md) flies TC-05 to TC-11 in the simulator. You flew TC-05 in the demo. Fly as many more as time allows and schedule the rest before Build Session B. No card is flown outdoors until its SITL line is signed. That is design rule 3.

Then choose your Lesson 4 study design and start anything that needs a day of lead time.

**Definition of done**

- TC-01, TC-02 and TC-03 each have an actual result, a log file name where one applies, and a go or no-go.
- The parameter comparison in TC-01 shows zero unexplained differences from the baseline.
- TC-02 shows all four motors in the correct position and direction, and no motor or ESC too hot to hold a finger on after the 60 second run.
- TC-04 has at least the TC-05 line signed, with dates planned for the rest.

## 5. Predict and explain (10 min)

Before TC-02, write down:

1. The pack voltage you expect to read at rest, and how far it will drop with all four motors running props off at the card's throttle setting.
2. The props-off VibeZ level you expect: closer to 1, 10 or 30 m/s/s.
3. What the ground station will show, and what the motors will do, when you switch the transmitter off in TC-03 with the aircraft armed on the ground in Stabilize at zero throttle.

Run the cards, compare, then explain aloud to the tutor prompt in [tutor/lesson-3.md](tutor/lesson-3.md) why TC-06 comes before TC-08 and what would make you call knock it off in TC-05.

## 6. Industry note (5 min)

Flight test organizations publish their method. The FAA's handbook for amateur-built aircraft flight testing, AC 90-89C, describes a planned, written program and recommends flight test cards that set out the procedure and record the data. Test cards with knock-it-off criteria, a briefing before and a debrief after are standard in professional flight test. Log review after a flight is often done by a person paging through plots, and it gets skipped when the flight felt fine.

**One way it could be better:** automated log checks after every flight, run before the next battery goes in. The script flags any limit crossed and trends the numbers flight by flight, so slow changes such as rising vibration show up before they matter. `log_summary.py` is the seed of that. ArduPilot's own documentation points to several log analysis tools.

## 7. Log entry (5 min)

- BUILD_LOG.md: one line (what a ground card caught, and the fix) and one photo.
- PROGRESS.md: the row for Module 5 Lesson 3 with the go or no-go of TC-01 to TC-03 and which study design you chose.
- `build-record/flight-log.csv`: one row for TC-02, because a battery powered the motors.

### Sources

Opened on ardupilot.org on 2026-12-06. The current stable release that day was Copter 4.7.3:

- [ArduPilot: Measuring Vibration](https://ardupilot.org/copter/docs/common-measuring-vibration.html). The 30 and 60 m/s/s levels and the clipping guidance.
- [ArduPilot: Diagnosing problems using Logs](https://ardupilot.org/copter/docs/common-diagnosing-problems-using-logs.html). GPS HDop and NSats guidance, board voltage (POWR.Vcc variations of 0.10 to 0.15 V are normal), ERR messages.
- [ArduPilot Copter: Setting Hover Throttle](https://ardupilot.org/copter/docs/ac_throttlemid.html). CTUN.ThO and the usual 0.2 to 0.6 range.
- [ArduPilot Copter: Onboard Message Log Messages](https://ardupilot.org/copter/docs/logmessages.html). Field names and units (VIBE, BAT, CTUN, GPS, POWR, ATT, ERR). BAT.CurrTot is in mAh.
- [ArduPilot: Downloading and Analyzing Data Logs in Mission Planner](https://ardupilot.org/copter/docs/common-downloading-and-analyzing-data-logs-in-mission-planner.html).
- [ArduPilot Copter: Radio Failsafe](https://ardupilot.org/copter/docs/radio-failsafe.html), [Battery Failsafe](https://ardupilot.org/copter/docs/failsafe-battery.html), [Fences](https://ardupilot.org/copter/docs/common-geofencing-landing-page.html) (fence parameters, what each flight mode does at a fence, the backup fence 20 m further out), [Cylindrical Fence](https://ardupilot.org/copter/docs/common-ac2_simple_geofence.html), [RTL Mode](https://ardupilot.org/copter/docs/rtl-mode.html), [Auxiliary Functions](https://ardupilot.org/copter/docs/common-auxiliary-functions.html).

- [ArduPilot Copter 4.7.3: complete parameter list](https://ardupilot.org/copter/docs/parameters-Copter-stable-V4.7.3.html). Names, units and ranges of every parameter on the test cards. The unversioned page `parameters.html` shows the development release. `RTL_ALT_M` is in meters on Copter 4.7 and later (`RTL_ALT` in centimeters on 4.6 and earlier), `FENCE_RADIUS` runs from 30 to 10000 m.
- [FAA AC 90-89C, Amateur-Built Aircraft and Ultralight Flight Testing Handbook](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_90-89C.pdf), dated 2/14/23. Opened 2026-12-06. Chapter 2 says the flight test plan should contain flight test cards and shows a sample card. It is written for crewed amateur-built aircraft. Only its test method is borrowed here.
