# Module 6: Field mission and telling (Weeks 11 to 12)

**Outcome:** you can run a research flight and present the result.

**What gets built:** the survey flown, the data processed into a map and a table, a field report, and three videos.

**The gap this module closes:** a survey needs a question, a protocol and limits on disturbing animals, set with a biologist. It also needs the flight rules applied on a real day at a real site.

## Where you start

- The aircraft is inspection-ready, with a build record and a completed test card series (Module 5).
- You hold the FAA remote pilot certificate. **If you do not, every outdoor flight in this module waits.** You can still do Lesson 1, the props-off half of Lesson 2, and Lessons 3 and 4 on the synthetic dataset. There is no way around MR-11.
- The mission in [MISSION.md](../MISSION.md) is still a placeholder until a biologist confirms it. Lesson 1 is where that happens if it has not happened already. MR-3 (height) and MR-10 (wildlife limits) are theirs to set.

## Session order

| # | Session | Where | What comes out |
| --- | --- | --- | --- |
| 1 | [Lesson 1: Mission planning with a biologist](lesson-1-mission-planning.md) | Laptop | Site flight plan flown in SITL, go or no-go sheet, protocol sent for sign-off |
| 2 | [Lesson 2: Flying the survey and handling failures](lesson-2-flying-the-survey.md) | Test field | Rehearsal over the tarp, with a called stop |
| 3 | [Build Session A: the survey flight](build-session-a.md) (flight session) | Survey site | The survey dataset, or a recorded no-go and the fallback |
| 4 | [Lesson 3: Turning raw data into counts and maps](lesson-3-data-to-counts.md) | Laptop | Coverage report, stitched map, feature table with two observers |
| 5 | [Lesson 4: The field report and the case study videos](lesson-4-report-and-videos.md) | Laptop, camera | Field report draft, three beat sheets, publication checklist first pass |
| 6 | [Build Session B: fault hunt and capstone assembly](build-session-b.md) (fault hunt) | Laptop | Five planted data faults found, seven capstone outputs assembled, repository published |

Weather decides the calendar. Lessons 3 and 4 can run before Build Session A on the rehearsal dataset if the survey day slips.

## Before the module (homework in week 10)

- Book 15 minutes with your biologist, land trust or agency contact for the week of Lesson 1.
- Ask the landowner or land manager for written permission, naming the dates.
- Find a second person for the rehearsal, the survey day and 15 minutes of counting.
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
| `templates/survey-protocol.md` | The one-page protocol the biologist signs |
| `templates/go-no-go.md` | Gates, kit list, on-site checks with measured values, disturbance log |
| `templates/crew-brief.md` | The two-minute brief read before every flight |
| `templates/field-report.md` | Nine-section report |
| `templates/video-shot-lists.md` | Beat sheets and shot lists for the three videos |
| `templates/publication-checklist.md` | What to remove before anything is public |
| `templates/capstone-checklist.md` | The seven capstone outputs |
| `code/` | Coverage check, geotagging, count table, fault planting, synthetic data and tests |
| `tutor/` | One tutor prompt per lesson |
| `diagrams/` | SVG diagrams used by the lessons |
| `PHOTOS-NEEDED.md` | Shot list |
| `TO-VERIFY.md` | What was checked at its source on 2026-12-06, what was corrected, and what is still open |

## Definition of done for the module

1. A survey protocol signed by a biologist or agency contact, with their values for height and wildlife limits, in `build-record/mission/`.
2. A rehearsal flight and a survey flight flown by that protocol, each with a go or no-go sheet, a test card and a flight log row. A survey day scrubbed by the rules, with the fallback done and a new date booked, also counts, and is stated as such.
3. A dataset whose coverage report shows mean along-track overlap of 75% or more, cross-track overlap of 65% or more and no photo below the height floor, or a report that says exactly where it fell short.
4. A stitched map, a table of lodges and dams with two observers' counts, and a measured position offset against the 5 m of MR-6.
5. A field report with all nine sections, reviewed by the biologist contact.
6. Five of five planted data faults found in Build Session B before the answer key was opened.
7. The capstone checklist at seven of seven, or with dated open items, and a public repository that passed the publication checklist with zero open lines.

## Limits that apply to every session here

- Wildlife limits are never traded for better data. A stopped or scrubbed flight is a correct result.
- No flight at the site without the certificate, registration, a working Remote ID module, written site permission and the signed protocol.
- Raw data is never edited. Checks that fail are reported, not tuned until they pass.
- Nothing that locates a sensitive site or identifies a person is published without their agreement.
