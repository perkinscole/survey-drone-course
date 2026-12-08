# Module 11, Lesson 3: Why jungle breaks things

**Goal:** name the four groups of stress a rainforest site puts on an aircraft system, measure one of them yourself with the aircraft on the ground, and build a failure mode table for the Build Session A concept.

**Serves:** MR-6 (position error), MR-9 (conditions). JR-5 to JR-8 and JR-12 from Build Session A.

**You need:**

- The aircraft, **props off**, GPS mast up, one charged battery, smoke stopper
- Laptop with the ground station, connected over the SiK radio or USB, set to save a telemetry log
- `module-2-sensing-payloads/code/sensor_bench/gps_scatter.py` and your Module 2 Lesson 1 scatter result
- Two spots on ground you have permission to use, within a short walk of each other: one with open sky, one under dense evergreen trees (pine, spruce or hemlock). If you have no evergreens, use the foot of a tall wall and say so in your record
- Your `jr-requirements.md` and `jr-compliance.md`
- [Module 7's](../module-7-nasa-practice/templates/fmea.csv) failure table template

> **Safety check.** Do the power check in [SAFETY.md](../SAFETY.md) before connecting a battery. Props off.

The aircraft stays on the ground for the whole session. It is not armed and it does not fly. Flying among trees is outside this course's rules, and nothing here needs it.

## 1. On the job (3 min)

A field team ships an aircraft that passed every test at home to a river station in the tropics. On the first morning the camera window is fogged on the inside, the GPS takes ten minutes to settle at the only launch spot, which is a gap in the trees, and the spare batteries are two days away by boat. Nothing is broken. Every one of those was predictable, and a failure table written at home would have listed all three.

## 2. Concept (12 min)

A rainforest site stresses a system in four ways. None is exotic. Each one removes something the Charles River gave you for free.

![Four groups of stress](diagrams/l3-concept-jungle-stressors.svg)

**Canopy.** Leaves and trunks block and scatter radio signals. That includes the weak signals from navigation satellites, so position gets worse under trees: studies in temperate forest report errors of 2 to 5 m for mapping grade receivers and 7 to 10 m for consumer ones, against under a meter in the open. It includes your own links too. A table in the international radio standard ITU-R P.833 gives about 0.17 decibels of loss per meter of forest near 900 MHz at one test site. The canopy also removes launch spots. (Module 9 covers the radio, Module 10 the navigation.)

**Water and heat.** Warm, humid air condenses on anything cooler, inside a lens or on a circuit board. Rain grounds a small aircraft (MR-9). Heat shortens battery life and raises the temperature of every regulator. (Modules 1, 3 and 5.)

**Distance.** The Yanomami territory alone is reported as about 10 million hectares. Travel is by river. There is no shop, and charging needs a generator or solar panels. An aircraft's range matters less than how long the team can keep it working. (Module 8 for the airframe choice, Module 5 for spares and inspection.)

**No network.** No cell service means no map tiles, no software downloads, no weather forecast and no call for help unless you brought the link yourself. (Module 9.)

Two more facts shape the engineering:

- **Low cost inertial sensors cannot hold position alone.** The ArduPilot documentation says the accelerometers and gyros in most autopilots "drift too quickly to allow position estimation without an external velocity or position source". Under canopy that source must be a camera or a laser scanner. Research groups have flown such systems in forest, and the published trials are in northern and park forests, not rainforest.
- **Cloud is a sensor problem too.** Optical satellites lose the wet season, which is why the radar tool in Lesson 1 exists.

A failure table turns this list into rows you can test.

**Picture it.** Think of driving your own car off the town streets onto a long forest track. The car is the same, and what has changed is what the surroundings no longer supply: no fuel station or garage (distance), no phone signal for maps or a call for help (no network), mud and stream crossings (water and heat), and a dashboard GPS that loses its fix under the trees (canopy). How far one tank takes you matters less than whether you can keep the car running with what you carried. The list you write before leaving, with each thing that could stop the car, what you packed for it and how you tried it at home, is the failure table. Where the picture breaks: you ride in the car and can get out and fix it, while the aircraft flies away from you over ground you may not be able to walk to, so some of its failures cannot be repaired or even recovered.

## 3. Bench demo (25 min)

You repeat the Module 2 GPS scatter test in two places and compare. The observable result is one ratio.

![Open sky against tree cover](diagrams/l3-bench-canopy-gps.svg)

1. **Predict**, in writing, three things for the spot under the trees compared with the open spot: the satellite count (more, same or fewer, and by how many), the 95% scatter distance (as a multiple of the open sky figure), and the time from power on to a 3D fix.
2. Props off. Carry the aircraft to the **open** spot. Stand it level on the ground, GPS mast up. Do the power check. Connect the battery and start a stopwatch.
3. Note the time to a 3D fix. Then record a telemetry log for **5 minutes** without touching the aircraft. Write down the satellite count and the HDOP (a number the receiver reports for how well the satellites are spread across the sky: lower is better) at the start and the end.
4. Disconnect the battery. Carry the aircraft to the spot **under the trees**. Place it at least 5 m inside the edge of the stand, with branches over the mast.
5. Repeat steps 2 and 3 exactly.
6. Disconnect the battery. Back at the laptop:

```
cd module-2-sensing-payloads/code/sensor_bench
python3 gps_scatter.py path/to/open.tlog
python3 gps_scatter.py path/to/trees.tlog
```

7. Work out the ratio: 95% scatter under trees divided by 95% scatter in the open. Write all six numbers and the ratio in `build-record/test-cards/gps-under-canopy.md`, with the tree species, whether the trees were in leaf, the weather and the date.

Read your result with care. A stand of New England evergreens is thinner and shorter than rainforest, and a leafless tree in winter is a poor stand-in for either. Your ratio shows the direction of the effect and a lower bound on its size. It does not tell you the figure for the Amazon. If your ratio is close to 1, that is a real result too: write down why this stand may not have been dense enough.

Does the under-tree figure still meet MR-6 (5 m)? Would it meet JR-7 (10 m)?

## 4. Build task (30 min)

Build `build-record/mission/jungle/jr-failure-modes.csv` for the Build Session A concept. Use the columns of the Module 7 template and its 1 to 5 scores for severity and likelihood.

### Step 1: seed rows (10 min)

Start with these twelve, three per group. Rewrite each one in your own words with a cause you can name on your own aircraft.

| Group | Item | Failure mode to consider |
| --- | --- | --- |
| Canopy | GPS on the mast | Position scatter at a launch spot hemmed in by trees is too large for JR-7 |
| Canopy | SiK telemetry link | Link drops when trees stand between the pilot and the aircraft |
| Canopy | Launch spot | No dry open ground within sight distance of the alert |
| Water and heat | Camera window | Condensation inside the window when a cool pod is carried into warm humid air |
| Water and heat | Battery | Pack is hot before takeoff, and endurance is shorter than the Charles River figure |
| Water and heat | Connectors and the Pi | Moisture on a connector or board causes a fault at power up |
| Distance | Spares | A broken propeller or landing leg ends the trip because the spare is days away |
| Distance | Charging | The field charger cannot put back a day's watt-hours (JR-12) |
| Distance | Data | The only copy of the photos is on one memory card in a boat |
| No network | Ground station maps | Map tiles were not saved before leaving, so the planner shows a blank screen |
| No network | Mesh report | The JR-6 text report does not reach the base through forest at the range measured over open ground in Module 9 |
| No network | Software | A needed update or a missing Python package cannot be downloaded on site |

### Step 2: score and complete (15 min)

For every row fill in: cause, local effect, mission effect, severity, likelihood, risk (severity x likelihood), how you would detect it, the mitigation, and a **proving test you could run in Massachusetts**. Examples of honest proving tests: carry the pod from a cold car into a steamy bathroom and photograph the window. Plan a mission with the laptop's Wi-Fi turned off. Compare the percent of battery used per minute in your flight log on your warmest and your coolest flying days. Never heat a battery on purpose.

Then:

1. Put your own measured ratio from the bench demo in the first row, with the test card as evidence.
2. Add at least one row that is about **people**, not hardware: for example, the pilot is the only person who can fix the aircraft.
3. Sort by risk. Mark the top three.
4. For each of the top three, name the course module whose methods you would use to reduce it.

### Step 3: back to the compliance matrix (5 min)

Open `jr-compliance.md`. For each "unproven" cell that one of your proving tests would settle, add the test's name. Do not change any cell to "demonstrated" today.

### Definition of done

- `gps-under-canopy.md` holds two satellite counts, two HDOP values, two 95% scatter distances, two times to fix, and **one ratio**, with the conditions written down.
- `jr-failure-modes.csv` has **at least 13 rows**: at least 3 in each of the four groups and at least 1 about people.
- Every row has a severity, a likelihood, a risk number and a proving test that needs no travel.
- The top three rows by risk are marked, each with a module number.
- At least one "unproven" cell in `jr-compliance.md` now names its proving test.

## 5. Predict and explain (10 min)

You wrote three predictions before the bench demo. Compare them with the six measurements. If the satellite count dropped but the scatter did not grow, or the other way round, write one sentence on what that tells you.

Then explain aloud, to the tutor, why an aircraft that holds position within 2 m over the marsh cannot be trusted to hold position between tree trunks, and what kind of sensor would have to replace the GPS. Use [tutor/lesson-3.md](tutor/lesson-3.md).

## 6. Industry note (5 min)

Aerospace equipment is qualified against written environmental test methods. The US military standard MIL-STD-810 is the best known public set, with separate methods for high temperature, humidity, rain and fungus, and commercial avionics use RTCA DO-160. A part is put in a chamber, cycled through the conditions, and tested for function before and after.

One way it could be better: chamber tests qualify a part, and field failures come from the system and the people. A fogged window, a wet connector opened on a boat and a charger that cannot keep up do not show in a chamber. A shakedown week in the nearest hard conditions you can reach legally, a humid New England August beside a river, with the full kit and no trips to a shop, finds faults that no chamber finds.

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): the two scatter figures, the ratio, and your top risk. One photo: the aircraft on the ground under the trees, props off, mast up.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [ArduPilot Copter: Non-GPS Navigation](https://ardupilot.org/copter/docs/common-non-gps-navigation-landing-page.html) (the note on low cost inertial sensors, read in full on 2026-12-07)
- [NASA: Teaming up to Track Illegal Amazon Gold Mines in Peru](https://www.nasa.gov/missions/servir/teaming-up-to-track-illegal-amazon-gold-mines-in-peru) (radar passes through cloud, read in full on 2026-12-07)
- [ITU-R Recommendation P.833-10, Attenuation in vegetation](https://www.itu.int/dms_pubrec/itu-r/rec/p/R-REC-P.833-10-202109-I!!PDF-E.pdf) (measured loss per meter in a mixed forest near 900 MHz, and the warning that loss varies widely with species, density and water content)
- [The effects of nearby trees on the positional accuracy of GNSS receivers in a forest environment](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10016660/) and [a comparison of a recreation grade and a mapping grade receiver in forest](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7164586/) (position error under canopy, temperate forests)
- [Karjalainen and others, 2025: autonomous forest inventory with a lightweight under-canopy drone](https://arxiv.org/abs/2501.12073v1), [SLOAM, 2019, a laser scanner method for forest inventory](https://arxiv.org/pdf/1912.12726), [Chisholm and others, 2021, Remote Sensing](https://www.mdpi.com/2072-4292/13/13/2576) (research flights under canopy without GPS, in boreal forest and parkland)
- [Mongabay, 2025: Yanomami youth turn to drones](https://news.mongabay.com/2025/02/yanomami-youth-turn-to-drones-to-watch-their-amazon-territory/) (the size of the territory)
- MIL-STD-810, Environmental Engineering Considerations and Laboratory Tests, and RTCA DO-160, Environmental Conditions and Test Procedures for Airborne Equipment. Find the current editions at [quicksearch.dla.mil](https://quicksearch.dla.mil/) and [rtca.org](https://www.rtca.org/)

The ArduPilot and NASA pages were read in full on 2026-12-07. The others were read as search summaries, and the two standards are cited from general knowledge of their titles and scope. See [TO-VERIFY.md](TO-VERIFY.md).
