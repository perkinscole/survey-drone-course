# Lesson 4: The field report and the case study videos

**Goal:** write a field report a river group can use, draft the email that sends it, plan three short videos from material you already have, and prepare the repository for publication without leaking personal data.

**Serves:** MR-10, MR-11, MR-12.

**You need:**

- Laptop with the Lesson 3 outputs: `coverage-report.txt`, `patches.csv`, `patches.geojson`, `patch_summary.md`, the orthomosaic, and the ground check photos and notes
- Your dated protocol, your `sources.md` log, the go or no-go sheet, the observer's disturbance log and the flight log row from Build Session A
- `build-record/photos/` and every module's `PHOTOS-NEEDED.md`
- [templates/field-report.md](templates/field-report.md), [templates/video-shot-lists.md](templates/video-shot-lists.md), [templates/publication-checklist.md](templates/publication-checklist.md)
- A phone or camera and any video editor you already know
- `exiftool` installed (https://exiftool.org), for reading and removing photo metadata

Laptop and camera only. No battery is connected, so there is no safety check block.

## 1. On the job (3 min)

A river group receives a drone report that says "no reed found above the bridge". They leave that stretch off next year's list. The flight had covered two thirds of it, and the report never said so. A report that states what it cannot show protects the reader from that mistake, and protects you.

## 2. Concept (12 min)

A **field report** answers the protocol, section for section, in the past tense. It has nine parts.

1. **Question.** Copied from your dated protocol.
2. **Site and date.** As precise as the owner of the launch spot agreed.
3. **Method.** Aircraft, camera, height, speed, overlap, who observed. Enough for someone else to repeat it.
4. **Conditions.** Weather, light, state of the reed, snow and ice, water level.
5. **Results.** The patch table and the map (MR-12), with count and area as ranges where observers differed, and the ground check.
6. **Disturbance observations.** What the observer logged, with times, including "none seen".
7. **Limits.** What the method could not see or separate.
8. **What can and cannot be concluded.** Written for a reader who will decide where to send people.
9. **Data availability.** Where the data is and who it was sent to.

The discipline that makes it trustworthy: every sentence in Results points to a file, and every result has a matching limit.

![Claim, evidence, limit](diagrams/l4-claim-evidence.svg)

For this mission the standing limits are: the map shows stands **visible from above on one day**. Short young stands may be missed. Stands under trees or outside the box are not mapped and not ruled out. Area is length x width, which overstates a ragged stand. The ground check covered only patches you could see from the bank.

**Who gets it.** Nobody asked for this survey, so you take it to the people in MISSION.md "Who gets the data": the watershed association, by an email and its iNaturalist project, and the owner of the launch spot. If nobody answers, the survey is still complete.

**The three videos** are case studies for an engineering audience, three to five minutes each: the build, a test and fault-finding walkthrough, and the field mission. Each is planned as **beats**: short units with one point each and a list of shots.

**Privacy rules.** No identifiable person appears without their consent, given beforehand. That covers faces, voices, name tags and car plates. The site is named and shown only as the owner agreed.

**Publishing the repository** makes the autopilot parameters, the mission files and the payload code public and permanent. You sort every file into one of three bins first. Git keeps history, so cleaning happens before the first public push.

**Picture it.** Think of an expense claim. Every line has a receipt stapled behind it, and a line with no receipt is struck out, however sure you are that you spent the money. Each line is a sentence in Results, the receipt is the output file it points to, and the person who approves the claim is the reader who will decide where to send people. A receipt also shows what it does not cover, and that is the limit that goes with each result. Where the picture breaks: a receipt proves an amount exactly, while the patch table proves only what was visible from above on one day, so a result with its file attached is still uncertain and has to carry its limit.

## 3. Bench demo (20 min)

**Stage 1: beat sheet for the fault-finding video (10 min)**

![Stage 1](diagrams/l4-demo-1-video-beats.svg)

1. Open BUILD_LOG.md and pick the one fault from the whole course that taught you the most. One fault, not a tour.
2. In [templates/video-shot-lists.md](templates/video-shot-lists.md), fill in the six beats for Video 2. One sentence per beat.
3. For each beat, list the photos or clips by file name from `build-record/photos/`. Mark any beat with no shot as "reshoot" or cut it.
4. Stand up and talk through the six beats against a stopwatch, once, without stopping. Write the time down. Under 3 minutes: a beat is too thin. Over 5: cut one.

**Stage 2: sort and clean for publication (10 min)**

![Stage 2](diagrams/l4-demo-2-publication-filter.svg)

1. Pick one tagged survey photo. Read its metadata and find the position:

   ```
   exiftool -gps:all work/tagged/NAME.jpg
   ```

2. Make a copy, remove the position from the copy, and read it again to prove it is gone:

   ```
   cp work/tagged/NAME.jpg public/NAME.jpg
   exiftool -gps:all= -overwrite_original public/NAME.jpg
   exiftool -gps:all public/NAME.jpg
   ```

3. Build the public version of the table and map, with coordinates rounded to two decimal places (about 1 km). You need it only if the owner of the launch spot asked for the site not to be located, but build it once so you know what it hides:

   ```
   python3 count_table.py work/annotations.csv public/out --public
   ```

   Open `patches_public.csv` and confirm no row would lead a stranger to the site.
4. Search the repository for things that should not be there. Adjust the patterns to your own details:

   ```
   git grep -n -i -E "password|passwd|ssid|api[_-]?key|token"
   git grep -n -E "4[0-9]\.[0-9]{4,}"
   ```

   The second line finds latitudes written with four or more decimals. Decide for each hit which bin it belongs in.

## 4. Build task (35 min)

1. **Results first (7 min).** In [templates/field-report.md](templates/field-report.md), paste your rows of the table from `patch_summary.md` and place the map. Write the results paragraph: number of patches and total area, with ranges, and the ground check as "N of M visited patches were reed".
2. **Limits and conclusions (7 min).** Fill the Limits section from the coverage report (any FAIL, any missing strip), the position check, the merge distance, the ground check and the conditions on the day. Then write the two lists: what a reader can conclude, and what they cannot.
3. **Method, conditions, disturbance (6 min).** Copy from the protocol, the go or no-go sheet and the observer's log. Where the flight departed from the protocol, say where and why. Do not smooth it over. Cite only sources marked as read in your `sources.md` from Lesson 1. Finish that log now if any line is still open.
4. **Data availability and the email (5 min).** State where the raw data is held and what is public. Then fill in the email draft at the end of the template, addressed to the watershed association in MISSION.md "Who gets the data". Keep it short and plain: what you did, what you found, what is attached, and that they owe you nothing. Do not send it yet.
5. **Shot lists for Videos 1 and 3 (6 min).** Fill in the remaining two beat sheets. For Video 3, mark every shot that shows the site or a person and write the consent or the crop beside it.
6. **Publication checklist, first pass (4 min).** Work through [templates/publication-checklist.md](templates/publication-checklist.md) and write the open items into PROGRESS.md as carry over. Do not make the repository public and do not send the report in this lesson. Both happen at the end of Build Session B, after the fault hunt has tested your checks.

**Definition of done**

- The field report draft has all **nine** sections filled. Every number in Results appears in a named file in `work/out`, and the Limits section has **at least four** specific limits, each tied to a measured value or an observed condition.
- The email draft is filled in, is **150 words or fewer**, and names its attachments.
- Three beat sheets are complete: six beats each, every beat with at least one shot by file name or a "reshoot" mark, and a spoken run-through time between **3 and 5 minutes** written on each.
- One photo is shown, by `exiftool` output, to have no GPS tags after cleaning.
- The publication checklist has every line marked done, open or not applicable.

## 5. Predict and explain (10 min)

Before the Stage 2 search, write down how many files in the repository you expect to contain a real site coordinate, and name them. Run the search and compare. People almost always guess low. Screenshots, mission files, log files and notebooks carry coordinates too.

Then explain aloud to the tutor what your report lets a river group decide, and one decision it does not support.

Tutor prompt: [tutor/lesson-4.md](tutor/lesson-4.md).

## 6. Industry note (5 min)

Flight test organizations close a test with a written report tied to the test cards: what was planned, what was flown, deviations, results against pass criteria, and anomalies with their disposition. Before release outside the organization, the report and its data go through a review for anything that should not be public. Research groups do the same thing under the name of a data management plan.

One improvement: release reviews are usually a checklist walked by the author, who is the person least able to see what they have stopped noticing. A second reader who is told only "find the site and find the pilot from this repository" tests the result directly. If they cannot do it in ten minutes, the cleaning worked.

## 7. Log entry (5 min)

- BUILD_LOG.md: one line on what you had to take out of the report or the repository and why. One photo: the printed report draft with your marks on it.
- PROGRESS.md: the row for this session, with the list of open publication items.

### After the course: the July water chestnut flight (optional)

MISSION.md names a second flight of the same site in July. Water chestnut is a floating plant. Its rosettes cover the water surface in summer and are gone in winter, so your reed flight cannot show it. The July flight is not part of the capstone.

1. **Same plan.** Fly the same `site.waypoints` at the same height from the same launch spot. Write a new version of the protocol with a new date, and ask the owner of the launch spot for permission for the new dates.
2. **Walk the edge again.** MR-10 applies as written. Look for active nests within 200 m of the flight lines before you unpack.
3. **Check for paddlers.** A marsh in late winter is usually empty. In July people are on the water. Look along every flight line for boats and swimmers before takeoff, and have the observer call "hold" if one comes under the path. No flight over people.
4. **Same pipeline.** Mark each patch with `plant` set to `water_chestnut` and run `count_table.py`. Ground check a sample from the bank, as you did for the reed.
5. **Report through the state route.** Send each water chestnut patch through the Massachusetts aquatic plant sighting report linked in MISSION.md: 2 to 3 photos with the waterbody, the town and the location. Add the patches to the watershed association's iNaturalist project and send them the new map.

### Sources

Pages on these sites could not be opened from the authoring environment. Each item is in [TO-VERIFY.md](TO-VERIFY.md).

- ExifTool by Phil Harvey, documentation and tag groups: https://exiftool.org
- GitHub Docs, removing sensitive data from a repository: https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository
- Hodgson and Koh (2016), whose summary includes publishing methods and results in full: https://doi.org/10.1016/j.cub.2016.04.001
- [MISSION.md](../MISSION.md), "Who gets the data", for the watershed association, its iNaturalist project and the state aquatic plant sighting report. Those pages were read as search summaries only. Open each one before you use it.
