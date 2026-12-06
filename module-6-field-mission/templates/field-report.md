# Field report: (survey title)

**If this report uses rehearsal data from a tarp at a test field and not a wildlife site, say so in this line.**

**Report date:**        **Author (initials or name, as you prefer to be public):**        **Protocol version:**

## 1. Question

(Copy from the signed protocol, word for word.)

## 2. Site and date

| Item | Value |
| --- | --- |
| Site (as precisely as the biologist allows) |  |
| Survey date and local time of takeoff and landing |  |
| Land manager who gave permission |  |
| Biologist or agency contact |  |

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
| Takeoff point distance from nearest lodge, m |  |  |
| Observers for the count |  |  |
| Software | check_coverage.py, geotag.py, ODM or WebODM (version), QGIS (version), count_table.py, repository commit: |  |

**Departures from the protocol** (what, where, why). Write "none" only if that is true.

## 4. Conditions

| Item | Value |
| --- | --- |
| Wind (measured, m/s) and direction |  |
| Temperature |  |
| Sky and light |  |
| Leaf state |  |
| Snow and ice cover |  |
| Water level, compared with normal if known |  |
| Other activity at the site (people, dogs, vehicles, machinery) |  |

## 5. Results

**Counts.** Give a single number where both observers agree and a range where they do not.

| Feature | Count | Of which with signs of current use |
| --- | --- | --- |
| Lodges |  |  |
| Dams |  |  |

**Table of features** (paste from `features.csv`, or from `features_public.csv` if locations are private).

| id | type | lat | lon | in_use | signs | marked by |
| --- | --- | --- | --- | --- | --- | --- |
|  |  |  |  |  |  |  |

**Map.** (Place the stitched map with marks, or `features.png`. State the map's north direction and scale. If locations are private, use the public version and say so.)

**Observer agreement.** Features marked by both, by only one, and any difference in the in-use call (from `count_summary.md`).

## 6. Disturbance observations

| Time | Observation | Aircraft position | Action taken |
| --- | --- | --- | --- |
|  | Baseline scan: |  |  |
|  |  |  |  |
|  | Closing scan: |  |  |

Observer position and what they could and could not see from there:

Stop rules triggered (yes or no, and which):

## 7. Limits

List at least four, each tied to a measurement or a condition on the day.

- Coverage: (any strip not photographed, any failed check in the coverage report)
- Position: (measured landmark offset, m, against the 5 m of MR-6)
- Merge distance: features closer than (10) m count as one
- Visibility from above: (canopy, snow, ice, shadow, glare)
- Timing: one visit on one date
- Observer: (where the two counts differed, and why)
- (others)

## 8. What can and cannot be concluded

**The biologist can conclude:**

-
-

**The biologist cannot conclude from this survey:**

- How many beavers use the site.
- That a lodge with no visible sign is unused.
- That no lodges or dams exist outside the photographed area or under cover.
-

## 9. Data availability

| Item | Where | Who may have it |
| --- | --- | --- |
| Raw photos and photo log |  |  |
| Stitched map |  |  |
| Annotation file and feature table |  |  |
| Exact coordinates |  |  |
| Code and synthetic test data | public repository: |  |
| Autopilot parameters and mission files | public repository, cleaned: |  |

**Reviewed by the biologist contact on (date). Their comments:**
