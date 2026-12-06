# Lesson 4: The field report and the case study videos

**Goal:** write a field report a biologist can use, plan three short videos from material you already have, and prepare the repository for publication without leaking personal data or sensitive locations.

**Serves:** MR-10, MR-11, MR-12.

**You need:**

- Laptop with the Lesson 3 outputs: `coverage-report.txt`, `features.csv`, `features.geojson`, `count_summary.md`, the orthomosaic
- The signed protocol, the go or no-go sheet, the observer's disturbance log and the flight log row from Build Session A
- `build-record/photos/` and every module's `PHOTOS-NEEDED.md`
- [templates/field-report.md](templates/field-report.md), [templates/video-shot-lists.md](templates/video-shot-lists.md), [templates/publication-checklist.md](templates/publication-checklist.md)
- A phone or camera and any video editor you already know
- `exiftool` installed (https://exiftool.org), for reading and removing photo metadata

Laptop and camera only. No battery is connected, so there is no safety check block.

## 1. On the job (3 min)

A land trust receives a drone report that says "no active lodges found". They stop monitoring the pond. The flight had covered two thirds of it, in snow, and the report never said so. A report that states what it cannot show protects the reader from that mistake, and protects you.

## 2. Concept (12 min)

A **field report** answers the protocol, section for section, in the past tense. It has nine parts.

1. **Question.** Copied from the signed protocol.
2. **Site and date.** As precise as the biologist allows and no more.
3. **Method.** Aircraft, camera, height, speed, overlap, who observed. Enough for someone else to repeat it.
4. **Conditions.** Weather, light, leaf, snow and ice, water level, temperature.
5. **Results.** The table and the map (MR-12), with counts as ranges where observers differed.
6. **Disturbance observations.** What the observer logged, with times, including "none seen".
7. **Limits.** What the method could not see or separate.
8. **What can and cannot be concluded.** Written for the biologist's decision.
9. **Data availability.** Where the data is and who may have exact locations.

The discipline that makes it trustworthy: every sentence in Results points to a file, and every result has a matching limit.

![Claim, evidence, limit](diagrams/l4-claim-evidence.svg)

For this mission the standing limits are: a count from one flight on one day is a count of **structures visible from above**, not of beavers. "Signs of current use" are what showed in photos that day. Features under evergreen canopy, under snow, or outside the box are not counted and not ruled out. Two features closer than the merge distance count as one.

**The three videos** are case studies for an engineering audience, three to five minutes each: the build, a test and fault-finding walkthrough, and the field mission. Each is planned as **beats**: short units with one point each and a list of shots. You write beats, not a script, and you speak to them.

**Privacy rules.** No identifiable person appears without their consent, given beforehand. That covers faces, voices, name tags and car plates. If the biologist asks for locations to stay private, nothing published shows exact coordinates: not the table, not a photo's metadata, not a map screenshot with a recognizable shoreline, not the horizon in a video.

**Publishing the repository** means the autopilot parameters, the mission files and the payload code become public and permanent. You sort every file into one of three bins first. Git keeps history, so cleaning happens before the first public push.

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

3. Build the public version of the table and map, with coordinates rounded to two decimal places (about 1 km):

   ```
   python3 count_table.py work/annotations.csv public/out --public
   ```

   Open `features_public.csv` and confirm no row would lead a stranger to a lodge.
4. Search the repository for things that should not be there. Adjust the patterns to your own details:

   ```
   git grep -n -i -E "password|passwd|ssid|api[_-]?key|token"
   git grep -n -E "4[0-9]\.[0-9]{4,}"
   ```

   The second line finds latitudes written with four or more decimals. Decide for each hit which bin it belongs in.

## 4. Build task (35 min)

1. **Results first (8 min).** In [templates/field-report.md](templates/field-report.md), paste the table from `count_summary.md` and place the map. Write the results paragraph: counts, with ranges, and the number of lodges with each sign.
2. **Limits and conclusions (8 min).** Fill the Limits section from the coverage report (any FAIL, any missing strip), the position check, the merge distance and the conditions on the day. Then write the two lists: what the biologist can conclude, and what they cannot.
3. **Method, conditions, disturbance (7 min).** Copy from the protocol, the go or no-go sheet and the observer's log. Where the flight departed from the protocol, say where and why. Do not smooth it over.
4. **Data availability (2 min).** State where the raw data is held, what is public, and that exact locations are available from the biologist or the landowner on their terms.
5. **Shot lists for Videos 1 and 3 (6 min).** Fill in the remaining two beat sheets. For Video 3, mark every shot that shows the site or a person and write the consent or the crop beside it.
6. **Publication checklist, first pass (4 min).** Work through [templates/publication-checklist.md](templates/publication-checklist.md) and write the open items into PROGRESS.md as carry over. Do not make the repository public in this lesson. That happens at the end of Build Session B.
7. **Send the report draft to the biologist** with one question: is there a sentence here you would not sign?

**Definition of done**

- The field report draft has all **nine** sections filled. Every number in Results appears in a named file in `work/out`, and the Limits section has **at least four** specific limits, each tied to a measured value or an observed condition.
- Three beat sheets are complete: six beats each, every beat with at least one shot by file name or a "reshoot" mark, and a spoken run-through time between **3 and 5 minutes** written on each.
- One photo is shown, by `exiftool` output, to have no GPS tags after cleaning.
- The publication checklist has every line marked done, open or not applicable.

## 5. Predict and explain (10 min)

Before the Stage 2 search, write down how many files in the repository you expect to contain a real site coordinate, and name them. Run the search and compare. People almost always guess low. Screenshots, mission files, log files and notebooks carry coordinates too.

Then explain aloud to the tutor what your report lets the biologist decide, and one decision it does not support.

Tutor prompt: [tutor/lesson-4.md](tutor/lesson-4.md).

## 6. Industry note (5 min)

Flight test organizations close a test with a written report tied to the test cards: what was planned, what was flown, deviations, results against pass criteria, and anomalies with their disposition. Before release outside the organization, the report and its data go through a review for anything that should not be public. Research groups do the same thing under the name of a data management plan.

One improvement: release reviews are usually a checklist walked by the author, who is the person least able to see what they have stopped noticing. A second reader who is told only "find the site and find the pilot from this repository" tests the result directly. If they cannot do it in ten minutes, the cleaning worked.

## 7. Log entry (5 min)

- BUILD_LOG.md: one line on what you had to take out of the report or the repository and why. One photo: the printed report draft with your marks on it.
- PROGRESS.md: the row for this session, with the list of open publication items.

### Sources

Pages on these sites could not be opened from the authoring environment. Each item is in [TO-VERIFY.md](TO-VERIFY.md).

- ExifTool by Phil Harvey, documentation and tag groups: https://exiftool.org
- GitHub Docs, removing sensitive data from a repository: https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository
- Hodgson and Koh (2016), whose summary includes publishing methods and results in full: https://doi.org/10.1016/j.cub.2016.04.001
