# Mission brief

**Time: 15 minutes in the setup session to draft, then homework to visit the site and ask for the launch spot.**

[MISSION.md](../MISSION.md) holds the mission: map the stands of invasive common reed (Phragmites) on one stretch of Charles River marsh, and optionally repeat the flight in July for invasive water chestnut. The mission is chosen. You do not need an agency or anyone else to sign off before you start. This file takes you through three jobs: read the mission, choose the site from a map, and ask the owner of the launch spot for written permission.

The build for Module 0 is the mission requirements, written down for your site: **what to detect, over what area, for how long.**

Do not edit MISSION.md during the setup session. Work in the worksheet below. If you later change a value in MISSION.md, note the date and the reason next to the change, and check its "If the mission changes" table for the lessons that change with it.

## 1. Read the mission

Read [MISSION.md](../MISSION.md) from top to bottom with a pen. Then answer these on paper without looking back. If you cannot, read that section again.

1. What are the two flights, and in which season is each one flown? Which one is the capstone?
2. Why do reed stands show in late winter? Why is water chestnut absent then?
3. What are the four things MR-12 says you hand over?
4. Who gets the data, and when do you contact them: before the survey or after it?
5. What is the one permission you need before you start, and which requirement asks for it?
6. What does MR-10 tell you to do before each flight, and what makes you stop?
7. The section "What the research showed" says how its sources were read. What does that mean you must do before you cite one?

Two points to carry into every later module:

- **Nobody is asked up front.** You take the finished map to the people in "Who gets the data" after the survey. If nobody answers, the survey is still complete.
- **You apply the wildlife limits yourself.** MR-3 and MR-10 are written, conservative values. You apply them by looking at the site before each flight. If someone who knows the site gives you stricter limits, use theirs.

## 2. Choose the site from a map

Open an online map with a satellite view and follow the Charles River. Find two or three candidate stretches and test each one against the "Choosing the site" list in MISSION.md. Use this table, one column per candidate. Copy it to `build-record/mission/site-choice.md`.

| Test, from "Choosing the site" | How to check it today | Candidate 1 | Candidate 2 |
| --- | --- | --- | --- |
| A stretch of the Charles River or its marsh, 3 hectares or less per flight (MR-4) | Measure the stretch with the map's measuring tool. One hectare is 100 m x 100 m. Write the area and the number of flights |  |  |
| Reed you can see from the bank or a trail | On the map, find a trail, a road edge or a bank beside the marsh. Mark it "to walk". Only a visit settles this |  |  |
| A dry, open launch spot whose owner gives written permission | Find a field, a lawn or a parking area beside the marsh. Find out who owns it: private, town conservation land, or state. Write the owner |  |  |
| The launch spot is not on land run by the state parks agency (DCR) | DCR land is reported to need a special use permit for takeoff and landing. Avoid it unless you get one |  |  |
| Airspace you may fly in | Look the spot up in an FAA-approved B4UFLY app (see the checklist in part 5). Write the result and the date |  |  |
| No people under the flight lines | Look for houses, paths, boat launches and roads under the stretch. Note where paddlers could be in July |  |  |
| You can see the whole stretch from one standing point (MR-9) | Look for tree lines between the launch spot and the far end of the stretch |  |  |

Then visit the best candidate on foot. This is homework. Stay on the bank or the trail. On the visit:

- Find the reed. Phragmites is a tall reed. In winter its stems stay standing and tan, with feathery seed plumes at the top. Photograph each stand you can see with your phone, with location turned on.
- Pace or estimate the width of the smallest stand you can see. MR-1 asks for stands 2 m across or larger.
- Stand on the launch spot. Check that it is dry and open, and that you can see the whole stretch.
- Walk the edge and look for large stick nests in trees or on platforms (osprey, heron) and for swans or geese on the marsh. Note what you see and where. An active nest within 200 m of the flight lines means no flight (MR-10). In winter most nests are empty, so write the nest position down and look again before each flight.

Record the people you deal with in `build-record/mission/contacts.md`: organization, type, public contact route, date written, date answered, what they said. It holds two groups: the owner of each candidate launch spot now, and the people in "Who gets the data" later. Do not put anyone's personal phone number or home address in the repository.

## 3. Ask for the launch spot

MR-11 needs written permission from the owner of the launch spot in the build record. Write to an office or a published address, not to a person's private account. For town conservation land, that is the conservation commission.

Keep it short. Say what you are, exactly what you ask for, and what the owner gets back. A draft to adapt:

> I am a teacher building a small survey drone as a self-study project, and I am studying for the FAA remote pilot certificate. I would like to take off and land at [the spot] to photograph the marsh beside it from 60 m up, and make a map of the stands of invasive common reed (Phragmites). The aircraft weighs 2 kg or less, each flight lasts 12 minutes or less, and I take off and land on dry ground, never in the marsh. I would fly on one or two days in late winter or early spring, and I may ask to repeat the flight in July to map water chestnut. I will send you the finished map of your land. Could you reply in writing to say whether I may, with any conditions, and tell me whether any drone rule or permit applies on this land?

Change every fact that is not true for you. Do not promise a date. The aircraft does not exist yet.

When the answer comes, save it in `build-record/mission/` and read it for conditions. A condition from the owner is a requirement. If the owner gives a stricter wildlife limit than MR-10, write it into the worksheet and use it.

## 4. Requirements worksheet

Copy this table to `build-record/mission/requirements-worksheet.md`. In the session, fill the "My draft" column from the map and mark each row **keep**, **change** or **check on site**. After the site visit and the owner's answer, fill the last two columns.

The three build questions are marked. Each needs a number today, even if it is an estimate with "check on site" beside it.

| ID | Value in MISSION.md | What settles it for your site | My draft (keep, change to ..., or check on site) | Value for my site | Source and date |
| --- | --- | --- | --- | --- | --- |
| MR-1 **What to detect** | Phragmites stands 2 m across or larger. On the July flight, water chestnut patches 2 m across or larger | The smallest stand you saw from the bank |  |  |  |
| MR-2 | Ground sample distance of 3 cm or smaller | The camera numbers in AIRCRAFT.md and the height in MR-3 |  |  |  |
| MR-3 | 60 m survey height, never below 50 m over the marsh, never above 120 m | Tree height around the site, and any condition from the owner |  |  |  |
| MR-4 **Over what area** | Up to 3 hectares per flight. Site area: ______ hectares, so ______ flights | Your map measurement |  |  |  |
| MR-5 | 75% overlap along the line, 65% between lines | None. Set by the stitching |  |  |  |
| MR-6 | Position error 5 m or smaller | None. Set by the patch table |  |  |  |
| MR-7 **For how long** | 12 minutes or less per flight, landing with 30% battery or more. Reed flight window: ______ to ______ | Your start date plus 12 weeks, while the reed still stands tan |  |  |  |
| MR-8 | Takeoff weight 2.0 kg or less | None. Set by the aircraft |  |  |  |
| MR-9 | Daylight, in sight, wind 8 m/s or less, no rain or snow | The standing point you chose on the visit |  |  |  |
| MR-10 | Take off and land on dry open ground. Walk the edge and look before each flight. No flight with an active nest of a large bird within 200 m of the flight lines. Stop and leave if any animal reacts | What you saw on the visit, and any stricter limit from the owner |  |  |  |
| MR-11 | Certificate, registration and marking, Remote ID, written permission from the owner of the launch spot | The owner's written answer, and the checklist below |  |  |  |
| MR-12 | Stitched map, table of patches with coordinates and area, ground check of a sample of patches from the bank, field report | The trail or bank you can reach patches from |  |  |  |

Rules for filling it in:

- The wildlife limits in MR-10 are a floor. A stricter limit from the owner, or from anyone who knows the site, replaces the written value even if it makes the survey harder. Design rule 5: limits are never traded for better data.
- The 120 m ceiling in MR-3 is the FAA limit of 400 feet above ground level in [14 CFR 107.51](https://www.ecfr.gov/current/title-14/section-107.51). You can raise your own floor. Nobody can raise that ceiling without an FAA waiver.
- If you raise the survey height above 60 m, MR-2 gets harder. Work out the new ground sample distance with the formula in [AIRCRAFT.md](../AIRCRAFT.md) (height x 1.4 micrometers / 4.74 mm) before you commit to it.
- To size MR-4, measure the candidate site on a map. One hectare is 100 m x 100 m. Write the area and the number of flights at 3 hectares each.

**Done for the session** when all 12 rows have an entry in "My draft" and the three marked rows each have a number.

## 5. Site permission checklist

Three different authorities are involved, and each answers a different question. All three must say yes.

| Authority | Question it answers |
| --- | --- |
| The landowner or land manager | May I stand here, take off and land here, and be on this land with this equipment? |
| The FAA | May an aircraft be in this airspace, at this height, today? |
| Wildlife and land rules (federal, state, local) | Is flying a drone, or approaching wildlife, restricted on this kind of land or near this species? |

Copy the checklist to `build-record/mission/site-permission.md`.

**Landowner**

- [ ] The owner or manager of the takeoff and landing spot is identified. Name of organization: ____________
- [ ] The owner or manager of the land under the whole flight path is identified and written in `contacts.md`. If it is a different owner, tell them what you plan. They get the map of their land afterwards.
- [ ] Permission is **in writing** (a letter or an email from the organization) and names the place, the dates or window, what you may do, and any conditions. A copy is in `build-record/mission/`. MR-11 requires this.
- [ ] The written permission also says, in the land manager's own words, which drone rules apply on that land: the agency regulation, permit or policy by name, or a plain statement that there is none. Ask for that sentence. State and local rules could not be looked up for this course, so the land manager's written statement is your record of them.
- [ ] You have asked whether the organization has its own drone policy or permit form.
- [ ] You know where the neighbors are and whether the flight path can stay off their land. Flying over houses and yards you have no permission for is not part of this mission.

**Airspace (FAA)**

- [ ] The site is looked up in an FAA-approved B4UFLY app, listed on the [FAA B4UFLY page](https://www.faa.gov/uas/getting_started/b4ufly). Result written down with the date.
- [ ] Airspace class at the site: ______. Class G (uncontrolled) needs no authorization. Class B, C, D, or the surface area of Class E around an airport, needs authorization before flight under [14 CFR 107.41](https://www.ecfr.gov/current/title-14/section-107.41).
- [ ] If authorization is needed: the site is covered by [LAANC](https://www.faa.gov/uas/getting_started/laanc) (near real-time approval through an FAA-approved provider), or you will apply through [FAADroneZone](https://faadronezone-access.faa.gov/), which the FAA says has historically taken up to eight weeks. The altitude the grid allows at the site is ______ ft. If it is at or above your survey height, LAANC can approve in near real time. If it is lower, a Part 107 pilot can file a "further coordination" request through a LAANC provider, at least 72 hours and up to 90 days ahead, and the answer may be no. Prefer a site that needs neither.
- [ ] Nearest airport, heliport or seaplane base: ____________, ______ km away.
- [ ] No prohibited area, restricted area or standing flight restriction covers the site ([14 CFR 107.45](https://www.ecfr.gov/current/title-14/section-107.45) and [107.47](https://www.ecfr.gov/current/title-14/section-107.47)).
- [ ] You know that this check is repeated on the day of every flight. Temporary flight restrictions appear at short notice.

Week 3 of the [FAA study plan](../faa-study/study-plan.md) has you read the sectional chart for this site. Until then, the app result is enough to choose between candidate sites.

**Places drones are banned or restricted**

The FAA controls the airspace. Whoever manages the land controls whether you may launch, land or operate from it, and wildlife law applies wherever you are. Check each of these for your site:

- [ ] **National Park Service land.** The FAA's Aeronautical Information Manual ([paragraph 7-5-6](https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap7_section_5.html)) says landing an aircraft on lands or waters administered by the National Park Service is prohibited without authorization from the agency. The NPS's own page, [Uncrewed Aircraft in the National Parks](https://www.nps.gov/articles/unmanned-aircraft-in-the-national-parks.htm), could not be opened for this course. It is reported to say that launching, landing or operating an uncrewed aircraft is prohibited in every kind of NPS unit, including national seashores, historic sites and recreation areas, unless the superintendent approves in writing. Treat NPS land as closed. The site is not NPS land: ______
- [ ] **National wildlife refuges.** [50 CFR 27.34](https://www.ecfr.gov/current/title-50/section-27.34) prohibits unauthorized landing or takeoff of aircraft on a refuge, and unauthorized flight at heights that harass wildlife. [50 CFR 27.51](https://www.ecfr.gov/current/title-50/section-27.51) prohibits disturbing any animal on a refuge except by special permit. The Fish and Wildlife Service page [May I fly a drone on a national wildlife refuge?](https://www.fws.gov/faq/may-i-fly-drone-national-wildlife-refuge) could not be opened for this course. The site is not a refuge, or the refuge manager has given written authorization: ______
- [ ] **Other federal land.** The same AIM paragraph says landing on Forest Service land needs that agency's authorization, and asks pilots to stay 2,000 ft above wilderness and primitive areas. Bureau of Land Management land and military land have their own rules, which were not looked up. If the site is on or beside federal land, find the managing office and ask.
- [ ] **State land.** State parks, state forests, wildlife management areas and reservoir or watershed land often ban or restrict drones, or require a permit. The rules differ from state to state and between agencies in the same state. In Massachusetts, land run by the state parks agency (DCR) is reported to need a special use permit for takeoff and landing, so do not launch from it unless you get one. Find the rule for the agency that manages your site and save a copy or a link: ____________
- [ ] **Local rules.** Towns, cities, counties and park districts may restrict takeoff and landing on their property by ordinance or bylaw. Ask the conservation commission or parks department: ____________
- [ ] **Protected species.** Federal and state laws protect some species from disturbance wherever they are, on public or private land. Apply MR-10: on your site visit you walked the edge and wrote down every large nest you saw and its distance from the flight lines. If an active nest is within 200 m, move the flight lines or choose another site. If the owner or anyone who knows the site tells you of a nest or gives a stricter distance, use theirs. Nests seen: ____________
- [ ] **Permit for the survey itself.** Your permission request asks the owner whether any permit applies on that land. Their written answer: ____________

**State and local land rules vary and change.** Nothing in this file tells you what your state, town or landowner allows, and state websites could not be opened when this course was checked. The record that counts is the land manager's written permission with the applicable rule named in it (see the Landowner list above). Keep it in the build record. No written statement of the rules, no flight.

**Done** when every line has a written answer and the written landowner permission is in `build-record/mission/`. The first outdoor flight at the survey site cannot happen before that. Test flights in Modules 4 and 5 happen at a different place, on open ground away from the marsh, and that place needs the same checklist: landowner, airspace, land rules.

## 6. If the owner does not answer

An answer takes time. Send the request in the first week. Follow up once after two weeks, and write to the owner of your second candidate at the same time. If there is still no launch spot by the start of Module 5, tell the tutor and plan Module 6 around the stand-in target in AIRCRAFT.md (the 2 m x 2 m tarp) at your test site. That still exercises the aircraft, the flight plan and the data steps. It does not give you a reed map, and the survey site is never flown without the owner's written permission.

This is the only answer the mission waits for. The people in "Who gets the data" are contacted after the survey, and if they do not answer the survey is still complete.

### Sources

- FAA, B4UFLY (approved apps for checking where you can fly): https://www.faa.gov/uas/getting_started/b4ufly
- FAA, UAS Data Exchange (LAANC): https://www.faa.gov/uas/getting_started/laanc
- FAADroneZone: https://faadronezone-access.faa.gov/
- 14 CFR Part 107 (eCFR): https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-107
- FAA, Aeronautical Information Manual, paragraph 7-5-6, Flights Over Charted U.S. Wildlife Refuges, Parks, and Forest Service Areas (read 2026-12-06): https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap7_section_5.html
- FAA, Part 107 Airspace Authorizations (read 2026-12-06): https://www.faa.gov/uas/commercial_operators/part_107_airspace_authorizations
- National Park Service, Uncrewed Aircraft in the National Parks (not opened): https://www.nps.gov/articles/unmanned-aircraft-in-the-national-parks.htm
- National Park Service, Uncrewed Aircraft Systems (aviation program, not opened): https://www.nps.gov/orgs/aviationprogram/unmanned-aircraft-systems.htm
- US Fish and Wildlife Service, May I fly a drone on a national wildlife refuge? (not opened): https://www.fws.gov/faq/may-i-fly-drone-national-wildlife-refuge
- 50 CFR Part 27, prohibited acts on national wildlife refuges (eCFR, sections 27.34 and 27.51 read 2026-12-06): https://www.ecfr.gov/current/title-50/chapter-I/subchapter-C/part-27
- The FAA and eCFR items above were read on 2026-12-06. Items that could not be opened are listed in [TO-VERIFY.md](TO-VERIFY.md).
