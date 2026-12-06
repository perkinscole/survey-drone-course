# Module 5: Build quality and test

Weeks 9 to 10. Six sessions of 90 minutes.

**Gap this module closes:** inspection, traceability and step-by-step testing separate a hobby build from an aircraft.

## Outcome

You can build and test to a standard that someone else could inspect. That means: a written instruction for the work, a record of who checked what against which drawing, a record of every part by serial number, a signed torque sheet, a weight and balance sheet, and a series of test cards that each say what you expected before you tested.

## What gets built

- An **inspection-ready aircraft**: every structural fastener torqued and striped, every mismatch between the aircraft and its drawings written up and closed, center of gravity measured and set.
- A **build record** that proves it: work instruction, conformity inspection, nonconformance reports, parts traceability table, torque sign-off, weight and balance, test cards TC-01 to TC-11 with results.
- One **improvement study**: a small experiment on one build technique against an alternative, with a written result.

This module carries the course's construction techniques thread: how aircraft are built, and one full experiment on a build technique.

## Where you start

The aircraft is assembled and configured, and it has flown in SITL (Modules 1 to 4). It may or may not have hovered for real. The folder `build-record/` exists.

**Outdoor flight is gated by design rule 4**: FAA remote pilot certificate, registration, Remote ID broadcasting and written site permission. If the gate is not met yet, you still do every lesson. Test cards TC-01 to TC-04 run on the ground and in SITL. TC-05 to TC-11 are prepared now and flown as soon as the certificate arrives, before Module 6.

Test flights are over open ground away from wildlife, with the 2 m x 2 m brown tarp as the target. Never at the survey site.

## Session order

| Session | File | What you do |
| --- | --- | --- |
| Lesson 1 | [lesson-1-work-instructions.md](lesson-1-work-instructions.md) | Write a work instruction, work from it, inspect the aircraft against your drawings, build the traceability table |
| Lesson 2 | [lesson-2-torque-weight-balance.md](lesson-2-torque-weight-balance.md) | Torque and stripe every structural fastener, weigh the aircraft, find and set the center of gravity |
| Build Session A | [build-session-a.md](build-session-a.md) | Fault hunt: planted build defects against your preflight checklist. Count catches and escapes |
| Lesson 3 | [lesson-3-test-cards.md](lesson-3-test-cards.md) | Test cards, build-up testing, reading the flight log. Run TC-01 to TC-04 |
| Lesson 4 | [lesson-4-improvement-study.md](lesson-4-improvement-study.md) | Run one experiment on a build technique and write it up |
| Build Session B | [build-session-b.md](build-session-b.md) | Flight session: fly the test cards as far as go or no-go allows |

**Two things need a day of lead time.** Defects for Build Session A are planted at least a day before it. Samples for Lesson 4 design (b) need thread locker to cure for a day, and design (c) needs printed coupons. Choose your Lesson 4 design at the end of Lesson 3.

## Other files

| Path | What it is |
| --- | --- |
| [templates/](templates/) | Blank forms: work instruction, nonconformance report, inspection checklist, torque sign-off, weight and balance, test card, improvement study |
| [test-cards/](test-cards/README.md) | TC-01 to TC-11 for this aircraft, with expected results and limits written in and actual results blank |
| [code/](code/README.md) | `study_summary.py` for the improvement study, `log_summary.py` for flight logs, tests |
| [tutor/](tutor/) | One tutor prompt per lesson |
| [diagrams/](diagrams/) | SVG diagrams used by the lessons |
| [PHOTOS-NEEDED.md](PHOTOS-NEEDED.md) | Photos to take for the build record |
| [TO-VERIFY.md](TO-VERIFY.md) | What was checked at its source on 2026-12-06, what was corrected, and what is still open |

Copy each template into `build-record/` when you use it, named `YYYY-MM-DD-short-name.md`. Copy the test cards into `build-record/test-cards/` before you write on them.

## Tools and parts

Already on your bench from earlier modules:

- Hex keys or drivers, 1.5, 2.0, 2.5 and 3.0 mm (the hex key set in PARTS.md, plus the tools in the frame kit). A nut driver or small wrench for M3 nuts. Small pliers will do.
- Medium strength (blue) thread locker.
- Digital kitchen scale, 5 kg, 1 g steps (your own. PARTS.md lists it under "Use what you own").
- Multimeter, the ratcheting crimp tool, wire strippers, spare wire and contacts of the kind used on W2.
- Thrust stand load cell (5 kg) with its HX711 amplifier and Pico. In this module it becomes a force gauge.
- Inline watt meter, smoke stopper, cell checker.
- Laptop with Mission Planner or QGroundControl, SITL, Python 3 with pymavlink.

New for this module:

- **Torque stripe paint**, also sold as inspection lacquer or torque seal. A paint marker works. Pick a color that shows on black carbon.
- **A stiff bar about 250 mm long** (wood or aluminum), a bolt for a pivot, and two clamps, for the lever fixture in Lessons 2 and 4.
- **A round dowel or pencil** about 300 mm long, a ruler in millimeters, string and masking tape, for the balance.
- **Red tags** (paper and string will do) for "DEFECTS PLANTED, DO NOT POWER".
- **No torque driver.** PARTS.md does not buy one. Holybro publishes no torque value for the frame, so Lesson 2 measures a reference torque with the load cell and a hex key as the lever. If you already own a torque driver, Lesson 2 has one optional step that checks it against the lever.

## Definition of done for the module

All of these are in `build-record/`:

1. One work instruction, performed and signed, with its inspection point bought off.
2. A conformity inspection of the whole aircraft against your drawings and wire list, with zero open nonconformance reports.
3. A parts traceability table with serial numbers for the autopilot, GPS, both radios, the Remote ID module, both batteries and all four motors (or "none marked" with your own ID applied).
4. A torque sign-off sheet covering every structural fastener, with every fastener striped.
5. A weight and balance sheet: takeoff weight 2.0 kg or less (MR-8), center of gravity within 5 mm of the motor center front to back and left to right.
6. A fault hunt record with a catch count, an escape count, and a revised preflight checklist.
7. TC-01 to TC-04 complete. TC-05 to TC-11 complete, or each one marked "waiting on legal gate" with a planned date. TC-06 shows whether MR-7 is met.
8. An improvement study write-up with data table, plot and stated limits.
