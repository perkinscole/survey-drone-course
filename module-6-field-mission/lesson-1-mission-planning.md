# Lesson 1: Mission planning with a biologist

**Goal:** turn the placeholder mission into a written survey protocol a biologist has signed, and a flight plan for the real site that has already flown in the simulator.

**Serves:** MR-3, MR-4, MR-5, MR-7, MR-9, MR-10, MR-11.

**You need:**

- Laptop with ArduPilot SITL, the Module 4 `code/` folder and this module's `code/` folder
- A map of the candidate site (a satellite view in your ground station is enough) and its corner coordinates
- Your biologist, land trust or agency contact's details, and 15 minutes of their time booked for this week
- [templates/survey-protocol.md](templates/survey-protocol.md) and [templates/go-no-go.md](templates/go-no-go.md)
- `build-record/mission/` from Module 0

No battery is connected and nothing flies in this lesson, so there is no safety check block. The whole lesson is laptop and paper.

**If you do not hold the FAA remote pilot certificate yet:** do this lesson and Lesson 3 and Lesson 4's bench work on rehearsal data. Every outdoor flight in this module waits until the certificate, registration and Remote ID are in place (MR-11). There is no workaround.

## 1. On the job (3 min)

A field team arrives at a marsh with a charged aircraft and no written rule for what to do when a heron lifts off its nest. The pilot keeps flying "one more line" and the land manager withdraws permission for the season. Teams that keep their access write the stop rules with the biologist before the trip, and the pilot follows them without discussion.

## 2. Concept (12 min)

A **survey protocol** is one page that fixes, before any data exists, what you will do and what will make you stop. It has ten parts.

1. **Question.** The one in MISSION.md, as the biologist rewords it.
2. **Area.** The survey box, with corner coordinates.
3. **Transects.** The straight parallel flight lines (MR-4).
4. **Height and speed.** 60 m and 5 m/s by default (MR-3).
5. **Time of day and season.** Leaves off, good light, and outside any period the biologist rules out.
6. **Disturbance limits and stop rules.** MR-10, with the biologist's numbers in place of the placeholders.
7. **Definitions.** What counts as a lodge, a dam, and a sign of current use, written so two people would mark the same photo the same way.
8. **Roles.** Pilot, observer (the person who watches the animals and the sky), and who may call a stop. Anyone may.
9. **Data handling.** Where raw files go, who sees exact locations.
10. **Permissions.** Landowner, airspace, and anything the agency adds.

The transect numbers follow from the camera. At 60 m one photo covers about 82 m across and 46 m along the line (AIRCRAFT.md).

- Line spacing = 82 m x (1 - 0.65) = 28.7 m at most. Plan on 28 m.
- Photo spacing = 46 m x (1 - 0.75) = 11.5 m.

![Transect layout](diagrams/l1-transect-layout.svg)

**What published guidance says about disturbance.** Two papers are the usual starting point. Their pages could not be opened while this lesson was written, so what follows comes only from abstracts and summaries returned by web search. Read both with your biologist.

- Hodgson and Koh (2016) propose a code of practice: act with caution where evidence is missing, follow aviation rules, seek ethics approval where appropriate, launch and recover away from animals, stop if the flight is disruptive, and report methods in full.
- Mulero-Pázmány and others (2017) reviewed published flights. Their abstract reports that flights aimed at the animals, larger aircraft and fuel engines drew the strongest reactions, and that birds reacted more readily than other groups.

Your plan already matches the direction of both: a small electric aircraft flying a fixed grid at constant height, with a remote takeoff point. Neither abstract gives a height or distance that is safe for every species. That is why the numbers in MR-3 and MR-10 are the biologist's to set.

## 3. Bench demo (20 min)

You plan the **rehearsal flight** first: a small box over the 2 m tarp at your Module 5 test field. It is the same procedure as the real site at one sixth the size.

**Stage 1: describe the box with five numbers (8 min)**

![Stage 1](diagrams/l1-demo-1-site-inputs.svg)

1. Open the test field in your ground station's map. Pick a 100 m x 60 m box with the tarp position near its middle.
2. Write down: the home point (your takeoff pad), the corner where line 1 starts, the heading of line 1 in degrees true, the length and the width.
3. Before running anything, work out by hand: number of lines = width / 28, rounded up, plus 1. Photos per line = length / 11.5, rounded up, plus 1. Write both down.
4. Generate the mission:

   ```
   cd module-4-flight-control-autonomy/code
   python3 survey_grid.py --home LAT LON --corner LAT LON --heading DEG --length 100 --width 60 -o rehearsal.waypoints
   ```

5. Load `rehearsal.waypoints` in the ground station and look at it on the map. Check that no line leaves the field and that the home point is where you will stand.

**Stage 2: fly it in SITL at the field's coordinates (12 min)**

![Stage 2](diagrams/l1-demo-2-sitl-loop.svg)

1. Start SITL at the test field instead of the default location. ArduPilot's SITL documentation gives the `-l` option for this: latitude, longitude, altitude in meters above sea level, heading.

   ```
   sim_vehicle.py -v ArduCopter -l LAT,LON,ALT,0
   ```

2. In a second terminal, start the simulated photo log, then fly the mission (both scripts are from Module 4, and their docstrings give the connection strings):

   ```
   python3 -m sitl_helpers.position_logger --connect tcp:127.0.0.1:5763 --out rehearsal_sim.csv
   python3 -m sitl_helpers.fly_mission --connect tcp:127.0.0.1:5762 rehearsal.waypoints
   ```

3. Check the log against the mission requirements:

   ```
   cd ../../module-6-field-mission/code
   python3 check_coverage.py PATH/rehearsal_sim.csv --expected-lines N --bbox LAT_MIN LAT_MAX LON_MIN LON_MAX
   ```

4. Compare the line count and photos per line with your hand numbers from Stage 1. A difference of one line or one photo at the ends is rounding. Anything larger means one of the five numbers is wrong.

## 4. Build task (35 min)

Now the real site.

1. **Mark what must be avoided (5 min).** On the site map, mark every lodge already known to your contact. Draw a 100 m circle around each (MR-10). Mark roads, paths, houses and parking. Flight lines must not pass over places where people will be (SAFETY.md flight check line 8).
2. **Place the takeoff point (3 min).** Outside every 100 m circle, on ground you have permission to stand on, with a clear view of the whole box. If no such point exists, the site does not work with MR-10 as written. Take that to the biologist. Do not move the circle yourself.
3. **Generate and simulate (12 min).** Repeat the bench demo with the real site's five numbers and its coordinates in `-l`. Save `site.waypoints` and `site_sim.csv` into `build-record/mission/`. If the box is larger than 3 hectares (MR-4), split it into two missions with two batteries.
4. **Read three numbers off the SITL run (3 min).** Total flight time from `fly_mission`, number of lines, lowest overlap from `check_coverage.py`. Write them on the go or no-go sheet as "expected".
5. **Set the script limits (2 min).** In `code/check_coverage.py` the block marked `TODO(learner)` holds the gap threshold, height tolerance and camera orientation. Set them to match your protocol and pod drawing.
6. **Permissions (5 min).** Work down the list below and write the status of each on the go or no-go sheet.
7. **Draft the protocol and send it (5 min).** Fill in [templates/survey-protocol.md](templates/survey-protocol.md). Send it to your contact with three direct questions: are the height floor and the takeoff distance right for this site and season, which species near the site change the plan, and what counts as a sign of current use in a photo.

**Permissions, with Massachusetts as the default location.** The FAA and federal rows were checked against FAA pages and the regulations on 2026-12-06. The Massachusetts rows could not be checked, because the state's website could not be opened. For those rows the rule is simple: the land manager's written permission must name the drone rule that applies on that land, or say there is none. If the email does not say it, write back and ask for that one sentence before you plan a flight. See [TO-VERIFY.md](TO-VERIFY.md).

| Permission | Who gives it | Notes |
| --- | --- | --- |
| Written permission to take off, land and fly over the site | Landowner or land manager | Required by MR-11. A dated email is enough. Save it in `build-record/mission/` |
| Airspace | FAA | Check the site in an FAA-approved app on the day. In controlled airspace near an airport you need an authorization through LAANC (the FAA's automated system, reached through approved apps) before you fly. If the grid ceiling shown for the site is at or above your 60 m (197 ft) survey height, approval comes in near real time. If it is lower, the automated route will not approve the flight, and MR-3 does not let you go lower over the wetland. Pick another site, or file a "further coordination" request through the LAANC app, at least 72 hours and up to 90 days ahead. It is reviewed by a person and may be refused. Where an airport has no LAANC, the request goes through FAADroneZone, which the FAA says has taken up to eight weeks |
| State park, forest or reservation land | Massachusetts Department of Conservation and Recreation (DCR) | Not verified. Secondary guides say conduct on DCR land is governed by 302 CMR 12.00 and that drone use there needs a special use permit, and they disagree on details. Do not rely on this row. Get DCR's answer in writing, with the regulation or permit named |
| Wildlife management area | MassWildlife | Not verified. The rules are reported to be in 321 CMR 3.01. What they say about uncrewed aircraft is not known to this course. Get MassWildlife's answer in writing, with the rule named |
| Town conservation land | The town's conservation commission or agent | Not verified. Rules vary by town. Get the answer in writing, with the bylaw or policy named |
| Land trust or sanctuary land | The trust | Many have their own drone policy. Ask for a copy, and for permission that refers to it |
| Federal land (refuge, park, forest) | The unit's manager | Landing an aircraft on National Park Service, Fish and Wildlife Service or Forest Service land is prohibited without the agency's authorization (FAA Aeronautical Information Manual 7-5-6). On a national wildlife refuge, 50 CFR 27.34 bans unauthorized takeoff and landing and 27.51 bans disturbing any animal without a special permit. Treat federal land as closed unless the manager authorizes the survey in writing |
| Wildlife research permit or animal care review | The biologist or agency decides | This survey photographs structures and handles no animals. Whether any permit or review applies to your site, species and partner organization is their call. Record their answer in the protocol either way |

**Definition of done**

- `check_coverage.py` passes on `site_sim.csv` with `--expected-lines` and `--bbox` set, and the SITL flight time is **12 minutes or less** (MR-7).
- The takeoff point is **100 m or more** from every known lodge, measured on the map.
- The go or no-go sheet has every permission line marked "held", "asked on (date)" or "not needed, because".
- The protocol is drafted and sent. The **signed** protocol is a gate for Build Session A, not for this lesson. No signature, no survey flight.

## 5. Predict and explain (10 min)

Before step 3 of the build task, write down your prediction for the real site: number of lines, photos per line, and total flight time in minutes including the climb and the crossing from the takeoff point. Then run SITL and compare.

Then explain aloud, to the tutor, why the takeoff point is where it is and what you would change if the biologist raised the height floor from 50 m to 80 m.

Tutor prompt: [tutor/lesson-1.md](tutor/lesson-1.md).

## 6. Industry note (5 min)

Flight test organizations hold a **readiness review** before a mission: a short meeting where someone outside the team walks the plan, the open risks and the stop criteria, and the flight does not proceed until open items are closed. NASA's systems engineering handbook describes this family of reviews, including the flight readiness review. Field ecology has a related habit, **pre-registration**: the question and method are written and time-stamped before data collection, so the method cannot quietly bend toward a nicer result.

One improvement: readiness reviews usually check the aircraft and crew, and pre-registration usually checks the analysis. Few small teams join them. Your one-page protocol can do both if the biologist signs the wildlife limits and the count definitions on the same page, on the same date, before the flight.

## 7. Log entry (5 min)

- BUILD_LOG.md: one line on what the SITL run of the real site showed that the map did not, with a screenshot of the flight plan. If the site is sensitive, crop the screenshot so no coordinates or landmarks show.
- PROGRESS.md: the row for this session, with the SITL flight time and lowest overlap.

### Sources

The FAA, eCFR and ArduPilot items below were opened and read on 2026-12-06, and the NASA handbook page was opened. The journal papers and the Massachusetts pages could not be opened, so what this lesson says about them comes only from abstracts and search summaries. Each is listed in [TO-VERIFY.md](TO-VERIFY.md).

- Hodgson, J. C. and Koh, L. P. (2016). Best practice for minimising unmanned aerial vehicle disturbance to wildlife in biological field research. Current Biology 26(10). https://doi.org/10.1016/j.cub.2016.04.001
- Mulero-Pázmány, M. and others (2017). Unmanned aircraft systems as a new source of disturbance for wildlife: A systematic review. PLOS ONE 12(6): e0178448. https://doi.org/10.1371/journal.pone.0178448 (open access copy: https://pmc.ncbi.nlm.nih.gov/articles/PMC5479521)
- Puttock, A. K. and others (2015). Aerial photography collected with a multirotor drone reveals impact of Eurasian beaver reintroduction on ecosystem structure. Journal of Unmanned Vehicle Systems. https://doi.org/10.1139/juvs-2015-0005 (accepted manuscript: https://ore.exeter.ac.uk/repository/handle/10871/17203). Search summary: a lawnmower pattern at about 25 m gave 1 cm imagery in which dams and ponds could be identified. That height is well below the MR-3 floor. Do not copy it.
- Characteristics of Beaver Activity in Bulgaria and Testing of a UAV-Based Method for Its Detection (2025). https://www.mdpi.com/2673-7159/5/4/74. Search summary: drone transects confirmed beaver presence but found fewer signs than ground transects.
- FAA, UAS Data Exchange (LAANC): https://www.faa.gov/uas/getting_started/laanc
- FAA, Part 107 Airspace Authorizations: https://www.faa.gov/uas/commercial_operators/part_107_airspace_authorizations
- FAA, UAS Facility Maps: https://www.faa.gov/uas/commercial_operators/uas_facility_maps
- FAA, Aeronautical Information Manual, paragraph 7-5-6 (refuges, parks and forests): https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap7_section_5.html
- 50 CFR 27.34 and 27.51 (national wildlife refuges): https://www.ecfr.gov/current/title-50/chapter-I/subchapter-C/part-27
- 302 CMR 12.00, Parks and Recreation Rules (not opened): https://www.mass.gov/regulations/302-CMR-12-parks-and-recreation
- MassWildlife, Wildlife Management Area regulations (not opened): https://www.mass.gov/info-details/wildlife-management-area-regulations
- ArduPilot, Using SITL (start location options): https://ardupilot.org/dev/docs/using-sitl-for-ardupilot-testing.html
- NASA Systems Engineering Handbook (NASA/SP-2016-6105 Rev 2), technical reviews: https://www.nasa.gov/reference/systems-engineering-handbook/
- SORTEE, Ecologists and evolutionary biologists can and should pre-register their research: https://sortee.org/blog/2017/10/26/2017_ee_preregister_research/
