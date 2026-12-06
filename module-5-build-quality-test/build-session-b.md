# Build Session B: Flight session, the test card sequence

**Goal:** fly the test cards in order, as far as each go or no-go result allows, with a log review between cards.

**Mission requirements served:** MR-7 (TC-06 shows whether a 12 minute flight lands with 30% left), MR-3 (TC-08 reaches 60 m in steps), MR-4 to MR-6 (TC-11 flies the survey pattern at reduced size with the payload logging), MR-9, MR-10 and MR-11 (preconditions on every card).

**You need**

- The aircraft, inspected with preflight checklist Rev B today
- Both batteries charged, in the metal box. Cell checker. Fire kit for the field: sand bucket, the box, a clear area
- Transmitter, laptop with ground station and telemetry radio, USB cable or SD card reader for logs
- Remote ID module, charged
- The 2 m x 2 m brown tarp and four weights or stakes
- Certificate, registration, written site permission
- Your copies of TC-05 to TC-11, a pen, a watch, a wind meter if you have one
- A second person as visual observer if you can get one

> **Safety check.** Do the power check and the flight check in [SAFETY.md](../SAFETY.md). Props are **on** for this session. They go on at the site, after the preflight inspection, with the battery disconnected.

## The gate

Design rule 4: no outdoor flight without the FAA remote pilot certificate, registration with the aircraft marked, Remote ID broadcasting and written site permission. Check all four now.

- **Gate met:** do the flight plan below.
- **Gate not met:** do the ground plan below. It is a full session. The flight plan runs as soon as the certificate arrives, before Module 6 starts.

The site is open ground away from wildlife and people, large enough for TC-10 (at least 100 m clear in every direction from the takeoff point). It is not the survey site.

## 1. On the job (3 min)

A test team at an airfield has seven cards and one day. By noon they have flown three, and the log from the third shows vibration at twice the level of the first two. The schedule says keep going. The cards say no-go until the cause is found. They find a propeller with a chipped tip. The day ends with four cards flown and an aircraft still in one piece.

## 2. Build task (70 min)

### Flight plan (gate met)

1. **Site setup (10 min).** Lay the tarp 30 m from the takeoff point. Mark the takeoff point. Check airspace today and note the result in the flight log. Measure wind: 8 m/s or less (MR-9). Brief aloud what you will do for a flyaway, a drop and a lost link.
2. **Preflight inspection (10 min).** Checklist Rev B, every line. Then props on, in the right positions by direction, each one locked.
3. **Fly the cards in order.** For each card:
   - Read the card aloud: objective, expected result, knock-it-off criteria.
   - Fly only what the card says.
   - Land, disarm, disconnect the battery. Read pack and cell voltages. Feel motors and battery for heat.
   - Pull the log. Run `log_summary.py` and look at the plots for VIBE, BAT.Volt and CTUN.ThO.
   - Write the actual result and deviations. Decide go or no-go **in writing** before touching the next card.
   - Add a row to `build-record/flight-log.csv`.
4. **Realistic pace:** a card with its log review takes 10 to 20 minutes, and TC-06 uses most of one battery. Expect TC-05 and TC-06 today, and TC-07 if the second pack and time allow. TC-08 to TC-11 take a second flight day. Do not compress the log reviews to fit more cards in.
5. **Any no-go ends flying for that fault.** Raise an NCR, fix it at the bench, and repeat the failed card before going on.
6. **Pack-down (5 min).** Props off. Check every torque stripe. Batteries to storage voltage tonight.

| Card | New thing it adds | Flown today? |
| --- | --- | --- |
| [TC-05](test-cards/TC-05-first-low-hover.md) | Leaving the ground, 2 m, 60 seconds | |
| [TC-06](test-cards/TC-06-hover-endurance.md) | Duration: 4 minutes, then 12 minutes (MR-7) | |
| [TC-07](test-cards/TC-07-slow-translation.md) | Horizontal movement at 2 m/s | |
| [TC-08](test-cards/TC-08-altitude-steps.md) | Height: 10, 20, 40, 60 m | |
| [TC-09](test-cards/TC-09-rtl-on-switch.md) | Automatic return on the pilot's switch | |
| [TC-10](test-cards/TC-10-geofence.md) | Geofence breach at 40 m radius | |
| [TC-11](test-cards/TC-11-small-survey.md) | Auto survey pattern over the tarp at 60 m, payload logging | |

### Ground plan (gate not met)

1. **Finish TC-04 (30 min).** Fly every remaining card, TC-06 to TC-11, in SITL from the card. Review each SITL log with `log_summary.py`. Sign each line of TC-04.
2. **Repeat TC-01 to TC-03 if anything has changed** since Lesson 3: a parameter, a wire, a fastener (10 min). A changed aircraft is a new configuration, and the old results belong to the old one.
3. **Dry run the field routine indoors, props off, battery disconnected (20 min).** Lay out the kit, run preflight checklist Rev B, read TC-05 aloud, walk through the stick movements with the transmitter on and the aircraft powered from USB only, then practice the post-flight routine using a SITL log: pull the log, run the script, write the result, decide go or no-go. Time it.
4. **Schedule (10 min).** Write a planned date on each of TC-05 to TC-11. Write what is still missing for the gate, and the date each item is expected, in PROGRESS.md as carry over.

**Definition of done**

- Gate met: every card flown today has an expected result written before flight, an actual result, a log file name, a `log_summary.py` output or screenshot, and a written go or no-go. The flight log has one row per flight. Every flown card's log shows vibration below 30 m/s/s and zero clipping, or the card is marked no-go with an NCR.
- Gate not met: TC-04 fully signed, the dry run timed, and every flight card dated.
- Either way: no card was flown, in the air or in SITL, out of order.

## 3. Predict and explain (10 min)

The predictions are the "expected result" blanks on each card. Fill them before the flight, in ink. Three matter most:

1. TC-05: hover throttle (CTUN.ThO) and hover current, from your Module 3 thrust stand data and your Lesson 2 weight.
2. TC-06: milliamp hours used after 4 minutes, and from that, the percent left after 12 minutes.
3. TC-06: pack voltage at the 12 minute mark.

After each flight compare, and explain any gap aloud before the next card. Use [tutor/lesson-3.md](tutor/lesson-3.md) and paste in the card's expected and actual lines and the script output.

## 4. Industry note (5 min)

In professional flight test the card, the briefing and the debrief are fixed parts of every flight, and the decision to continue belongs to the plan and the data, not to the mood at the field. Envelope expansion proceeds in small steps with a data review between them. For small uncrewed aircraft there is no required test program under Part 107, so the discipline is the operator's choice. Many teams keep it informal.

**One way it could be better:** make the go or no-go decision partly automatic. A script reads the log at the field, compares it with the card's limits and the trend from earlier flights, and shows a clear result before the next battery goes in. People are poor at saying no-go when the weather is good and the aircraft looked fine. A written limit checked by code is harder to argue with.

## 5. Log entry (5 min)

- BUILD_LOG.md: one line (what a card or log review caught, and the fix) and one photo.
- PROGRESS.md: the row for Module 5 Build Session B, with the last card passed, the TC-06 result against MR-7 if flown, and the carry over list.
- `build-record/flight-log.csv`: one row per flight.

### Sources

- [SAFETY.md](../SAFETY.md) flight check, [MISSION.md](../MISSION.md) requirements.
- ArduPilot sources as listed in [Lesson 3](lesson-3-test-cards.md).
- [14 CFR Part 107, Small Unmanned Aircraft Systems](https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-107). Not opened directly by the author. The statement that Part 107 sets no test flight program is from the author's knowledge of the rule. Confirm against your FAA study notes in `faa-study/`.
