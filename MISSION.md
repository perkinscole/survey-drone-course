# Mission

**Status: chosen.** You do not need a biologist, an agency or anyone's sign-off to start. You build the aircraft, fly the survey, and take the finished map to the people named under "Who gets the data" at the end. The only permission you need up front is from whoever owns the ground you take off from (MR-11).

## Research question

**Where are the stands of invasive common reed (Phragmites) on one stretch of Charles River marsh, how much ground does each stand cover, and where is the invasive water chestnut on the same stretch in summer?**

The survey has two flights of the same site:

1. **Reed flight, end of the course (late winter or early spring).** Phragmites stems stay standing all winter and turn tan, so the stands show against the flattened marsh around them. This is the capstone flight in Module 6.
2. **Water chestnut flight, July.** Water chestnut is a floating plant. Its rosettes cover the water surface in summer and are gone in winter. You repeat the same flight plan over the same site. This flight is after the course and is optional, but it is the one a river group can act on fastest.

Why this mission:

- **Plants do not move and do not react to the aircraft.** A slow first aircraft can photograph them, and the wildlife risk is low.
- **The stands are large.** A reed stand is usually many meters across, so a low-cost visual camera can resolve it.
- **The reed flight matches the calendar.** A course started in December or January ends while the reed is still standing dead and easy to see.
- **Someone already wants the answer.** See the next section.

## What the research showed

Read on 2026-12-06. The pages for these sources could not be opened from the course build environment, so each line below comes from a search summary of the page, not the full text. Module 6 Lesson 1 has you open each one yourself before you cite it in your report.

- **Charles River Watershed Association (CRWA)** has pulled water chestnut by hand with volunteers since 2008. In 2024, 110 volunteers pulled 33,000 lb. In 2025 the total at Red Wing Bay passed 53,000 lb. Patches are found from volunteer sightings logged in a CRWA iNaturalist project. No drone or aerial survey of the Charles was found. A CRWA document says a plan exists for the Lakes District and the Lower Basin and that no plan exists for areas upstream. That gap is the opening for this survey. Sources: [CRWA invasive species](https://crwa.org/invasive-species), [volunteer program](https://crwa.org/invasive-species/volunteer), [2025 Red Wing Bay press release](https://www.crwa.org/river-current/charles-river-watershed-association-removes-over-53000-pounds-of-invasive-plants-from-red-wing-bay-press-release).
- **Phragmites and purple loosestrife are on the Charles.** The Army Corps of Engineers draft master plan for the Charles River Natural Valley Storage Area (July 2025) lists both as invasive species present. Source: [draft master plan](https://www.nae.usace.army.mil/Portals/74/CRNVSA_MP_Draft_24July2025.pdf).
- **A plain color camera is enough for Phragmites.** Evans, Cramer, Scholl and Lentz (2024, Remote Sensing, DOI 10.3390/rs16244691) compared a color camera with a multispectral camera over salt marsh. The multispectral camera did not consistently do better. Their color flights were at 100 m. Source: [USGS publication page](https://www.usgs.gov/publications/pragmatically-mapping-phragmites-unoccupied-aerial-systems-a-comparison-invasive).
- **Low-cost drones have mapped dead Phragmites.** Brooks and others (2021, Remote Sensing, DOI 10.3390/rs13101895) used low-cost aircraft at 20 Great Lakes sites and mapped live and dead Phragmites as separate classes. Source: [USGS publication page](https://pubs.usgs.gov/publication/70221566).
- **Winter is a good season to see it.** A 2026 NEIWPCC article on a drone test in the Hudson River estuary says Phragmites stems generally stay standing over the winter, which makes them easy to identify, and that short young stands may be missed. Source: [NEIWPCC](https://neiwpcc.org/2026/11/02/new-phragmites-mapping-approach-gets-a-test-flight-in-the-hudson-river-estuary/).
- **Drones have replaced boat surveys for water chestnut elsewhere.** The University of Vermont drone team mapped water chestnut in the Lake Champlain basin for the Vermont Department of Environmental Conservation. Source: [UVM ScholarWorks](https://scholarworks.uvm.edu/items/3091a957-5636-4352-a0bb-6611668419c6).

## Who gets the data

You contact these people **after** the survey, with a finished map in hand. Nobody has to agree to anything before you start.

| Who | What they get | How |
| --- | --- | --- |
| CRWA | The stitched map, the patch table and your two page field report | Their invasive species iNaturalist project for each patch, and an email to their fieldwork staff with the report |
| The state | Each water chestnut patch from the July flight | The Massachusetts [aquatic plant sighting report](https://www.mass.gov/info-details/report-an-aquatic-plant-sighting): 2 to 3 photos with the waterbody, town and location |
| The landowner or town conservation commission | The map of their land | Email or a printed copy, with your thanks for the launch permission |
| Anyone | The method and the build | Your public build record and capstone videos |

If nobody answers, the survey is still complete. The map, the table and the report are the result.

## Choosing the site

Pick the site in Module 0 from a map. It needs all of these:

- A stretch of the Charles River or its marsh, 3 hectares or less per flight (MR-4), with reed you can see from the bank or a trail.
- A dry, open launch spot whose owner gives you written permission. Private land or town conservation land is simplest. Land run by the state parks agency (DCR) is reported to need a special use permit for takeoff and landing, so avoid launching from it unless you get one.
- Airspace you may fly in. Module 1 and the FAA study guide show how to check.
- No people under the flight lines. A marsh in late winter is usually empty. The July flight needs a check for paddlers.

The method works on any water body with these plants. If you would rather survey a pond, a coastal marsh, or a site in Vermont, New Hampshire or Maine, keep everything and change only the site and the "Who gets the data" table.

## Payload decision

**Visual camera only**, pointing straight down, on a Raspberry Pi companion computer. No thermal camera and no tag receiver. This keeps the parts inside the budget. Module 2 still teaches thermal imaging and tag telemetry at the bench so you can choose them for a later mission.

## Budget

**Ceiling: $1,800** for parts, tools and fees, the top of the estimate in the spec. PARTS.md is priced against it. On 2026-12-06 its expected total was **$1,839.19, which is $39.19 over**, and most prices in it are estimates. Whether to cut, borrow or raise the ceiling is your decision. See the top of [PARTS.md](PARTS.md).

## Mission requirements

Lessons cite these by number. Module 7 turns them into a verification matrix.

| ID | Requirement | Value |
| --- | --- | --- |
| MR-1 | Detect | Phragmites stands 2 m across or larger. On the July flight, water chestnut patches 2 m across or larger |
| MR-2 | Image detail | Ground sample distance (the ground width one pixel covers) of 3 cm or smaller |
| MR-3 | Survey height | 60 m above ground. Never below 50 m over the marsh. Never above 120 m (the 400 ft FAA limit) |
| MR-4 | Coverage | Up to 3 hectares per flight, in straight parallel lines (transects). Larger sites take more flights, so a 6 hectare site is two flights |
| MR-5 | Overlap | Photos overlap 75% along the line and 65% between lines, so they can be stitched into one map |
| MR-6 | Position stamp | Every photo is logged with latitude, longitude, height and time. Position error 5 m or smaller |
| MR-7 | Flight time | Survey flight of 12 minutes or less, landing with at least 30% battery left |
| MR-8 | Weight | Takeoff weight 2.0 kg or less |
| MR-9 | Conditions | Daylight, aircraft in sight at all times, wind 8 m/s (about 18 mph) or less, no rain or snow falling |
| MR-10 | Wildlife | Take off and land on dry open ground, never in the marsh. Walk the edge and look before each flight. No flight if you see an active nest (osprey, heron, swan, goose or other large bird) within 200 m of the flight lines. Stop and leave if any animal reacts to the aircraft |
| MR-11 | Legal | FAA remote pilot certificate held, aircraft registered and marked, Remote ID broadcasting, written permission from the owner of the launch spot in the build record |
| MR-12 | Data out | A stitched map, a table of patches with coordinates and area in square meters, a ground check of a sample of patches from the bank, and a field report |

MR-4 and MR-7 are planning estimates. Module 3 measures the real hover time on the thrust stand and Module 5 measures it in flight. If the measured time is short, reduce the area per flight. Do not cut the 30% battery reserve.

MR-3 and MR-10 are conservative starting values. You apply them yourself by looking at the site before each flight. If someone who knows the site gives you stricter limits later, use theirs.

## Still open

- [ ] The survey site, and written permission to take off there.
- [ ] Where the bench lives, and where batteries are charged and stored.
- [ ] Which fabrication tools you can use. The course assumes access to a 3D printer and a small fiberglass layup kit.
- [ ] Whether to take the stretch module.
- [ ] Start date and which three days each week.

## If the mission changes

| Change | What to rewrite |
| --- | --- |
| Different plant, animal or sign, still visual | MR-1, MR-2 and MR-3 here. Module 2 Lesson 2 and Lesson 4 build tasks. Module 4 Lesson 4 detector. Module 6 Lesson 3 |
| Thermal camera | PARTS.md (adds roughly $250 to $2,000 or more depending on the camera), Module 2 Lesson 2 build task, weight budget in Module 3 Lesson 1 |
| Tag telemetry receiver | PARTS.md, Module 2 Lesson 3 build task, antenna mount in Module 3, flight pattern in Module 4 and Module 6 |
| Larger site | MR-4 and MR-7. Module 3 Lesson 1 battery sizing. Module 6 Lesson 1 flight plan |
