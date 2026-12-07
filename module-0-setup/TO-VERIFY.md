# To verify: Module 0

**Checked on 2026-12-06.** When this module was written no website could be opened. On 2026-12-06 the items below were checked against the rule text (eCFR API, Title 14 as amended through 2026-11-23 and Title 50 through 2026-12-03) and the FAA's pages. Sites outside the FAA, eCFR and a short list of technical hosts could still not be opened, so some items remain open. Each open item has a step in the lesson that makes it safe without a check.

## Confirmed

| Claim | File | Read at (2026-12-06) |
| --- | --- | --- |
| The FAA lists approved B4UFLY apps on its B4UFLY page (six providers on this date) | diagnostic.md, mission-brief.md | https://www.faa.gov/uas/getting_started/b4ufly |
| Class B, C, D and the surface area of Class E designated for an airport need prior authorization. Class G is not named, so it needs none | mission-brief.md | 14 CFR 107.41 |
| 400 ft above ground level limit | mission-brief.md | 14 CFR 107.51(b). It is waivable: 107.205 lists 107.51 |
| National wildlife refuges: unauthorized takeoff or landing of aircraft, and flight at heights that harass wildlife, are prohibited (27.34). Disturbing any animal is prohibited except by special permit (27.51) | mission-brief.md | 50 CFR 27.34 and 27.51 |
| Landing an aircraft on lands or waters administered by the National Park Service, the Fish and Wildlife Service or the Forest Service is prohibited without the agency's authorization | mission-brief.md | FAA Aeronautical Information Manual 7-5-6: https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap7_section_5.html |
| Part 107 has no flight logbook requirement for this kind of operation. 107.7, 107.9 and 107.49 as summarized | build-record-setup.md | 14 CFR Part 107, whole part read |
| The Remote ID module must be on an FAA-accepted declaration of compliance, and the list is at uasdoc.faa.gov/listDocs. The BlueMark db120 is on it (Broadcast Module, accepted, RID000000058) | homework.md | 14 CFR 89.115(a)(1)(i), https://www.faa.gov/uas/getting_started/remote_id, https://uasdoc.faa.gov/listDocs |

## Corrected

| What changed | Old | New | Source |
| --- | --- | --- | --- |
| What to do when the LAANC grid altitude is below the survey height | "the site does not work" | A Part 107 pilot can file a further coordination request through a LAANC provider, at least 72 hours and up to 90 days ahead. FAADroneZone requests have historically taken up to eight weeks | https://www.faa.gov/uas/commercial_operators/part_107_airspace_authorizations and https://www.faa.gov/uas/getting_started/laanc |
| Source for the refuge rule | attributed to a Fish and Wildlife Service page that was never opened | stated from the text of 50 CFR 27.34 and 27.51 | eCFR |
| Source for the National Park Service rule | attributed to an NPS page that was never opened | the confirmed part is stated from AIM 7-5-6, and the NPS page is marked as not opened | AIM 7-5-6 |
| 107.7 summary | "show your certificate and identification on request" | also carry them when you fly | 14 CFR 107.7(a)(1) |
| Homework step number for the IACRA account | step 1 | step 2 of faa-study/README.md | That file |

## Still unverified

| Claim | File | Why | What the lesson does about it |
| --- | --- | --- | --- |
| The National Park Service's own wording: launching, landing or operating uncrewed aircraft is prohibited in all NPS units unless the superintendent approves in writing. Whether Policy Memorandum 14-05 is still the governing document | mission-brief.md | nps.gov could not be opened | The checklist treats NPS land as closed |
| Fish and Wildlife Service drone FAQ page | mission-brief.md | fws.gov could not be opened | The regulation text was read. The checklist requires the refuge manager's written authorization |
| Bureau of Land Management and military land rules | mission-brief.md | Not looked up | "Find the managing office and ask", and the written-permission line |
| Federal and state laws protect some species from disturbance on any land. No statute is named | mission-brief.md | State and wildlife agency sites could not be opened | The learner applies MR-10 on the site visit and before each flight, and the permission request asks the owner in writing whether any rule or permit applies |
| State and local drone rules for the chosen site | mission-brief.md | State sites could not be opened | The landowner checklist now requires the land manager's written permission to name the rule that applies. No written statement, no flight |
| Land run by the Massachusetts state parks agency (DCR) needs a special use permit for takeoff and landing | mission-brief.md | The claim in MISSION.md comes from secondary sources. The state site could not be opened | The site choice table avoids DCR land for the launch spot unless a permit is in hand |
| The research sources in MISSION.md (CRWA, Army Corps, the Phragmites and water chestnut studies) | mission-brief.md | They were read as search summaries only | Part 1 of the mission brief asks what that means. Module 6 Lesson 1 has the learner open each source before citing it |
| Rosin flux smoke is an irritant and a known cause of occupational asthma | bench-setup.md | Occupational health agency sites could not be opened | The bench setup uses a fan and moving air for all soldering whatever the answer |
| ANSI/ESD S20.20 is the common industry standard for static control programs | bench-setup.md | esda.org could not be opened | The lesson says you are not building to that standard. Nothing depends on it |
| Lithium batteries ship by ground and can take longer | homework.md | Supplier sites could not be opened | Homework: read the delivery date on each order confirmation and move the start date if needed |
| VEX IQ Smart Cable contact count is left for the learner to count. No number is stated | diagnostic.md | By design | Count the contacts on the cable |

## Working numbers that are this course's choice, not a standard

These are stated as course choices in the files. They are listed so nobody later mistakes them for a rule.

- Bench top 120 cm x 60 cm, lamp, 30 cm tile.
- 1 m clear radius around the battery station and 80 cm path width. SAFETY.md says only "away from anything that burns" and "a clear path to an outside door".
- 0.1 V cell spread as the point to look closer at a pack.
- The 20 A hover current in diagnostic Task 1 is a round number for arithmetic, not a measurement.

## Lesson references

When this module was written, Modules 1 to 6 had no lesson files. diagnostic.md names lessons by topic, not by number. Once the modules exist, add the lesson numbers. Module 3 Lesson 1 (weight budget) and Module 6 Lesson 1 (flight plan) are named by number because MISSION.md names them.

## For the course builder

- PARTS.md did not exist when homework.md was written. Its safety item names follow SAFETY.md.
- `build-record/mission/` was added to the build record structure to hold the written site permission MR-11 asks for.
