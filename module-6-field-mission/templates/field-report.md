# Field report: (survey title)

**If this report uses rehearsal data from a tarp at a test field and not the marsh, say so in this line.**

**Report date:**        **Author (initials or name, as you prefer to be public):**        **Protocol version:**

## 1. Question

(Copy from your dated protocol, word for word.)

## 2. Site and date

| Item | Value |
| --- | --- |
| Site (as precisely as the owner of the launch spot agreed) |  |
| Survey date and local time of takeoff and landing |  |
| Owner of the launch spot who gave permission (name only if they agreed) |  |
| Date of the site walk before the survey |  |
| Date of the ground check walk |  |

## 3. Method

| Item | Planned (protocol) | Flown |
| --- | --- | --- |
| Aircraft and takeoff weight |  |  |
| Camera and lens | Raspberry Pi Camera Module 3, 4.74 mm, pointing straight down |  |
| Height above ground, m |  | mean, lowest, highest: |
| Ground detail, cm per pixel |  |  |
| Speed, m/s |  |  |
| Number of lines, spacing |  |  |
| Overlap along and between lines, % | 75, 65 | lowest line mean, lowest between lines: |
| Photos taken |  |  |
| Area photographed, ha |  |  |
| Takeoff point | Dry open ground outside the marsh |  |
| Nearest active nest of a large bird to the flight lines, m | none within 200 |  |
| How a stand was marked | Point at its middle, length and width measured on the stitched map, area = length x width |  |
| Observers who marked the map |  |  |
| Ground check sample | Patches visible from the bank or a trail, up to ten, chosen before the walk |  |
| Software | check_coverage.py, geotag.py, ODM or WebODM (version), QGIS (version), count_table.py, repository commit: |  |

**Departures from the protocol** (what, where, why). Write "none" only if that is true.

**Sources cited.** List only sources you opened and read yourself (marked as read in `build-record/mission/sources.md`).

## 4. Conditions

| Item | Value |
| --- | --- |
| Wind (measured, m/s) and direction |  |
| Temperature |  |
| Sky and light |  |
| State of the reed (standing and tan, flattened, new green growth) |  |
| Snow and ice cover |  |
| Water level, compared with normal if known |  |
| Other activity at the site (people, dogs, vehicles, boats, machinery) |  |

## 5. Results

**Totals.** Give a single number where both observers agree and a range where they do not.

| Plant | Number of patches | Total area, square meters | Of which marked "sure" |
| --- | --- | --- | --- |
| Common reed (Phragmites) |  |  |  |
| Water chestnut (July flight only) |  |  |  |

**Table of patches** (paste your rows from `patches.csv`, or from `patches_public.csv` if the owner asked for the site not to be located).

| id | plant | latitude of center | longitude of center | area, square meters | confidence (sure or unsure) | ground checked (yes or no) | notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |  |

**Map.** (Place the stitched map with marks, or `patches.png`. State the map's north direction and scale. If you used the public version, say so.)

**Observer agreement.** Patches marked by both, by only one, the difference in total area, and any difference in the confidence call (from `patch_summary.md`).

**Ground check.** (number) of (number) mapped patches were visited from the bank or a trail. (number) of those were really reed. For each one that was not, say what it was. List any reed stand seen from the bank that the map missed.

| Patch id | Phone position | Photo file | Seen from (bank or trail, direction, distance) | Result (confirmed or not confirmed) |
| --- | --- | --- | --- | --- |
|  |  |  |  |  |

## 6. Disturbance observations

| Time | Observation | Aircraft position | Action taken |
| --- | --- | --- | --- |
|  | Baseline scan: |  |  |
|  |  |  |  |
|  | Closing scan: |  |  |

Observer position and what they could and could not see from there:

Nests seen on the walk along the edge before the flight, and their distance from the flight lines:

Stop rules triggered (yes or no, and which):

## 7. Limits

List at least four, each tied to a measurement or a condition on the day.

- Coverage: (any strip not photographed, any failed check in the coverage report)
- Position: (measured landmark offset, m, against the 5 m of MR-6)
- Merge distance: marks of one plant with centers closer than (10) m count as one patch
- Area: length x width is the box around a stand and overstates a ragged one. (Tarp check from the rehearsal: measured area against 4 square meters)
- Smallest stand: stands under 2 m across were not marked (MR-1). Short young stands may have been missed
- Visibility from above: (trees, snow, ice, shadow, glare)
- Ground check: only patches visible from the bank or a trail were visited, (number) of (number)
- Timing: one visit on one date
- Observer: (where the two tables differed, and why)
- (others)

## 8. What can and cannot be concluded

**A reader can conclude:**

-
-

**A reader cannot conclude from this survey:**

- That the stretch has no reed outside the mapped patches, under trees or outside the photographed area.
- That every mapped patch is reed. (number) of (number) were checked on the ground.
- Whether the reed is spreading. That needs a second survey to compare with.
- Anything about water chestnut from a winter or spring flight. It is absent in that season.
-

## 9. Data availability

| Item | Where | Who may have it |
| --- | --- | --- |
| Raw photos and photo log |  |  |
| Stitched map |  |  |
| Annotation file and patch table |  |  |
| Ground check photos and notes |  |  |
| Code and synthetic test data | public repository: |  |
| Autopilot parameters and mission files | public repository, cleaned: |  |

**Sent to** (from MISSION.md "Who gets the data"). A reply is not required for the survey to be complete.

| Who | What | Date sent |
| --- | --- | --- |
| Charles River Watershed Association (email to fieldwork staff) | This report and the stitched map |  |
| Charles River Watershed Association (iNaturalist project) | One observation for each "sure" patch |  |
| Owner of the launch spot, or the town conservation commission | The map of their land, with thanks |  |

## Email draft to the watershed association

Send this with the report (PDF) and the map attached, after the publication checklist has no open lines. Find the address for the fieldwork staff on the association's own pages. Keep it to 150 words or fewer. Do not ask for anything.

> Subject: Drone map of common reed on the Charles at (place), (month and year)
>
> Hello,
>
> I flew a small camera drone over (stretch of river, town) on (date) and mapped the stands of common reed (Phragmites) I could see from 60 m.
>
> I found (number or range) patches covering (area or range) square meters. I checked (number) of them from the bank and (number) were reed. The attached report says how the map was made and what it cannot show.
>
> Attached: the report (PDF) and the map (image). The patch table with coordinates is at (link), and I am adding the patches to your iNaturalist project.
>
> I had written permission from the owner of the launch spot. If the map is useful to you, use it as you like. If you would like the same stretch flown in July for water chestnut, I can do that.
>
> (Name)
> (Email or phone)
