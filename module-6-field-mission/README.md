# Module 6: Field mission and telling (Weeks 11 to 12)

**Outcome:** you can run a research flight and present the result.

**What gets built:** the reed survey flown, the data processed into a stitched map and a table of patches with areas, a ground check, a field report sent to the people who can use it, and three videos.

**The gap this module closes:** a survey needs a question, a written protocol and limits on disturbing animals, fixed before any data exists. Nobody sets them for you. You apply MR-10 yourself by looking at the site, and you apply the flight rules on a real day at a real marsh.

## Where you start

- The aircraft is inspection-ready, with a build record and a completed test card series (Module 5).
- You hold the FAA remote pilot certificate. **If you do not, every outdoor flight in this module waits.** You can still do Lesson 1, the props-off half of Lesson 2, and Lessons 3 and 4 on the synthetic dataset. There is no way around MR-11.
- The mission in [MISSION.md](../MISSION.md) is chosen: map the stands of common reed (Phragmites) on one stretch of Charles River marsh. You need nobody's sign-off to start. The one permission you need up front is written permission from the owner of the launch spot (MR-11). MR-3 (height) and MR-10 (wildlife limits) are yours to apply at the site.

## Session order

| # | Session | Where | What comes out |
| --- | --- | --- | --- |
| 1 | [Lesson 1: Mission planning from a site walk](lesson-1-mission-planning.md) | Laptop | Site flight plan flown in SITL, go or no-go sheet, dated protocol, source log |
| 2 | [Lesson 2: Flying the survey and handling failures](lesson-2-flying-the-survey.md) | Test field | Rehearsal over the tarp, with a called stop |
| 3 | [Build Session A: the survey flight](build-session-a.md) (flight session) | Survey site | The survey dataset, or a recorded no-go and the fallback |
| 4 | [Lesson 3: Turning raw data into a patch table and a map](lesson-3-data-to-counts.md) | Laptop, then a walk on the bank | Coverage report, stitched map, patch table with areas from two observers, ground check |
| 5 | [Lesson 4: The field report and the case study videos](lesson-4-report-and-videos.md) | Laptop, camera | Field report draft, the email draft to the watershed association, three beat sheets, publication checklist first pass |
| 6 | [Build Session B: fault hunt and capstone assembly](build-session-b.md) (fault hunt) | Laptop | Five planted data faults found, seven capstone outputs assembled, report and map sent, repository published |

Weather decides the calendar. Lessons 3 and 4 can run before Build Session A on the rehearsal dataset if the survey day slips.

## Before the module (homework in week 10)

- Do the **site reconnaissance**, alone and on foot, with no aircraft. Bring a phone, binoculars and a notebook. Stay on the bank, a trail or other dry ground.
  1. Walk the edge of the stretch you chose in Module 0. Photograph each reed stand you can see, with the phone's location switched on. Common reed is a tall reed whose stems stay standing and tan through the winter, with feathery seed plumes.
  2. Apply MR-10 by looking. Scan for nests of large birds (osprey, heron, swan, goose) within 200 m of where the flight lines will go. Mark each one on your map and note whether a bird is using it.
  3. Find a launch spot: dry, open ground outside the marsh, with a clear view of the whole stretch.
  4. Pick three to six **ground check points**: places on the bank or a trail where you can stand and see a reed stand clearly. Record the phone position and a photo at each.
  5. Note where people walk, park or boat.
- Ask the owner of the launch spot for written permission, naming the dates (MR-11). A dated email is enough.
- Find a second person for the rehearsal, the survey day and 15 minutes of marking the map.
- Install Docker and run `docker pull opendronemap/odm` once (a large download), and install QGIS. Lesson 3 has the details.
- `pip install pillow piexif matplotlib pytest`, then run the tests in [code/](code/README.md).

## Tools and parts

Nothing new is added to the aircraft. Field items:

- Bought in [PARTS.md](../PARTS.md), order 4: the wind meter (handheld anemometer), the brown tarp and stakes, pack B. The spare propellers come from order 3.
- Not bought. PARTS.md lists these under "Use what you own", with a price if you have to buy one: an insulated cooler that holds the metal battery box, a thermometer, hand warmers, a first aid kit, four cones or stakes, a takeoff pad (a doormat or a square of plywood), binoculars (borrow).
- Two phones or radios for pilot and observer
- A phone app that displays Remote ID broadcasts
- First aid kit
- A second storage drive for the on-site data copy

Check [PARTS.md](../PARTS.md) for which of these are already on the list. Anything missing there is listed in this module's report to the course builder.

## Files

| Path | What it is |
| --- | --- |
| `templates/survey-protocol.md` | The one-page protocol you write and date before the flight |
| `templates/go-no-go.md` | Gates, kit list, on-site checks with measured values, disturbance log |
| `templates/crew-brief.md` | The two-minute brief read before every flight |
| `templates/field-report.md` | Nine-section report, and the email draft that sends it |
| `templates/video-shot-lists.md` | Beat sheets and shot lists for the three videos |
| `templates/publication-checklist.md` | What to remove before anything is public |
| `templates/capstone-checklist.md` | The seven capstone outputs, and who the data was sent to |
| `code/` | Coverage check, geotagging, patch table with areas, fault planting, synthetic data and tests |
| `tutor/` | One tutor prompt per lesson |
| `diagrams/` | SVG diagrams used by the lessons |
| `PHOTOS-NEEDED.md` | Shot list |
| `TO-VERIFY.md` | What was checked at its source on 2026-12-06, what was corrected, and what is still open |

## Definition of done for the module

1. A survey protocol written and dated before the survey flight, with your site reconnaissance notes, the height and wildlife limits you will fly by, and the written permission for the launch spot, in `build-record/mission/`.
2. A rehearsal flight and a survey flight flown by that protocol, each with a go or no-go sheet, a test card and a flight log row. A survey day scrubbed by the rules, with the fallback done and a new date booked, also counts, and is stated as such.
3. A dataset whose coverage report shows mean along-track overlap of 75% or more, cross-track overlap of 65% or more and no photo below the height floor, or a report that says exactly where it fell short.
4. A stitched map, a table of patches with center coordinates and area in square meters from two observers, a ground check that says how many of the visited patches were really reed, and a measured position offset against the 5 m of MR-6.
5. A field report with all nine sections, sent with the map to the people in MISSION.md "Who gets the data", with the date sent in the build record. If nobody answers, the survey is still complete.
6. Five of five planted data faults found in Build Session B before the answer key was opened.
7. The capstone checklist at seven of seven, or with dated open items, and a public repository that passed the publication checklist with zero open lines.

## Limits that apply to every session here

- Wildlife limits are never traded for better data. A stopped or scrubbed flight is a correct result.
- No flight at the site without the certificate, registration, a working Remote ID module, written permission for the launch spot and the dated protocol.
- No flight if you see an active nest of a large bird within 200 m of the flight lines. Nobody walks into the marsh.
- Raw data is never edited. Checks that fail are reported, not tuned until they pass.
- Nothing that identifies a person is published without their agreement, and the site is named or shown only as the launch spot's owner agreed.
