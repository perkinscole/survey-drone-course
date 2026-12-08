# Lesson 2: Flying the survey and handling failures in the field

**Goal:** rehearse the whole survey at the test field over the tarp, with the crew, the kit, the decision rules and a called stop, so the real site holds no first times.

**Serves:** MR-3, MR-5, MR-6, MR-7, MR-9, MR-10, MR-11.

**Where:** this lesson is held at your Module 5 test field, not at the survey site.

**You need:**

- The aircraft, inspection-ready, with its Module 5 test card series complete
- Both battery packs, charged, in the metal box inside an insulated cooler
- The stand-alone Remote ID module, charged, and a phone app that shows Remote ID broadcasts
- Transmitter, laptop with ground station, SiK radio
- The 2 m x 2 m brown tarp, a takeoff pad, four cones or stakes, wind meter, thermometer, cell checker
- A second person to act as observer
- `rehearsal.waypoints` from Lesson 1, already flown in SITL
- Printed: [templates/go-no-go.md](templates/go-no-go.md), [templates/crew-brief.md](templates/crew-brief.md), a blank test card from Module 5

> **Safety check.** Do the power check and the flight check in [SAFETY.md](../SAFETY.md). Props off for the bench demo. Props on for the build task.

**No certificate yet?** Do the bench demo with props off at home and stop there. The build task is an outdoor flight and waits (MR-11).

## 1. On the job (3 min)

A survey crew loses its telemetry link on the fourth line. The pilot and the observer each assume the other is deciding what to do, and the aircraft flies on for a minute with nobody in command of the decision. Crews that brief "who says what, and what happens next" before takeoff handle the same dropout in a few seconds.

## 2. Concept (12 min)

A field flight is a test card with more ways to go wrong, so you prepare three things on paper.

**The site layout.** Everything has a place before the aircraft is unpacked.

![Site layout](diagrams/l2-site-layout.svg)

- The takeoff pad is on dry open ground, never in the marsh (MR-10).
- The **observer** stands where they can see both the aircraft and the animals, and stays in contact with you by voice or radio. On the survey day their first job is watching wildlife.
- Everyone else stays behind you and 10 m from the pad.

**The crew brief.** Two minutes, read aloud from a card: the plan, each person's job, the stop words, and what each failure looks like. Anyone may call "stop", and the pilot acts first and asks why after landing.

**Decision rules.** For each event you can name in advance, one action, chosen before takeoff. In the air you only recognize the event. The table is in the bench demo.

**Cold batteries.** This course runs in winter. Vendor guidance found for this lesson (not opened in full, see TO-VERIFY.md) agrees on the mechanism: a cold lithium polymer pack has higher internal resistance, so its voltage drops further under load and it reaches your land-now level (14.0 V) sooner, even when fully charged. The practical rules that follow from that:

- Keep packs warm until use: in the metal box, inside an insulated cooler. A hand warmer goes in the cooler, never touching a pack.
- After takeoff, hover for 30 to 60 seconds at 5 m and watch pack voltage before you send the aircraft away.
- Plan on less flight time than your Module 5 flights gave, and measure how much.
- Never charge a cold pack. Let it reach room temperature first.

**After a failsafe or a crash.** Make the aircraft safe (disarm, unplug, pack in the box if damaged), check people, then write what happened before you touch a log. Under 14 CFR 107.9 the remote pilot in command reports to the FAA within 10 calendar days if the flight caused serious injury or loss of consciousness to any person, or damage to property other than the aircraft, unless the repair cost or the property's market value is $500 or less. A death, serious injury or midair collision must also be reported to the NTSB, a separate duty. How to file is under Sources.

**Picture it.** Take a squeeze bottle of honey out of a cold car. The bottle is full, but the honey is thick, and most of your squeeze is used up pushing it through the nozzle. The honey in the bottle is the charge in the pack, the thick honey in the nozzle is the higher internal resistance of a cold pack, and the squeeze lost in the nozzle is the voltage lost inside the pack under load. The more current the motors draw, the more voltage is lost, so a full cold pack reaches the 14.0 V land-now level sooner, which is why the packs wait warm in the insulated cooler. Where the picture breaks: cold honey comes to no harm, and the bottle gives you no reason for the rule that a cold pack is never charged.

## 3. Bench demo (20 min)

Props off. This is done on a tailgate or a ground sheet at the test field.

**Stage 1: lay out and check the kit (8 min)**

![Stage 1](diagrams/l2-demo-1-kit-table.svg)

1. Lay the kit out in the four groups in the diagram. Touch each item and tick it on the go or no-go sheet.
2. Switch on the Remote ID module. Open the phone app, find your module's serial number in the list, and tick "Remote ID module charged and broadcasting, checked with a phone app". The module has its own GPS and may need a few minutes of open sky.
3. Read the thermometer. Read each pack with the cell checker and write pack and cell voltages on the sheet.
4. Walk the layout: place the pad, the four cones at 10 m, the battery cooler 15 m away, and the tarp in the middle of the rehearsal box. The tarp stands in for a tan reed stand. Stand the observer where they see the pad and the tarp.

**Stage 2: drill the decision rules with the aircraft powered (12 min)**

![Stage 2](diagrams/l2-demo-2-decision-rules.svg)

1. Do the power check. Props stay off. Connect a pack, connect the ground station.
2. Read the crew brief aloud from [templates/crew-brief.md](templates/crew-brief.md).
3. The observer reads events from the diagram in any order. For each one, say the action aloud and make the switch movement on the transmitter. Watch the ground station show the mode change. RTL (return to launch) is the autopilot mode that flies back to the takeoff point and lands.
4. Time three of them with a phone stopwatch, from the observer's last word to the mode showing on the ground station. Write the three times on the test card.
5. Change any rule in the diagram that does not match your Module 4 failsafe settings. The printed table must describe what your aircraft will really do. Unplug the pack.

## 4. Build task (35 min)

The rehearsal flight. Props on.

1. **Write the test card (5 min).** Purpose: fly `rehearsal.waypoints` by the survey protocol. Expected: the SITL numbers from Lesson 1. Pass limits: the definition of done below. One planned event: the observer will call "stop" once, at a time of their choosing, as if an animal had reacted.
2. **Go or no-go (5 min).** Complete the sheet line by line. Do the flight check in SAFETY.md aloud. Any "no" ends the session's flying. Fit props last.
3. **Start the payload (2 min).** Start the payload logger as Module 2 taught. Confirm it is writing rows.
4. **Take off and settle (2 min).** Take off in a manual mode into the wind, climb to 5 m, hover 30 to 60 seconds. Read pack voltage aloud. The observer writes it down.
5. **Fly the mission (6 min).** Switch to AUTO. Call each line as it starts ("line 2"). The observer calls the aircraft's position if you look down at the laptop.
6. **The called stop.** When the observer calls "stop", command RTL at once and say "RTL" aloud. Let it land. This ends flight 1 whether or not the grid was finished.
7. **Flight 2 if needed (6 min).** If the stop came before the last line, swap packs, repeat the go or no-go lines for battery and wind, and fly the full grid without a called stop.
8. **Make safe and record (5 min).** Disarm, unplug, props off. Cell-check the used pack and write the voltages and percent remaining. Copy the logger's run folder off the Pi (`~/survey-data/run_NNN/`, which holds `photos.csv` and the photos) into a new dated folder. In the copy, rename `photos.csv` to `flight.csv` and move the photos into a folder named `photos`, which is the layout the Module 6 scripts use. Set it read-only. Fill in `build-record/flight-log.csv`, including the `reportable_event_107_9` column.
9. **Quick look (4 min).** On the laptop, in the field:

   ```
   python3 check_coverage.py PATH/flight.csv --expected-lines N --bbox LAT_MIN LAT_MAX LON_MIN LON_MAX --photos PATH/photos
   ```

   Open three photos that should contain the tarp and confirm you can see it.

**Definition of done**

- One complete rehearsal grid flown in AUTO, and `check_coverage.py` reports **75% or more** mean along-track overlap, **65% or more** cross-track overlap, and no photo below **50 m**.
- The called stop: RTL commanded within **5 seconds** of the observer's call.
- Landed with **30% or more** battery remaining (MR-7), with the outside temperature written next to it.
- The tarp is visible in at least **three** photos.
- Flight log row complete, go or no-go sheet and test card filed in `build-record/test-cards/`.

If a check fails, the rehearsal has done its job. Find the cause, fix it, and rehearse again before Build Session A. The survey site is not the place to find out.

## 5. Predict and explain (10 min)

Before takeoff, write on the test card:

- The pack voltage you expect to read at the end of the first hover, and the percent remaining at landing. Start from your Module 5 flights and adjust for today's temperature.
- The number of rows you expect in `flight.csv`.

After the flight, compare. Then explain aloud to the tutor what your aircraft does, step by step, in the first 10 seconds after the radio control link is lost, and how you know.

Tutor prompt: [tutor/lesson-2.md](tutor/lesson-2.md).

## 6. Industry note (5 min)

Airline and flight test crews train **crew resource management**: standard briefings, standard callouts, and an explicit rule that any crew member can call a stop. The FAA's Advisory Circular 120-51E, Crew Resource Management Training, is the active guidance for it. Small survey teams borrow the callouts and the brief.

One improvement: a brief is usually a one-way reading by the pilot. It works better if each person says their own stop rule back in their own words, and the observer, not the pilot, holds the go or no-go sheet and reads it. The person who wants to fly should not be the one deciding that it is fine to fly.

## 7. Log entry (5 min)

- BUILD_LOG.md: one line on what the rehearsal broke or surprised you with, and the fix. One photo of the site layout with the pad, cones and tarp.
- PROGRESS.md: the row for this session with the overlap numbers, the stop response time, percent remaining and temperature.

### Sources

The FAA and eCFR items below were opened and read on 2026-12-06. The two vendor battery pages could not be opened and are known from search summaries only. See [TO-VERIFY.md](TO-VERIFY.md).

- 14 CFR 107.9, Safety event reporting: https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-107/subpart-A/section-107.9
- How to file a 107.9 report: FAA Advisory Circular 107-2A, paragraph 4.4.1. Within 10 calendar days, electronically starting from https://www.faa.gov/uas/, or by phone to the FAA Regional Operations Center or the responsible Flight Standards office. The report gives your name and contact details, certificate number, the aircraft registration number, place, date and local time, any injury, the property damaged, and what happened. https://www.faa.gov/regulations_policies/advisory_circulars/index.cfm/go/document.information/documentID/1038977
- NTSB reporting is separate from 107.9 (49 CFR 830.5): FAA Aeronautical Information Manual, paragraph 11-8-4: https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap11_section_8.html
- FAA Advisory Circular 120-51E, Crew Resource Management Training: https://www.faa.gov/regulations_policies/advisory_circulars/index.cfm/go/document.information/documentid/22879
- DJI, safety tips for flying in cold weather (vendor guidance for its own smart batteries): https://www.dji.com/media-center/announcements/safety-tips-for-flying-in-cold-weather
- HobbyKing, LiPo battery low temperature performance analysis (vendor article): https://hobbyking.com/blog/LiPoBatteryLowTemperaturePerformanceAnalysis
