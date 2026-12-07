# Module 11, Build Session A: from a forest use to requirements

**Goal:** turn one environmental use from Lesson 1 into numbered engineering requirements, do the coverage and endurance arithmetic, and check every requirement against what you have built and measured.

**Serves:** MR-2, MR-3, MR-4, MR-5, MR-7, MR-9, MR-11. You reuse them as the yardstick. None of them changes.

**You need:**

- Laptop with Python 3 and `pytest`
- `code/jungle_reqs/coverage.py` and its tests
- From your build record: measured hover time and energy use (Module 3 and Module 5), GPS scatter (Module 2), the coverage report and flight log from the reed survey (Module 6), the verification matrix (Module 7)
- Your Module 8 fixed wing design sheet, your Module 9 range log, your Module 10 simulator results
- The greatest distance at which you could still tell which way the aircraft was pointing on your Module 5 and Module 6 flights. If you did not write it down, use the longest line in your Module 6 flight plan

> **No power and no flight in this session.** Nothing is connected to a battery. This session plans a concept. It does not authorize any flight, here or abroad.

## 1. On the job (3 min)

A proposal that says "our drone will monitor 20 km of river" reaches a reviewer who has flown in forest. The reviewer does four lines of arithmetic, finds that it would take dozens of flights from launch points that do not exist, and stops reading. The proposal that survives is the one whose author did the arithmetic first, found the honest size of the job, and asked for that.

## 2. Build task (70 min)

### The use

Lesson 1 rows 6 to 10 describe one pattern, reported in Peru, Brazil and Ecuador: a satellite alert says where forest may have been cleared, and people then go to prove what is there. A patrol that walks to a clearing may meet the people who cut it. Dialogue Earth quotes an Indigenous leader in Brazil saying that monitoring could be done in safer ways, perhaps with drones.

Your concept, for this session only:

> A river community organization receives satellite alerts of possible new clearings along a **20 km reach** of river, within **300 m of the bank**. There is **no cell network**. They want each alert checked from the air and photographed, without anyone walking into the clearing.

![River reach concept](diagrams/bsa-river-reach.svg)

This is a paper concept. The place and the organization are not real. The numbers marked "assumed" are stand-ins that a real partner would replace.

### Step 1: write the requirements (15 min)

Copy this table to `build-record/mission/jungle/jr-requirements.md`. It uses the same style as MISSION.md. JR means "jungle requirement". Fill every blank marked **you**.

| ID | Requirement | Value |
| --- | --- | --- |
| JR-1 | Verify | Photograph any alerted clearing of 0.1 hectare or larger (about 32 m on a side) well enough for a person to tell cleared ground from forest |
| JR-2 | Image detail | Ground sample distance of 5 cm or smaller. **You:** how many pixels across is a 32 m clearing at 5 cm? |
| JR-3 | Reach | Any point within 300 m of the bank along a 20 km reach (assumed) |
| JR-4 | Response | Photographs in the organization's hands within 7 days of the alert (assumed) |
| JR-5 | Stand-off | The team stays on the river or the bank. The aircraft stays in sight of the pilot at all times (as MR-9). **You:** your own sight distance in meters |
| JR-6 | No network | Planning, flight and data storage all work with no cell or internet service. A short text report (alert number, position, "clearing confirmed" or "not confirmed") reaches the organization's base over a radio link. **You:** the range you measured in Module 9 |
| JR-7 | Position stamp | Every photo logged with latitude, longitude, height and time, error 10 m or smaller. **You:** your measured figure from Module 2 |
| JR-8 | Environment | Operates at 35 degrees C in humid air, with no rain falling (assumed). **You:** the hottest and dampest conditions you have flown or bench tested in |
| JR-9 | People and consent | No flight without the community's own written decision. No flight over houses. Images of people are not kept. The images belong to the community |
| JR-10 | Wildlife | MR-10 applies, replaced by any stricter limit from people who know the site |
| JR-11 | Legal | The aviation, radio and wildlife rules of the country are met, and a qualified person has checked US export rules before any hardware or design leaves the United States (Lesson 4) |
| JR-12 | Energy | Batteries for one day of flights are recharged in the field. **You:** watt-hours per flight and per day, from Step 3 |

Do the arithmetic for JR-2: 32 m / 0.05 m.

### Step 2: can the whole reach be mapped? (15 min)

First test the tempting version of the job: photograph the whole 300 m corridor along all 20 km, with the survey method from Module 6.

Work each line **by hand first**, then check with the code.

| Line | Work out |
| --- | --- |
| 1 | Corridor area in hectares: 20,000 m x 300 m / 10,000 |
| 2 | Flights at 3 hectares each (MR-4) |
| 3 | Lines needed across 300 m at 28 m spacing (Module 6 rule: divide, round up, add 1) |
| 4 | Distance you can fly in 12 minutes at 5 m/s (MR-7) |
| 5 | Length of reach one 12 minute flight covers with that many lines: (line 4 minus the turns) / lines. The turns are (lines minus 1) x 28 m |
| 6 | Flights for 20 km at line 5 per flight |
| 7 | Field days at 6 flights a day |

```
cd module-11-jungle-applications/code
python3 - <<'PY'
from jungle_reqs import coverage as c
lines = c.lines_for_width(300, 28)
per_flight = c.reach_per_flight_m(12, 5, lines, 28)
print("area ha", c.area_ha(20000, 300))
print("lines", lines)
print("reach per flight m", round(per_flight, 1))
print("flights", c.flights_needed(20000, per_flight))
print("days", c.days_to_cover(c.flights_needed(20000, per_flight), 6))
PY
```

Line 2 and line 6 will not agree. Line 2 uses the conservative area limit in MR-4. Line 6 uses the full 12 minutes in MR-7 and ignores climb, wind and the trip to the first line. The true figure lies between them. Write both down, and write one sentence: **is mapping the whole reach a job for this aircraft?**

Now repeat lines 3 to 6 at 120 m, the legal ceiling in MR-3. Use `c.gsd_m(120)` and `c.line_spacing_m(120)`. Does JR-2 still hold at that height? How much does the flight count fall?

### Step 3: the job the requirements actually ask for (15 min)

JR-1 does not ask for a map of the reach. It asks for photographs of one alerted place at a time.

1. **Sight distance.** From a launch point on the bank, the farthest alert you can reach is your sight distance (JR-5). The corridor is 300 m deep. Is your sight distance greater than 300 m? If it is, how far along the bank from the alert can the launch point be? (Pythagoras: the square root of sight distance squared minus 300 squared.)
2. **Finish the learner function.** Open `code/jungle_reqs/coverage.py` and write `launch_points_vlos()`. Then:

```
LEARNER=1 python3 -m pytest -q
```

3. Run it for the 20 km reach with your own sight distance. That is the number of places on the bank from which every alert can be reached. On a real river, most of those places would not have a dry, open launch spot. Write the number down, and write what the team would need instead (a boat that can reach a sandbar near each alert, for example). Do not design a launch from a moving boat. Nothing in this course has tested one.
4. **One alert, one flight.** Plan a single flight over one 0.1 hectare alert: three lines 60 m long at 28 m spacing, centered on the alert. Work out the distance and the time at 5 m/s with `survey_distance_m` and `flight_time_min`. Add 2 minutes for climb, transit and landing.
5. **Energy (JR-12).** One battery is 14.8 V x 5 Ah = 74 watt-hours. From your Module 5 flight log, read the percentage of the battery used per minute of survey flight. Work out watt-hours for the flight in item 4, and for 6 such flights in a day. That is the energy a field charger must put back each day. Write it in JR-12.

### Step 4: the compliance matrix (20 min)

Create `build-record/mission/jungle/jr-compliance.md`. One row per requirement, one column per thing you have built or designed. Every cell holds one of:

- **Demonstrated**, with the path of the file in your build record that proves it and the measured number.
- **Calculated**, with the path of the design sheet. A calculation is not a demonstration.
- **Unproven**, with what test would prove it.
- **Does not apply.**

| ID | Course aircraft (X500, as flown on the Charles) | Module 8 fixed wing design | Module 9 mesh | Module 10 autonomy |
| --- | --- | --- | --- | --- |
| JR-1 | | | | |
| JR-2 | | | | |
| and so on to JR-12 | | | | |

Rules for filling it:

1. **The course aircraft** has flown one site, in one climate, launched from dry ground, with you watching it. Anything outside that is unproven. JR-8 is unproven unless you have a test card that says otherwise.
2. **The Module 8 design** has not been built. Its cells are "calculated" at best. Use `still_air_range_km()` with the cruise speed and endurance on your design sheet to see how much of the 20 km it could cover in still air. Then write what stops you flying it that way: it would be out of your sight (MR-9), and this course does not teach or permit that.
3. **The Module 9 mesh** carries short messages. Check JR-6 against your own measured range, and note whether that range was measured over open ground or through trees. It does not carry photographs. Say how the photographs reach the base instead (the memory card travels by boat).
4. **Module 10 autonomy** was run in simulation. Flight under the canopy is not needed for JR-1, because a clearing is open to the sky. Say so. The plant detector from Module 10 was trained on your reed photos. It has never seen a forest clearing. Mark it unproven for JR-1.
5. JR-9, JR-10 and JR-11 are not engineering cells. Write who would have to decide each one. Lesson 4 comes back to them.

Finish with a list titled **"What this concept still needs"**: every cell marked unproven, in order of how badly it would hurt the job.

### Definition of done

- `jr-requirements.md` has **12 rows**, and every blank marked "you" holds your own number with its source file. JR-2 reads **640 pixels**.
- Your hand arithmetic for Step 2 matches the code: **600 hectares, 200 flights** by the MR-4 limit, **12 lines**, **274 m** of reach per 12 minute flight, **73 flights** by the MR-7 limit, **13 days** at 6 flights a day.
- `LEARNER=1 python3 -m pytest -q` prints **34 passed**.
- `jr-compliance.md` has 12 rows and 4 columns, and **no empty cell**. Every "demonstrated" cell names a file that exists in your build record.
- The list "What this concept still needs" has **at least 5 items**.

## 3. Predict and explain (10 min)

Before Step 2, write down your guess for line 6: **how many flights to map the whole reach?** Before Step 3 item 3, write down your guess for the number of launch points.

After the session, explain aloud to the tutor which single limit decides the size of this job: the battery, the camera, the radio, or the rule that the aircraft stays in sight. Say what evidence in your own build record supports the answer. Use [tutor/lesson-2.md](tutor/lesson-2.md) and tell the tutor you are reporting Build Session A.

## 4. Industry note (5 min)

Engineering teams answer a customer's requirements with a **compliance matrix**: one row per requirement, and a statement of comply, partly comply or do not comply, with the evidence. The NASA Systems Engineering Handbook treats a requirement as verified only when a test, an analysis, an inspection or a demonstration is on record for it, which is the matrix you built in Module 7.

One way it could be better: matrices are usually filled in by the team that wants the work, and "comply" is the easy word to write. Splitting it into demonstrated, calculated and unproven, as you did here, makes the weak cells visible. A reviewer trusts a matrix with honest "unproven" cells more than one that is all green.

## 5. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): predicted and computed flights for the whole reach, your launch point count, and the first item on "What this concept still needs". One image: a screenshot of the compliance matrix.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [MISSION.md](../MISSION.md) and [AIRCRAFT.md](../AIRCRAFT.md) (MR-2 to MR-11, camera numbers, survey speed)
- [Module 6 Lesson 1](../module-6-field-mission/lesson-1-mission-planning.md) (line spacing of 28 m, photo spacing of 11.5 m, the "divide, round up, add 1" rule)
- [Dialogue Earth: technology and the Amazon](https://dialogue.earth/pt-br/florestas/ia-simulador-voo-batalha-tecnologica-amazonia/) (the remark that monitoring could be made safer with drones, read as a search summary)
- [MAAP 126: Drones and Legal Action in the Peruvian Amazon](https://www.maaproject.org/drones-peru) (alert, then drone verification, then a filed complaint, read as a search summary)
- [NASA Systems Engineering Handbook](https://www.nasa.gov/reference/systems-engineering-handbook/) (verification by test, analysis, inspection or demonstration)

The arithmetic in this session was run on 2026-12-07 with the code in `code/jungle_reqs/`. The two outside sources were read as search summaries. See [TO-VERIFY.md](TO-VERIFY.md).
