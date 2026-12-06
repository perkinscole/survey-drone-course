# Mission

**Status: placeholder.** The spec leaves the research question, site and payload as open decisions. This file fills them with a default so the course could be written. Confirm or replace each item with a biologist, land trust or agency in Module 0. If the mission changes, the notes at the bottom say which lessons change with it.

## Research question

**How many beaver lodges and dams are on the survey wetland, where are they, and which lodges show signs of current use?**

Why this default:

- Lodges and dams do not move, so a slow first aircraft can photograph them.
- They are large (a lodge is usually several meters across), so a low-cost visual camera can resolve them.
- They are easiest to see with leaves off the trees, which matches a winter and early spring course.
- Land trusts and town conservation staff track beaver activity because it changes water levels, so the count is useful to someone.

Signs of current use that show in photos: a food cache (a pile of cut branches in the water next to the lodge), fresh mud or freshly cut sticks on the lodge, and a maintained dam holding water.

## Payload decision

**Visual camera only**, pointing straight down, on a Raspberry Pi companion computer. No thermal camera and no tag receiver. This keeps the parts inside the budget. Module 2 still teaches thermal imaging and tag telemetry at the bench so you can choose them for a later mission.

## Budget

**Ceiling: $1,800** for parts, tools and fees, the top of the estimate in the spec. PARTS.md is priced against it. On 2026-12-06 its expected total was **$1,839.19, which is $39.19 over**, and most prices in it are estimates. Whether to cut, borrow or raise the ceiling is your decision. See the top of [PARTS.md](PARTS.md).

## Mission requirements

Lessons cite these by number. Module 7 turns them into a verification matrix.

| ID | Requirement | Value |
| --- | --- | --- |
| MR-1 | Detect | Beaver lodges and dams 2 m across or larger |
| MR-2 | Image detail | Ground sample distance (the ground width one pixel covers) of 3 cm or smaller |
| MR-3 | Survey height | 60 m above ground. Never below 50 m over the wetland. Never above 120 m (the 400 ft FAA limit) |
| MR-4 | Coverage | Up to 3 hectares per flight, in straight parallel lines (transects). Larger sites take more flights, so a 6 hectare site is two flights |
| MR-5 | Overlap | Photos overlap 75% along the line and 65% between lines, so they can be stitched into one map |
| MR-6 | Position stamp | Every photo is logged with latitude, longitude, height and time. Position error 5 m or smaller |
| MR-7 | Flight time | Survey flight of 12 minutes or less, landing with at least 30% battery left |
| MR-8 | Weight | Takeoff weight 2.0 kg or less |
| MR-9 | Conditions | Daylight, aircraft in sight at all times, wind 8 m/s (about 18 mph) or less, no rain or snow falling |
| MR-10 | Wildlife | Take off and land at least 100 m from any lodge. No flight if the biologist reports nesting birds within 200 m. Stop and leave if any animal reacts to the aircraft |
| MR-11 | Legal | FAA remote pilot certificate held, aircraft registered and marked, Remote ID broadcasting, written site permission in the build record |
| MR-12 | Data out | A stitched map, a table of lodges and dams with coordinates, and a field report |

MR-4 and MR-7 are planning estimates. Module 3 measures the real hover time on the thrust stand and Module 5 measures it in flight. If the measured time is short, reduce the area per flight. Do not cut the 30% battery reserve.

MR-3 and MR-10 are starting values written without a biologist. Design rule 5 says a biologist sets them. Replace them in Module 0 or Module 6 Lesson 1, whichever comes first.

## Still open

- [ ] A biologist, land trust or agency contact who confirms the question and the wildlife limits.
- [ ] The survey site, and written permission to fly there.
- [ ] Where the bench lives, and where batteries are charged and stored.
- [ ] Which fabrication tools you can use. The course assumes access to a 3D printer and a small fiberglass layup kit.
- [ ] Whether to take the stretch module.
- [ ] Start date and which three days each week.

## If the mission changes

| Change | What to rewrite |
| --- | --- |
| Different animal or sign, still visual | MR-1, MR-2 and MR-3 here. Module 2 Lesson 2 and Lesson 4 build tasks. Module 4 Lesson 4 detector. Module 6 Lesson 3 |
| Thermal camera | PARTS.md (adds roughly $250 to $2,000 or more depending on the camera), Module 2 Lesson 2 build task, weight budget in Module 3 Lesson 1 |
| Tag telemetry receiver | PARTS.md, Module 2 Lesson 3 build task, antenna mount in Module 3, flight pattern in Module 4 and Module 6 |
| Larger site | MR-4 and MR-7. Module 3 Lesson 1 battery sizing. Module 6 Lesson 1 flight plan |
