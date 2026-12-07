# Module 10, Build Session B: fault hunt, then an under-canopy design

**This is the module's fault hunt.** Three faults of the kind that pass a quick look: a planner that reaches the goal, a rangefinder that reads correctly, and a classifier with a wonderful score. You find each one by measurement. Then you write a short design for the aircraft this module has been pointing at.

**Goal:** know what each fault looks like from the outside, and be able to say on two pages what an under-canopy survey aircraft would need and what stands in its way.

**Serves:** MR-9, MR-10, MR-11 (the design must face them), MR-1 (the scoring fault).

**You need:**

- The aircraft, props off, sensor fitted (on W10 or on T1), charged battery, smoke stopper
- Laptop with the ground station and this module's `code/`
- A board or large book, tape measure, a wall or closed door 7 m to 10 m from where the sensor can sit
- Two slips of paper marked R1 and R2
- Your records from Lessons 1 to 4 and Build Session A
- About 30 minutes of reading time before the session for part 4 (see the reading list there)

> **Safety check.** Do the power check in [SAFETY.md](../SAFETY.md) before connecting a battery. Props off.

## 1. On the job (3 min)

A review board looks at a proposal to fly under trees. The planner has a 100% success rate in simulation, the rangefinder passed its bench check, and the detector scores 0.99. One board member asks for the closest approach distance, the orientation value in the log, and how the test tiles were chosen. All three answers are bad. Nothing had failed in a way anyone could see, which is why nobody had looked.

## 2. Build task (70 min)

![Where the three faults sit](diagrams/bsb-fault-map.svg)

Keep a table in `build-record/test-cards/m10-fault-hunt.md`:

| Fault | What looked fine | Predicted symptom | First evidence (exact number or line) | Measurement that pinned it | Minutes to find |
| --- | --- | --- | --- | --- | --- |

### Part 1: a planner that never crashes (15 min)

`code/fault_hunt/buggy_planner.py` is the grid planner with one planted fault. **Do not open it yet.**

1. Run the hunt script on both planners:

```
cd module-10-forest-autonomy/code
python3 -m fault_hunt.hunt_planner
python3 -m fault_hunt.hunt_planner --good
```

2. Every flight reached the goal. Read the other columns. Which requirement is broken, in how many flights?
3. Look for a pattern before you look at code: is the closest gap worse near some trunks than others? Write your guess at the cause in the table.
4. Now open `buggy_planner.py`, find the line, fix it, and prove it:

```
LEARNER=1 python3 -m pytest tests/test_fault_hunt.py -k planner -v
```

5. Write one sentence: why would a success rate alone never have shown this?

### Part 2: a rangefinder that reads correctly (20 min)

Two setup faults on the real autopilot. Each leaves the distance reading on the Status tab perfectly correct. Shuffle the two slips and do them in that order. For each: plant, predict in writing, look, record, restore, restart.

**R1. Orientation left at "down".** Set `RNGFND1_ORIENT` to 25. Restart the autopilot.
Predict: what the rangefinder distance shows as you walk the board in from 3 m, and what the proximity display shows.
Look: do the Lesson 3 board test. Then see what a flight would have done: `python3 -m avoid.stop_model --fault orientation`.
Restore: `RNGFND1_ORIENT` 0. Restart.

**R2. A range typed in centimeters.** Older ArduPilot versions and many guides give the maximum range as `RNGFND1_MAX_CM` = 600. On 4.7 the parameter is `RNGFND1_MAX`, in meters. Set `RNGFND1_MAX` to 600. Restart.
Predict: with the sensor pointed at the wall 7 m to 10 m away, what the proximity display shows now, and what it showed with the correct value of 6.
Look: point it at the far wall and note the display. Set `RNGFND1_MAX` back to 6, restart, and look again.
Then think about outdoors: beyond about 6 m in sunlight this sensor's readings are not to be trusted, which is why ArduPilot gives 6 as the outdoor value. With 600, the autopilot believes them. ArduPilot's rangefinder page warns that the autopilot will not respond correctly when this value is larger than the sensor's real range.
The mirror image of this fault, a reading taken in the wrong unit, is in the model: `python3 -m avoid.stop_model --fault units`.

After both: the board test from Lesson 3 passes again, and you have a screenshot of the six rangefinder parameters at their correct values.

### Part 3: a classifier with a perfect score (10 min)

1. Run:

```
python3 -m fault_hunt.leaky_eval
python3 -m detect.evaluate
```

2. The first claims held-out sites and prints a score. The second is the module's own location split on the same tiles. Compare them. **Predict** which line of `leaky_eval.py` is wrong before you open it.
3. Open it, find the line, fix it, and prove it:

```
LEARNER=1 python3 -m pytest tests/test_fault_hunt.py -k leak -v
```

4. Write one sentence: what would you ask of anyone who shows you a classifier score?

### Part 4: design an under-canopy survey aircraft (25 min)

![What the design has to connect](diagrams/bsb-design-blocks.svg)

**Before the session**, read what you can open of these and fill a small table from the papers themselves: takeoff mass, sensors carried, computer carried, speed, kind of forest, and whether a pilot could see the aircraft. The course could read only search summaries of them, so the table is yours to fill.

- Loquercio and others, 2021, "Learning high-speed flight in the wild", Science Robotics. The summary read for this course says the flight software was trained only in simulation and flown in forests and over snow, and that the university's press release gives speeds up to 40 km/h.
- Zhou and others, 2022, "Swarm of micro flying robots in the wild", Science Robotics. The summary says palm sized aircraft with perception, position estimation and control all on board, flown as a group through a bamboo forest.
- Karjalainen and others, 2025, "Towards autonomous photogrammetric forest inventory using a lightweight under-canopy robotic drone". The summary says a stereo camera and an IMU, flown in boreal forest, measuring trunk diameters.
- Two 2025 papers in the ISPRS Archives on under-canopy drones for forest inventory. One summary says that most under-canopy drone work is still flown by hand.

Then write `build-record/mission/under-canopy-design.md`, two pages at most, with these headings:

1. **Mission.** One sentence. For example: find and measure reed and other invasive plants along 300 m of wooded river bank that cannot be seen from above.
2. **Requirements.** Five or six, numbered like MR-1 to MR-12: what must be detected, position accuracy without GPS, speed, flight time, maximum weight, and the closest distance to any trunk.
3. **Sensing.** Which sensors, and why your TFmini Plus alone is not enough. Use your Lesson 1 table: usable range on bark and on the stick, and the miss rate.
4. **Knowing where it is.** What replaces GPS. Use your Lesson 2 numbers: seconds until your own IMU is 5 m out, and what a velocity sensor bought.
5. **Planning and speed.** Reactive, map based, or both. Use Build Session A: the density at which each planner failed, and the top speed your sensor range allows.
6. **Link.** What happens to the radio link among trunks, from your Module 9 link budget, and what the aircraft does when the link drops.
7. **What it needs beyond this course's aircraft.** A list: sensors, computer, propeller guards, size, weight, cost where you can find one.
8. **What would have to change before it could fly.** At least these four:
   - 14 CFR 107.31 requires the pilot or a visual observer to see the aircraft for the whole flight. 107.205 lists 107.31 among the rules the FAA may waive under 107.200, when the applicant shows the operation can be done safely.
   - Your Remote ID broadcast module also requires line of sight (see [faa-study/rules-for-this-mission.md](../faa-study/rules-for-this-mission.md)).
   - The FAA proposed a rule for flight beyond line of sight in August 2025. A search on 2026-12-07 found it not yet published as a final rule. Check the Federal Register for its status today, and do not assume what it will allow.
   - MR-10. Who would have to agree that the flight does not disturb wildlife, and what evidence would they want?
9. **What you would test first, and where.** The first three test cards, in build-up order, each on open ground.

### Definition of done

- The fault table has **four rows** (planner, R1, R2, classifier), each with the first evidence and the measurement that pinned it.
- `LEARNER=1 python3 -m pytest -q` passes in `code/`.
- All six rangefinder parameters are back at their Lesson 1 values, shown in a screenshot, and the board test passes.
- The design is written, at most two pages, with **all nine headings**, and sections 3, 4 and 5 each quote **at least one number you measured** in this module.
- Section 8 names each rule by its number.

## 3. Predict and explain (10 min)

Compare your predicted symptoms with what you saw. For each one you got wrong, write one sentence on what your picture of the system was missing.

Then explain your design aloud to the tutor in three minutes, and defend the top speed in section 5. Use [tutor/lesson-4.md](tutor/lesson-4.md), and tell the tutor you are reporting Build Session B.

## 4. Industry note (5 min)

Every fault today was a **latent** fault: present, harmless so far, and invisible to the check that was being run. Safety engineering treats these as more dangerous than loud failures, because they wait for the day a second thing goes wrong. The standard defense is to choose, for every protective function, a measurement that would be different if the function were broken, and to take it on a schedule. NASA's Systems Engineering Handbook covers this under verification: a requirement is not verified by showing that the system worked once.

One way it could be better: verification plans usually list what to check and the pass limit. They rarely record what the check **cannot** see. A success rate cannot see margin. A distance reading cannot see orientation. A test score cannot see where its test data came from. Add a column to your own verification matrix from Module 7, if you built one: "what this check is blind to".

## 5. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): the fault that took longest and why, and the one requirement in your design you are least sure of. One photo: the proximity display with R1 planted, next to the Status tab showing a correct distance.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [ArduPilot: Rangefinders](https://ardupilot.org/copter/docs/common-rangefinder-landingpage.html) (the warning about `RNGFNDx_MAX` set above the sensor's range)
- [ArduPilot: Parameter name changes](https://ardupilot.org/copter/docs/common-param-name-changes.html) (`RNGFNDx_MAX_CM` in centimeters became `RNGFNDx_MAX` in meters)
- [ArduPilot Copter 4.7.3: complete parameter list](https://ardupilot.org/copter/docs/parameters-Copter-stable-V4.7.3.html) (`RNGFND1_ORIENT` 0 forward, 25 down)
- [14 CFR 107.31](https://www.ecfr.gov/current/title-14/section-107.31), [107.200](https://www.ecfr.gov/current/title-14/section-107.200) and [107.205](https://www.ecfr.gov/current/title-14/section-107.205) (line of sight, the waiver policy, the list of rules that may be waived. Read in eCFR, title 14 as of 2026-11-23)
- [Loquercio and others, 2021, project page](https://rpg.ifi.uzh.ch/AgileAutonomy.html) and [paper on arXiv](https://arxiv.org/abs/2110.05113) (read as a search summary only)
- [Zhou and others, 2022, Science Robotics](https://doi.org/10.1126/scirobotics.abm5954) (read as a search summary only)
- [Karjalainen and others, 2025, arXiv 2501.12073](https://arxiv.org/abs/2501.12073) (read as a search summary only)
- ISPRS Archives XLVIII-2/W11, 2025: [paper 183](https://isprs-archives.copernicus.org/articles/XLVIII-2-W11-2025/183/2025/) and [paper 55](https://isprs-archives.copernicus.org/articles/XLVIII-2-W11-2025/55/2025/) (read as search summaries only)
- [A report on the status of the FAA's proposed Part 108 rule](https://uavcoach.com/part-108-stuck/) (read as a search summary only. The authority is the [Federal Register](https://www.federalregister.gov/))
- [NASA Systems Engineering Handbook](https://www.nasa.gov/reference/systems-engineering-handbook/)

The regulations and ArduPilot pages were read on 2026-12-07. The research papers were not. See [TO-VERIFY.md](TO-VERIFY.md).
