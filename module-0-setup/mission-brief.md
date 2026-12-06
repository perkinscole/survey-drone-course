# Mission brief

**Time: 15 minutes in the setup session to draft, then homework to make contact.**

[MISSION.md](../MISSION.md) holds a placeholder mission: count and map beaver lodges and dams on a wetland, and say which lodges are in use. It was written without a biologist. This file is how you turn it into a confirmed mission: who to ask, what to ask, where to write the answers, and what permission you need for the site.

The build for Module 0 is the mission requirements, written down: **what to detect, over what area, for how long.**

Do not edit MISSION.md during the setup session. Work in the worksheet below. When a biologist has confirmed or changed a value, change MISSION.md, note the date and the source next to the change, and check its "If the mission changes" table for the lessons that change with it.

## 1. Who to contact

These are types of organization. Find the ones that cover your area yourself, from their public websites. Write to an office or a published staff address, not to a person's private account.

| Type | Why they might care | What they can give you |
| --- | --- | --- |
| Town or city conservation commission, or its conservation agent | Beaver dams change water levels on town land, roads and culverts | A site on town conservation land, permission to use it, local knowledge of where beavers are active |
| Land trust (a nonprofit that owns or manages conservation land) | They monitor their properties and often lack staff time to do it | A site, written landowner permission, a stewardship staff member who can say what output is useful |
| State wildlife agency (fish and wildlife, or natural resources) | They manage beaver as a furbearer and track species of concern | Disturbance limits, the season to avoid, whether a rare species is recorded near the site, whether any permit applies |
| University lab or extension office (wildlife biology, ecology, geography or remote sensing) | Researchers and students use drone survey methods and may want a comparison data set | Method advice: altitude, overlap, how to check a count against the ground. Sometimes a co-observer |

Start with the landowner type, because without a site nothing else can be confirmed. Then take the site to the wildlife agency or a university biologist for the limits.

Record each one in `build-record/mission/contacts.md`: organization, type, public contact route, date written, date answered, what they said. Do not put anyone's personal phone number or home address in the repository.

## 2. First message

Keep it to five sentences. Say what you are, what you offer, what you need, and that their limits come first. A draft to adapt:

> I am a teacher building a small survey drone as a self-study project, and I am studying for the FAA remote pilot certificate. I would like to fly one short photo survey of a wetland to map beaver lodges and dams, and give you the map and the lodge table. I have not chosen a site, and I will not fly anywhere without written permission from the landowner. Before I design the flight, I would like 20 minutes of advice from someone who knows the wildlife there, so that the season, height and distances are set by you and not by me. Would you be willing to talk, or to point me to the right person?

Change every fact that is not true for you. Do not promise a date. The aircraft does not exist yet.

## 3. Questions for the biologist

Ask these in order. Write the answers down in their words, with numbers and units where they give them. If they do not know, write "not known" and ask who would.

**The question itself**

1. Is a count and map of beaver lodges and dams useful to you? If not, what would be?
2. What would you do differently if the count were 2 lodges, or 8? (If the answer is "nothing", the question needs changing.)
3. What signs of current use do you rely on? MISSION.md lists a food cache, fresh mud or cut sticks, and a maintained dam. Is that list right for this area?

**Season**

4. In which months should the survey be flown to see lodges and food caches best?
5. In which months must it **not** be flown? Ask about nesting birds, denning or young animals, and migration stopovers.

**Disturbance limits**

6. What is the lowest height you would accept over the wetland? MISSION.md assumes never below 50 m and a survey height of 60 m (MR-3).
7. How far from a lodge should takeoff and landing be? MISSION.md assumes 100 m (MR-10).
8. Is there a limit on how many flights, how long, or what time of day?
9. What animal behavior should make me stop and leave? Ask for specific signs, for the species that are actually there.

**Species of concern nearby**

10. Are there nesting raptors, herons, waterfowl or any protected or listed species on or near the site? How far away, and what distance do you want kept? MISSION.md assumes no flight with nesting birds within 200 m (MR-10).
11. Is the exact location of any of those species sensitive? If so, how should I handle photos and coordinates that show it?
12. Does this survey need a permit from a wildlife agency, or is landowner permission enough? Who decides?

**Output**

13. What output is useful to you: a stitched map, a table of coordinates, the raw photos, a short report? In what file format and coordinate system?
14. How accurate do the positions need to be? MISSION.md assumes 5 m (MR-6).
15. Do you have a ground count, or could someone walk the site, so the photo count can be checked?
16. May I name your organization in the field report and the videos? Is there anything I must not publish?

End by reading the limits back to them and asking: "Have I got these right, and may I write them into the mission requirements with your name or your organization as the source?"

## 4. Requirements worksheet

Copy this table to `build-record/mission/requirements-worksheet.md`. In the session, fill the "My draft" column from what you know now and mark each row **keep**, **change** or **ask**. After the conversation, fill the last two columns.

The three build questions are marked. Each needs a number today, even if it is a guess with "ask" beside it.

| ID | Placeholder value in MISSION.md | Question that sets it | My draft (keep, change to ..., or ask) | Confirmed value | Source and date |
| --- | --- | --- | --- | --- | --- |
| MR-1 **What to detect** | Beaver lodges and dams 2 m across or larger | 1, 2, 3 |  |  |  |
| MR-2 | Ground sample distance of 3 cm or smaller | 3, 13 |  |  |  |
| MR-3 | 60 m survey height, never below 50 m, never above 120 m | 6 |  |  |  |
| MR-4 **Over what area** | Up to 3 hectares per flight. Site area: ______ hectares, so ______ flights | Site choice, 8 |  |  |  |
| MR-5 | 75% overlap along the line, 65% between lines | 13 |  |  |  |
| MR-6 | Position error 5 m or smaller | 14 |  |  |  |
| MR-7 **For how long** | 12 minutes or less per flight, landing with 30% battery or more. Survey window: months ______ to ______ | 4, 5, 8 |  |  |  |
| MR-8 | Takeoff weight 2.0 kg or less | None. Set by the aircraft |  |  |  |
| MR-9 | Daylight, in sight, wind 8 m/s or less, no rain or snow | 8 (time of day) |  |  |  |
| MR-10 | 100 m from any lodge for takeoff and landing. No flight with nesting birds within 200 m. Stop if any animal reacts | 5, 7, 9, 10 |  |  |  |
| MR-11 | Certificate, registration and marking, Remote ID, written site permission | 12, and the checklist below |  |  |  |
| MR-12 | Stitched map, table of lodges and dams with coordinates, field report | 13, 16 |  |  |  |

Rules for filling it in:

- A wildlife limit from the biologist replaces the placeholder even if it makes the survey harder. Design rule 5: limits are never traded for better data.
- The 120 m ceiling in MR-3 is the FAA limit of 400 feet above ground level in [14 CFR 107.51](https://www.ecfr.gov/current/title-14/section-107.51). A biologist can raise your floor. Nobody can raise that ceiling without an FAA waiver.
- If the biologist's floor is higher than 60 m, MR-2 gets harder. Work out the new ground sample distance with the formula in [AIRCRAFT.md](../AIRCRAFT.md) (height x 1.4 micrometers / 4.74 mm) before you agree to an output.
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
- [ ] The owner or manager of the land under the whole flight path is identified. If it is a different owner, they are asked too.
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
- [ ] **State land.** State parks, state forests, wildlife management areas and reservoir or watershed land often ban or restrict drones, or require a permit. The rules differ from state to state and between agencies in the same state. Find the rule for the agency that manages your site and save a copy or a link: ____________
- [ ] **Local rules.** Towns, cities, counties and park districts may restrict takeoff and landing on their property by ordinance or bylaw. Ask the conservation commission or parks department: ____________
- [ ] **Protected species.** Ask the state wildlife agency or your biologist whether any listed species, eagle nest or nesting colony is near the site (question 10). Federal and state laws protect some species from disturbance wherever they are, on public or private land. If one is near, the biologist sets the distance, and the answer may be "not this site".
- [ ] **Permit for the survey itself.** Ask whether the survey needs a research or special use permit from the land manager or the wildlife agency (question 12): ____________

**State and local land rules vary and change.** Nothing in this file tells you what your state, town or landowner allows, and state websites could not be opened when this course was checked. The record that counts is the land manager's written permission with the applicable rule named in it (see the Landowner list above). Keep it in the build record. No written statement of the rules, no flight.

**Done** when every line has a written answer and the written landowner permission is in `build-record/mission/`. The first outdoor flight at the survey site cannot happen before that. Test flights in Modules 4 and 5 happen at a different place, away from wildlife, and that place needs the same checklist: landowner, airspace, land rules.

## 6. If nobody answers

Contact takes time. Write to three organizations in the first week, not one. Follow up once after two weeks. If there is still no site by the start of Module 5, tell the tutor and plan Module 6 around the stand-in target in AIRCRAFT.md (the 2 m x 2 m tarp) at your test site. That still exercises every mission requirement except the wildlife ones. A survey over real wildlife is never flown on limits you set yourself.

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
