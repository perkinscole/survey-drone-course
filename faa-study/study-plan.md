# Study plan

About 2 hours a week outside the three sessions, for 8 weeks, then 2 weeks of practice and the test. One topic area a week, matched where possible to what the module is teaching that week.

Each week has the same three parts: **Read** (official, free), **Do** (a practical task on your own aircraft or your own site) and **Check** (sample questions, with the rule that you explain every wrong answer in writing). Notes go in a study notebook, not in this repository.

## Timing note: read this first

The course README puts short outdoor test flights in Module 4 (Weeks 7 to 8) and more in Module 5 (Weeks 9 to 10). It also says "no outdoor flight without the FAA certificate". This plan, as the course schedule asks, finishes study in Week 8 and sits the test in Week 10. After the test there is a further wait for the security check before the temporary certificate arrives. So on the default schedule **you will not hold a certificate when Module 4 reaches its outdoor flights.**

Pick one option in the Module 0 homework and write it in PROGRESS.md:

- **Option A, test early.** Do two topic weeks at once in Weeks 5 and 6 (about 4 hours each of those weeks), book the test for the end of Week 6, and apply in IACRA the day the result posts. Whether the temporary certificate arrives by Week 8 depends on the security check, which you do not control.
- **Option B, flights wait.** Keep this plan. Do all of Module 4's simulator work on schedule, and move every outdoor flight in Modules 4 and 5 to after the temporary certificate arrives. Tell the tutor, so that build sessions are reordered.

Neither option changes the rule. No certificate, no outdoor flight.

## Before Week 1 (Module 0 homework)

Download these free documents into one folder. All are FAA publications.

| Short name | Document | Link |
| --- | --- | --- |
| ACS | Airman Certification Standards for Unmanned Aircraft Systems. The list of what can be tested | https://www.faa.gov/training_testing/testing/acs/uas_acs.pdf |
| Study Guide | Remote Pilot Small Unmanned Aircraft Systems Study Guide, FAA-G-8082-22 | https://www.faa.gov/sites/faa.gov/files/uas/resources/policy_library/remote_pilot_study_guide.pdf |
| PHAK | Pilot's Handbook of Aeronautical Knowledge, FAA-H-8083-25 | https://www.faa.gov/regulations_policies/handbooks_manuals/aviation/phak |
| Chart Guide | Aeronautical Chart Users' Guide | https://www.faa.gov/air_traffic/flight_info/aeronav/digital_products/aero_guide/ |
| Supplement | Airman Knowledge Testing Supplement for Sport Pilot, Recreational Pilot, Remote Pilot and Private Pilot. The book of charts and figures used in the test | https://www.faa.gov/training_testing/testing/supplements |
| Sample questions | UAG sample questions | https://www.faa.gov/sites/faa.gov/files/training_testing/testing/test_questions/uag_questions.pdf |
| Part 107 | The rule itself, on eCFR | https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-107 |
| AC 107-2A | Advisory Circular 107-2A, the FAA's plain-language guide to Part 107. 107-2A is the active revision (issued February 1, 2021, with an editorial update in May 2022) | https://www.faa.gov/regulations_policies/advisory_circulars/index.cfm/go/document.information/documentID/1038977 |

Also make a free account on [FAASafety.gov](https://www.faasafety.gov/). Its course catalog has the Part 107 training courses. The FAA's remote pilot page names "Part 107 Small UAS Initial (ALC-451)", written for people who already hold a crewed aircraft pilot certificate, and "Part 107 Small UAS Recurrent (ALC-677)", for anyone who holds a remote pilot certificate. You do not get credit toward your first certificate from either, but they are free, current and written by the FAA, which makes them a good review in Week 9. FAASafety.gov could not be opened when this was checked, so whether the catalog lets you enroll before you hold a certificate is not confirmed. If it does not, skip this review. Nothing else in the plan depends on it.

Three warnings about the materials:

1. **The Study Guide is dated 2016.** The rules on night flight, flight over people, Remote ID and recurrent training changed after it was written. Where the Study Guide and the current rule on eCFR disagree, the rule is right. Weeks 1 and 2 use the rule text for exactly this reason.
2. **Chapter numbers below were checked on 2026-12-06** against the Study Guide's contents page (August 2016 edition) and the FAA's chapter list for the PHAK (FAA-H-8083-25C). The Study Guide splits Chapter 3 into 3a (weather sources) and 3b (effects of weather). If a later edition moves a chapter, match by title.
3. The ACS is the authority on what is tested. If a task in the ACS is not covered by any week below, add it to the week it fits.

## The 8 weeks

| Week | Module running | Topic area (ACS) | Why this week |
| --- | --- | --- | --- |
| 1 | 1. Electricity and wiring | Regulations: operating rules | You need the rules in your head before any design choice |
| 2 | 1. Electricity and wiring | Regulations: certification, registration, Remote ID, over people, waivers | Parts are arriving. The Remote ID module's serial number goes in the parts record |
| 3 | 2. Sensing and payloads | Airspace: classes and reading the sectional chart | Module 2 stamps photos with latitude and longitude. Charts use the same grid |
| 4 | 2. Sensing and payloads | Airspace: operating requirements, authorization, airports, radio | You are choosing a survey site |
| 5 | 3. Propulsion and airframe | Loading and performance | Module 3 Lesson 1 is the weight budget |
| 6 | 3. Propulsion and airframe | Weather: sources and effects | The thrust stand shows what thin air and wind cost |
| 7 | 4. Flight control and autonomy | Operations: emergencies, decision-making, crew, fitness to fly | Module 4 sets the failsafes |
| 8 | 4. Flight control and autonomy | Operations: preflight inspection, maintenance, night, airport operations | Module 4 ends with a flight card |

The ACS (Appendix 1) gives the share of the 60 questions that comes from each area:

| ACS area | Share of test |
| --- | --- |
| I. Regulations | 15 to 25% |
| II. Airspace and requirements | 15 to 25% |
| III. Weather | 11 to 16% |
| IV. Loading and performance | 7 to 11% |
| V. Operations | 35 to 45% |

Operations is the largest area. Do not cut Weeks 7 and 8 short.

### Week 1. Regulations: the operating rules

**Read (75 min)**

- Part 107 Subpart A (General) and Subpart B (Operating Rules), on eCFR, start to finish. It is short. Read the rule, not a summary.
- Study Guide, the chapter "Applicable Regulations" (Chapter 1).
- [rules-for-this-mission.md](rules-for-this-mission.md), with eCFR open beside it.

**Do (30 min)**

- Read [TO-VERIFY.md](TO-VERIFY.md). The links and numbers in this folder were checked against the FAA pages on 2026-12-06, and it lists what was confirmed, what was corrected and the few items still open. Note the open ones in your notebook.
- For each row of rules-for-this-mission.md, find the sentence in the rule that supports it and write its paragraph letter in your notebook. This is study, not proofreading: the test asks for these rules by content.

**Check (15 min)**

- Without notes, write the limits in 107.51: maximum speed, maximum height and its exception, minimum visibility, cloud clearance. Compare with the rule.

### Week 2. Regulations: certificate, registration, Remote ID, over people, waivers

**Read (70 min)**

- Part 107 Subpart C (Remote Pilot Certification), Subpart D (Operations Over Human Beings) and Subpart E (Waivers).
- [14 CFR Part 89](https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-89), Subparts A and B: the Remote ID operating rules.
- The FAA pages on [registration](https://www.faa.gov/uas/getting_started/register_drone) and [Remote ID](https://www.faa.gov/uas/getting_started/remote_id).

**Do (35 min)**

- Find your Remote ID broadcast module, by maker and model, on the FAA's Declaration of Compliance list at https://uasdoc.faa.gov/listDocs. Save a screenshot to `build-record/parts/`. If it is not listed, stop and tell the tutor before the module is used for anything.
- Write the module's serial number in `build-record/parts/`. Note where it will go in the FAADroneZone registration form.
- Write one paragraph in your notebook: which of the four over-people categories could this 2.0 kg home-built aircraft meet, and why does the course plan for none of them?
- Write down what must be reported to the FAA under 107.9, and by when.

**Check (15 min)**

- Sample questions on regulations. For each one you get wrong, write the section number that answers it.

### Week 3. Airspace: classes and the sectional chart

A sectional chart is the FAA's map for pilots flying by sight. It shows airspace boundaries, airports, obstacles and terrain.

**Read (60 min)**

- Study Guide, the chapter "Airspace Classification, Operating Requirements, and Flight Restrictions" (Chapter 2).
- PHAK, the chapter "Airspace" (Chapter 15).
- Chart Guide: the sections on VFR sectional chart symbols for airports, airspace and obstructions.

**Do (45 min): read the chart for your own survey site**

1. Find your candidate site on the current sectional chart. The FAA publishes the charts as free digital files on its [VFR raster charts page](https://www.faa.gov/air_traffic/flight_info/aeronav/digital_products/vfr/). A chart viewer such as [SkyVector](https://skyvector.com/) is faster for browsing. SkyVector is not an FAA site.
2. Write in `build-record/mission/airspace-notes.md`:
   - The site's latitude and longitude read **from the chart grid**, in degrees and minutes. Compare with the coordinates from your phone. They should agree to within a minute of arc.
   - The class of airspace at the surface and where it changes above you.
   - The nearest three airports: name, identifier, distance and direction, and whether each has a control tower.
   - The tallest obstacle within 5 km, with its height above ground and above sea level. Explain the two numbers.
   - The terrain elevation at the site.
   - Any special use airspace, military training route or wildlife area marking near the site. Charts mark wildlife areas, wilderness areas and national parks, and pilots are asked to stay 2,000 ft above their surface. Read that in Study Guide Chapter 2 and in the [Aeronautical Information Manual, paragraph 7-5-6](https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap7_section_5.html), find the chart symbol in the Chart Guide, and see whether one is near your site. The same AIM paragraph says landing an aircraft on National Park Service, Fish and Wildlife Service or Forest Service land needs that agency's authorization.
3. Compare with what the B4UFLY app told you in Module 0. They must agree. If they do not, find out why before Week 4.

**Check (15 min)**

- Sample questions that use chart figures in the Supplement.

### Week 4. Airspace: operating requirements

**Read (60 min)**

- 14 CFR 107.41, 107.43, 107.45 and 107.47 again.
- The FAA's [LAANC page](https://www.faa.gov/uas/getting_started/laanc) and its [UAS Facility Maps page](https://www.faa.gov/uas/commercial_operators/uas_facility_maps).
- Study Guide, the chapters "Radio Communication Procedures" (Chapter 7) and "Airport Operations" (Chapter 11).
- PHAK, the chapter "Airport Operations" (Chapter 14), the parts on traffic patterns and runway numbering.

**Do (45 min)**

- For your site, and for the place you will make test flights: does it need an airspace authorization? If yes, what height does the facility map grid allow, and is that at or above 60 m (197 ft)? Write it in the site permission checklist from [mission-brief.md](../module-0-setup/mission-brief.md).
- Find where Notices to Air Missions (NOTAMs) and temporary flight restrictions (TFRs) are published. Start from the FAA's [TFR page](https://tfr.faa.gov/). Look up today's for your area and write down what you found.
- For the nearest airport with a runway: from the runway numbers, work out which way aircraft take off and land, and sketch where landing traffic would be relative to your site.
- You do not need a radio, and the test still asks about radio calls. Write out what "Cessna 123, left downwind runway 27" tells you about where that aircraft is.

**Check (15 min)**

- Sample questions on airspace and airport operations.

### Week 5. Loading and performance

Runs with Module 3 Lesson 1, the weight budget.

**Read (50 min)**

- Study Guide, the chapters "Small Unmanned Aircraft Loading" (Chapter 4) and "Determining the Performance of Small Unmanned Aircraft" (Chapter 8).
- PHAK, the chapter "Weight and Balance" (Chapter 10), the first sections on the effects of weight and of the center of gravity. Skim "Aircraft Performance" (Chapter 11) for density altitude.
- 14 CFR 107.49, the preflight items on power and on attached objects.

**Do (55 min): on your own aircraft**

- Take the weight budget from Module 3 Lesson 1. Add the stand-alone Remote ID module and its mount if they are missing. Is the total at or under 2.0 kg (MR-8)?
- Find the center of gravity (the balance point) of the airframe: balance it on two fingertips under the arms, or hang it from a string at two points. Mark where the payload pod must sit so the balance point stays under the center of the four motors. Photograph it for the build record.
- Load factor is how many times its own weight the rotors must lift during a maneuver. In a level turn, load factor = 1 / cosine of the bank angle. Work it out for 30, 45 and 60 degrees. With a thrust to weight ratio of 2 to 1, at what bank angle is there no thrust left over? Check your answer against the load factor chart in the Supplement.
- Write one sentence on what happens to hover throttle on a hot day at a high site, and why.

**Check (15 min)**

- Sample questions on loading and performance. Note that the test asks these mostly about fixed-wing aircraft (stall speed, load factor in turns). Learn them as asked.

### Week 6. Weather

Runs with the thrust stand work in Module 3.

**Read (60 min)**

- Study Guide, the chapters "Aviation Weather Sources" and "Effects of Weather on Small Unmanned Aircraft Performance" (Chapter 3).
- PHAK, "Weather Theory" (Chapter 12): stability, fog, thunderstorm stages, wind near obstacles. "Aviation Weather Services" (Chapter 13): the sections on METAR and TAF.

**Do (45 min): pull and decode real reports**

A METAR is the hourly weather report from an airport. A TAF is the forecast for the area around a larger airport.

1. Go to the National Weather Service's [Aviation Weather Center](https://aviationweather.gov/). Pull the current METAR for the airport nearest your site, and the TAF for the nearest airport that issues one.
2. Decode both by hand, element by element, into plain sentences in your notebook: station, time (in UTC, then convert to local), wind direction, speed and gusts, visibility, weather, cloud layers, temperature and dew point, pressure.
3. Answer from the decoded report:
   - Is the wind at or under 8 m/s (MR-9)? The report is in knots. Convert it. Are the gusts?
   - Is visibility 3 statute miles or more?
   - Cloud heights in a METAR are above the ground at the airport. With the lowest layer reported, could you fly at 60 m and stay 500 ft below it?
   - How close are temperature and dew point, and what does that warn of at a river marsh at dawn?
   - Would you fly the survey now? In 6 hours, by the TAF?
4. Do it again on two more days, including one with poor weather. Decoding gets fast only with repetition.
5. Put the airport identifiers in `build-record/mission/airspace-notes.md`. These are the reports you will use on flight days for the `weather_source` column of the flight log.

**Check (15 min)**

- Sample questions on weather, including the METAR and TAF figures in the Supplement.

### Week 7. Operations: emergencies, decisions, crew, fitness

Runs with the Module 4 failsafe work.

**Read (55 min)**

- Study Guide, the chapters "Emergency Procedures" (5), "Crew Resource Management" (6), "Physiological Factors (Including Drugs and Alcohol) Affecting Pilot Performance" (9) and "Aeronautical Decision-Making and Judgment" (10).
- PHAK, "Aeronautical Decision-Making" (Chapter 2): hazardous attitudes and the risk checklists.
- 14 CFR 107.17, 107.19, 107.21, 107.27 and 107.33.

**Do (50 min)**

- Write your emergency card: one line each for lost radio link, low battery, flyaway, a crewed aircraft approaching low, a person walking under the flight path, an animal reacting, and a battery fire after a crash. For each: what the aircraft does by itself (the failsafe you set in Module 4) and what you do. This becomes item 10 of the flight check in [SAFETY.md](../SAFETY.md), said aloud.
- Lithium battery fires are an ACS emergency topic. Compare the Study Guide's advice with the battery procedure in SAFETY.md and note anything SAFETY.md lacks.
- Write the briefing you would give a visual observer in under one minute: their job, the words they use, what they do if they lose sight of the aircraft.
- Write the rule on alcohol in 107.27 in your own words, with its numbers.

**Check (15 min)**

- Sample questions on operations.

### Week 8. Operations: preflight inspection, maintenance, night, airport operations

Runs with the first flight card in Module 4.

**Read (50 min)**

- Study Guide, the chapter "Maintenance and Preflight Inspection Procedures" (12).
- 14 CFR 107.15, 107.29 and 107.49 again.
- The ACS, end to end, with a pen. Mark every task you could not explain aloud to someone else.

**Do (55 min)**

- Write the aircraft's preflight inspection list from your own build: every item you would touch or look at, in walk-around order, each with a pass condition. Start from the wire list in [AIRCRAFT.md](../AIRCRAFT.md) and the fasteners you fitted. Save it to `build-record/inspections/`. Module 5 turns it into the formal inspection.
- Write a maintenance schedule: what you check after every flight, every 10 battery cycles, and after any hard landing. The manufacturer of a bought drone supplies one. For a home-built aircraft the rule leaves it to you.
- Night flight is on the test even though this course flies in daylight. Write what 107.29 requires for night and for civil twilight, and how eyes behave differently in the dark.
- Book the test now for Week 10. Testing centers can be booked up two weeks or more ahead.

**Check (15 min)**

- Do the full FAA sample question set, timed, as a baseline for Week 9.

## Weeks 9 and 10: practice and the test

### Week 9

- Take the full [FAA sample question set](https://www.faa.gov/sites/faa.gov/files/training_testing/testing/test_questions/uag_questions.pdf) again, timed, closed book, with the Supplement open as it will be in the test. Since October 26, 2026 some chart questions show the chart image inside the question, not in the Supplement (see [README.md](README.md)), so also practice reading a chart on screen.
- The FAA's study materials page points to an official online UAG practice test on the testing vendor's site, [faa.psiexams.com](https://faa.psiexams.com/FAA/login). Take it.
- For every wrong answer, write three things: the ACS task it belongs to, the document and page that answers it, and why your answer was wrong. A wrong answer you cannot explain is the next thing to study.
- The official sample set is small. It shows the style, not the whole bank. The ACS shows the whole range. Go back through your Week 8 marks in the ACS and close each one with the Study Guide or PHAK.
- Take one of the free Part 107 courses on FAASafety.gov as a review of the rules as they stand now.
- Practice with the Supplement: finding a figure fast, reading a chart legend, measuring latitude and longitude, reading a load factor chart.

Ready to sit the test when you score 85% or better on two different practice sets taken closed book, and can say why each wrong option is wrong. That 85% line is this course's margin over the passing score, not an FAA number.

### Week 10

- Confirm the booking, the address and the identification the testing center requires. The identification must show your photograph, signature, date of birth and address ([14 CFR 107.67](https://www.ecfr.gov/current/title-14/section-107.67)).
- The day before: no new material. Decode one METAR and one TAF, and read 107.51 and 107.29 once.
- Sit the test. Keep the test report.
- When the result reaches IACRA, complete Form 8710-13 the same day (steps 6 and 7 in [README.md](README.md)).
- While you wait for the temporary certificate: register the aircraft in FAADroneZone with the Remote ID module serial number, and mark the registration number on the aircraft (step 8).
- Write the test date, the result and the date the temporary certificate arrived in PROGRESS.md. Write the month your recurrent training falls due in your calendar.

If you do not pass: the test report lists the ACS codes of the questions you missed. Study those tasks, wait the required period, rebook.

### Sources

The FAA pages and documents below were opened and read on 2026-12-06. The TFR site, the Aviation Weather Center, FAASafety.gov and SkyVector could not be opened. See [TO-VERIFY.md](TO-VERIFY.md).

- FAA, Aeronautical Information Manual, paragraph 7-5-6, Flights Over Charted U.S. Wildlife Refuges, Parks, and Forest Service Areas: https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap7_section_5.html
- FAA, Advisory Circular 107-2A: https://www.faa.gov/regulations_policies/advisory_circulars/index.cfm/go/document.information/documentID/1038977
- FAA, Airman Certification Standards for UAS: https://www.faa.gov/training_testing/testing/acs/uas_acs.pdf
- FAA, Remote Pilot Study Guide (FAA-G-8082-22): https://www.faa.gov/sites/faa.gov/files/uas/resources/policy_library/remote_pilot_study_guide.pdf
- FAA, Pilot's Handbook of Aeronautical Knowledge: https://www.faa.gov/regulations_policies/handbooks_manuals/aviation/phak
- FAA, Aeronautical Chart Users' Guide: https://www.faa.gov/air_traffic/flight_info/aeronav/digital_products/aero_guide/
- FAA, knowledge testing supplements: https://www.faa.gov/training_testing/testing/supplements
- FAA, UAG sample questions: https://www.faa.gov/sites/faa.gov/files/training_testing/testing/test_questions/uag_questions.pdf
- FAA, Where can I find study materials for the Part 107 knowledge test?: https://www.faa.gov/faq/where-can-i-find-study-materials-part-107-aeronautical-knowledge-test
- FAA, VFR raster charts: https://www.faa.gov/air_traffic/flight_info/aeronav/digital_products/vfr/
- FAA, UAS Facility Maps: https://www.faa.gov/uas/commercial_operators/uas_facility_maps
- FAA, temporary flight restrictions: https://tfr.faa.gov/
- National Weather Service, Aviation Weather Center: https://aviationweather.gov/
- FAASafety.gov: https://www.faasafety.gov/
- FAA Declaration of Compliance list: https://uasdoc.faa.gov/listDocs
- 14 CFR Part 107: https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-107
- 14 CFR Part 89: https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-89
