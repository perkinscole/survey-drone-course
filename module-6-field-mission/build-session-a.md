# Build Session A: the survey flight (flight session)

**Goal:** fly the reed survey at the real site, by your dated protocol, and bring home a dataset that passes the coverage check.

**Serves:** MR-1 to MR-12. This is the flight the whole course was built for.

**You need:**

- Everything on the kit list in [templates/go-no-go.md](templates/go-no-go.md), packed the night before
- Your dated survey protocol, the written permission for the launch spot, your remote pilot certificate, photo identification and the registration
- `site.waypoints` from Lesson 1, flown in SITL, and its expected numbers on the go or no-go sheet
- A passed rehearsal from Lesson 2
- Your observer, with binoculars
- A phone with location switched on, for the bank photos in step 5

> **Safety check.** Do the power check and the flight check in [SAFETY.md](../SAFETY.md). Props on for the flight. Props go on last and come off first.

**Four gates. If any one is open, this session does not fly at the site:**

1. FAA remote pilot certificate held, aircraft registered and marked, Remote ID module working (MR-11).
2. Written permission from the owner of the launch spot in `build-record/mission/` (MR-11).
3. Protocol written and dated before today, with your site walk record and your values for MR-3 and MR-10.
4. Rehearsal passed its definition of done.

With a gate open, use the fallback at the end of this file.

## 1. On the job (3 min)

On survey day the engineering is finished and the job is restraint. The crews that landowners let back are the ones that packed up without flying when the wind was 9 m/s, or landed on line 3 when a bird left its perch. The limit is part of the result.

## 2. Build task (about 70 min)

Times are from arrival. The flight itself is about 12 minutes of the 70.

**Arrival and the walk along the edge (0 to 15 min)**

1. Park and unload at the planned takeoff point. Check that the ground is dry and open, as it was on your site walk. Nobody walks into the marsh today, for any reason.
2. The observer scans the site with binoculars for 5 minutes and starts the disturbance log on the back of the go or no-go sheet: time, what animals are visible, what they are doing. This is the baseline. Without it, "no reaction" means nothing.
3. Walk the edge and look (MR-10). Check every nest you marked on the site walk and scan for new ones. An active nest of a large bird (osprey, heron, swan, goose) within 200 m of the flight lines means no flight today. You make that call yourself, from what you see, and you do not argue with it.
4. Check the airspace in an FAA-approved app. Note the result and the time. Measure wind at head height for one minute and write the highest reading. Read the thermometer.
5. Look along every flight line for people, cars, boats and anything new since your map: a crane, a wire, a tent. From each ground check point you pass, take one phone photo of the reed stand you can see, with location on. These are the first records for the Lesson 3 ground check.

**Layout and kit (15 to 25 min)**

6. Set the pad, cones, battery cooler and laptop as in the Lesson 2 site layout diagram. Place the observer.
7. Lay out the kit in its four groups and tick the sheet. Switch on the Remote ID module and confirm on the phone app that it is broadcasting.
8. Power check from SAFETY.md, aloud. Cell-check both packs and write the voltages. Keep the second pack in the cooler.

**Brief and go or no-go (25 to 35 min)**

9. Read the crew brief aloud from the card. Each person says their stop rule back in their own words.
10. The observer reads the go or no-go sheet line by line. You answer each line. Any "no" is a no-go for the day. There is no partial go.
11. Flight check from SAFETY.md, aloud, touching each item. Say what you will do if it flies away, drops or loses link.
12. Write the test card header: expected flight time, lines and landing battery, from the SITL run.
13. Start the payload logger. Confirm rows are being written. Fit the props.

**The flight (35 to 50 min)**

14. Connect the pack. Wait for GPS lock and a home position. Observer calls "clear".
15. Take off into the wind in the manual mode you used in the rehearsal. Climb to 5 m. Hover 30 to 60 seconds. Read pack voltage aloud. If it has sagged more than it did at the rehearsal, land and swap to the warm pack.
16. Climb to 60 m **over the takeoff point**, before crossing toward the marsh.
17. Switch to AUTO. Call each line as it starts. The observer watches animals first and the aircraft second, and logs the time of anything they see.
18. Fly the decision rules exactly as briefed. If any animal reacts: RTL, land, pack up, leave. No discussion in the air and no second attempt today.
19. The aircraft returns after the last line. If the battery reaches the return level you set from the rehearsal (the level that still lands with 30% left) before the last line, command RTL then. Land at the pad.

**Make safe and secure the data (50 to 60 min)**

20. Disarm. Unplug the pack. Props off. Used pack into the metal box, connector capped.
21. Cell-check the used pack. Write voltages and percent remaining.
22. Stop the logger cleanly. Copy the logger's run folder (`~/survey-data/run_NNN/`, with `photos.csv` and the photos) to the laptop, into a folder named with the date. In the copy, rename `photos.csv` to `flight.csv` and move the photos into a folder named `photos`. Count the files: rows in the CSV and photos in the folder must match. Make a second copy on a separate drive before you leave the site.
23. Run the quick look:

    ```
    python3 check_coverage.py PATH/flight.csv --expected-lines N --bbox LAT_MIN LAT_MAX LON_MIN LON_MAX --photos PATH/photos
    ```

24. Decide about a second flight **by the protocol only**: a missing line or a second block is a reason, if the wind, the animals, the time window and the second pack all still pass the go or no-go sheet from the top. "The photos might be sharper" is not a reason.

**Pack up and close out (60 to 70 min)**

25. The observer scans for 5 more minutes and writes the closing entry in the disturbance log.
26. Fill in the row in `build-record/flight-log.csv` on site, while you remember: times, wind, voltages, wildlife observations, anomalies, and the `reportable_event_107_9` column.
27. Pack everything out, including cones and any tape. Photograph the takeoff point as you leave it.
28. At home: packs to storage voltage if they will sit more than two days (SAFETY.md). Send the owner of the launch spot one line of thanks today: flown or not. The map comes to them later, with the report.

**Definition of done**

- The survey grid was flown at the real site, and `check_coverage.py` on the real `flight.csv` reports mean along-track overlap **75% or more**, cross-track overlap **65% or more**, no photo below **50 m** (or the stricter floor in your protocol), and the planned number of lines.
- Landed with **30% or more** battery after **12 minutes or less** in the air (MR-7).
- The disturbance log has an opening entry, a closing entry, and a time for every observation between.
- Two copies of the raw data exist and the flight log row is complete.

**A scrubbed or stopped flight also completes this session** if the go or no-go sheet or the disturbance log shows why, the stop was made by the rule, and the fallback below was done. Write "no-go" or "stopped on line N" in PROGRESS.md with the reason. That is a correct outcome.

## Fallback: weather scrub, open gate or stopped flight

Decide by 7 pm the evening before if the forecast is clearly out of limits, and on site if it is marginal. Then use the session this way:

1. If conditions allow flight at the **test field** but not at the site (for example the site is unavailable or you found an active nest on the walk), fly the rehearsal grid over the tarp again with the full protocol and treat that dataset as the working dataset for Lessons 3 and 4.
2. If nothing can fly, use the Lesson 2 rehearsal dataset. Spend the session on it: run the coverage check, geotag, start the stitch, and write the conditions section of the field report with the scrub decision and the measured wind or the open gate.
3. Book the next survey window with your observer before the session ends. The season window in the protocol still applies: the reed has to be standing and tan. If it closes, the survey moves to the next season and the capstone lists the rehearsal as its dataset, stated plainly.

The report and the videos can be finished on rehearsal data. They must then say on the first line that the data is from a rehearsal over a tarp, not from the marsh.

## 3. Predict and explain (10 min)

Before takeoff, on the test card: predicted flight time, predicted voltage after the hover, predicted percent remaining at landing, and predicted number of photo rows. After landing, fill in the measured values beside them.

That evening, explain aloud to an assistant using [tutor/lesson-2.md](tutor/lesson-2.md) what you would have done at the moment of greatest doubt in the flight, and what information you had at that moment.

## 4. Industry note (5 min)

Field teams separate the **decision to fly** from the **wish to fly** by fixing the criteria in advance and giving the call to someone other than the pilot. Many also record every no-go with its reason, because a log with no scrubbed days is a sign that limits are not being applied.

One improvement: go or no-go sheets usually record only pass or fail. Recording the measured value beside each limit (wind 6.5 against 8, temperature, voltage) costs seconds and lets you see, over a season, how close to the edge you are routinely flying.

## 5. Log entry (5 min)

- BUILD_LOG.md: one line on what happened at the site that the rehearsal did not prepare you for. One photo of the site layout that shows no person's face and, if the owner of the launch spot asked, no recognizable landmark.
- PROGRESS.md: the row for this session with the four numbers from the definition of done, or the no-go reason.

### Sources

- [SAFETY.md](../SAFETY.md), [MISSION.md](../MISSION.md) and your dated protocol are the governing documents for this session.
- 14 CFR 107.9, Safety event reporting (rule text read 2026-12-06, see [TO-VERIFY.md](TO-VERIFY.md)): https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-107/subpart-A/section-107.9. How to file a report is in the Sources of [Lesson 2](lesson-2-flying-the-survey.md).
