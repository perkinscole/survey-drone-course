# Space 1, Build Session B: fault hunt and a Space Station pass

**This is the module's fault hunt.** You find four planted errors in a mission sheet using your own code, then predict a visible pass of the International Space Station over your town and check the prediction against the sky.

**Goal:** catch the four classic orbital arithmetic errors by recomputing, not by eye, and finish the module with one prediction from your own equations confirmed by an observation with a time on it.

**Serves:** the module goal: predict a result and check it against a measurement or real data. The pass prediction is also the first step of Space 3, where the same code tells you when to listen for a satellite.

**You need:**

- Laptop with this module's [code/](code/README.md) folder, your finished `orbitlab/my_work.py`, and an internet connection
- A calculator, pencil and four slips of paper
- For Parts 2 and 3: a Space Station TLE less than two days old, your town's latitude and longitude to two decimal places, a phone showing the time with seconds
- For Part 3: a clear sky at dusk or dawn on a day with a visible pass, and warm clothes. NASA's free Spot the Station app as the backup

> **Safety check.** Parts 1 and 2 are at the desk. For Part 3, stand somewhere off the road with firm footing, and tell someone where you are if it is late. You need no optics. If you bring binoculars, never point them anywhere near the Sun.

**This session may split across days.** Parts 1 and 2 take about 55 minutes at the desk. Part 3 takes 15 minutes on an evening or morning the Station chooses, not you.

## 1. On the job (3 min)

A mission sheet arrives for review the day before a readiness meeting. Eighteen numbers, all plausible, each computed by someone competent. One of them was worked with a radius in kilometers in a formula that wants meters. Reading the sheet will not find it: every number looks like a number. **Recomputing it independently, with your own tools, will.** Reviewers who do this are not doubting their colleagues. They are doing the one check that does not share the author's mistakes.

## 2. Build task (70 min, plus the observation)

### Part 1: the fault hunt (35 min)

![Fault map](diagrams/bsb-fault-map.svg)

1. Make a sheet in a scratch folder outside the repository:

```
mkdir -p ~/space1-work && cd ~/space1-work
python3 /path/to/space-1-physics-orbits/code/tools/mission_sheet.py make
```

   It writes `mission-sheet.md`, a made-up satellite with a parking orbit, a target orbit, a Hohmann transfer and a stage, and `mission-sheet.sealed`, the answer. **Do not open the sealed file.** The sheet says which four rows are requirements and correct. **Four errors are planted in the other fourteen.**

2. **Predict first** (part 3 of this page).
3. Recompute every row with your own functions from `my_work.py` and a calculator, in this order: radii from altitudes, speeds, periods, transfer axis, burns, transfer time, mass ratio, propellant, full mass. Write your value in the sheet's "Your value" column.
4. Where yours and the sheet's differ by more than rounding, do not stop at "wrong". Work out **what mistake produces the sheet's number**, and reproduce it. Use the fault map.
5. For each fault, fill in one slip and one row of `build-record/space-1/fault-hunt.md` **before** you reveal anything:

| Row | Sheet's value | Correct value | The mistake that produces the sheet's value | The check that exposed it | Minutes to find |
| --- | --- | --- | --- | --- | --- |

6. When you have four, or after 30 minutes:

```
python3 /path/to/space-1-physics-orbits/code/tools/mission_sheet.py reveal
```

7. For any fault you missed or misdiagnosed, go back and find the evidence you walked past. Write that in the table too.

The four kinds are the ones this module has warned about: a **unit slip** between kilometers and meters, an **altitude used where a radius is needed**, a **period that breaks Kepler's third law**, and a **mass ratio used upside down**. Where each sits, and which numbers it touched, changes with every sheet.

### Part 2: predict a pass (20 min)

![A visible pass](diagrams/bsb-pass-geometry.svg)

You can see the Station only when three things hold together: it is above your horizon, your sky is dark, and the Station, 400 km up, is still in sunlight. That happens in the hour or two after dusk and before dawn.

**Picture it.** Stand in a valley just after sunset and look at a high peak: the valley is in shadow and the summit still glows, because from up there the Sun has not yet set. You are the valley, the Station is the summit, and the edge of the Earth's shadow is the line that creeps up the mountain as the evening goes on. In the tool's output, "Sun 6 degrees below your horizon" is the valley being dark, "sunlit" is the summit being lit, and "fades into shadow" is that line reaching the Station in mid sky. Where the picture breaks: a summit stays put and is lit for minutes after sunset, while the Station is about a hundred times higher than a high mountain, stays lit for an hour or more, and crosses into the shadow itself at 7.7 km/s, so it can go dark in a few seconds while still high overhead.

1. The orbit model comes from a published library. Install it in a virtual environment, not system-wide:

```
python3 -m venv ~/space1-venv
source ~/space1-venv/bin/activate
pip install sgp4 pytest
cd /path/to/space-1-physics-orbits/code
python3 -m pytest -q
```

   Expected now: **153 passed, 10 skipped**. The two extra tests check this pass predictor against passes that were cross-checked with a second library.

2. **Calibrate on a known answer** before trusting anything new:

```
python3 tools/iss_passes.py data/iss_sample.tle --lat 42.36 --lon -71.06 --start 2008-09-20T13:00 --hours 72 --tz -4
```

   It must list four passes, the first rising at 20:24:40 and fading into shadow 53 degrees up.

3. Get a fresh TLE as in Lesson 3 Step 4 and save it as `data/iss_today.tle`. Run `python3 tools/read_tle.py data/iss_today.tle --no-fields` and check the epoch is **less than two days old**.
4. Look up your town's latitude and longitude on a map. Two decimal places is about 1 km and is plenty. West longitudes are negative: Massachusetts is near 42, -71. Use the town center, not your house, if your build record is public.
5. Predict five days ahead. Massachusetts is on UTC-5 in winter and UTC-4 in summer time:

```
python3 tools/iss_passes.py data/iss_today.tle --lat 42.36 --lon -71.06 --hours 120 --tz -5
```

6. Pick the visible pass with the highest "max el" that you can be outside for. Copy its row into `build-record/space-1/iss-pass.md`.
7. Open NASA's Spot the Station app, set the same location, and find the same pass. Write its "Time", "Above the Horizon", "Maximum Height", "Appears" and "Disappears" values beside yours.

**If the tool lists no visible passes** in the next five days, that is normal: visible passes come in runs of a week or two with gaps between. Try again with a fresh TLE in a few days, or finish with the substitute below.

### Part 3: go outside and time it (15 min, on the day)

1. If the pass is more than a day away, **repeat steps 3 and 5 with a new TLE on the day**. The prediction moves as the TLE ages.
2. Be outside 10 minutes early. Find the compass direction of the rise. Know where the peak will be: a fist held at arm's length covers about 10 degrees of sky, so 50 degrees is five fists up from the horizon.
3. The Station looks like a bright, steady star moving as fast as a high aircraft, with no blinking lights.
4. With the phone's clock showing seconds, say the time aloud or tap a lap timer at each event you can catch:
   - first seen
   - highest point
   - if the tool says it fades into shadow: the moment it dims out. This is the sharpest event of the three.
5. Estimate the height of the highest point in fists.

| Event | Predicted time | Observed time | Difference, s |
| --- | --- | --- | --- |
| First seen (predicted: reaches 10 degrees) | | | |
| Highest point | | | |
| Fades into shadow, or sets | | | |

| Quantity | Predicted | Observed |
| --- | --- | --- |
| Direction of rise | | |
| Maximum height, degrees | | |
| Direction when last seen | | |

**The substitute, if cloud or timing beats you for a week.** Compare your prediction with the Spot the Station entry for the same pass, in the same two tables, with the app's values in the "Observed" column. Say in the record that it is a comparison with a published prediction, not an observation.

### Definition of done

- **Four faults in `fault-hunt.md`**, each with the mistake that produces the sheet's number and the check that exposed it, written before the reveal. A fault found only after the reveal is recorded as missed, with the evidence you overlooked.
- The calibration run lists **four passes, the first rising at 20:24:40**.
- `iss-pass.md` holds your predicted pass from a TLE less than two days old, beside the Spot the Station entry.
- **Observed:** the time of the highest point or of the fade is **within 30 seconds** of your prediction, and the rise direction and the height match to within one compass point and one fist.
- **Or the substitute:** your start time is within 2 minutes of the app's, your maximum height within 3 degrees, and both directions within one compass point. The app's listed start may be defined at a different height above the horizon than yours, so read its own explanation of "Time" before you judge a gap.

## 3. Predict and explain (10 min)

**The predictions.** Before Part 1 step 3, look at the sheet for two minutes without a calculator and mark any row you think is wrong on sight. Count afterward how many of the four you could see by eye. Before Part 3, write the predicted time of the highest point and say how many seconds off you expect to be, and why.

After the session:

1. Which fault could you see by eye and which only by recomputing? What does that say about reviewing a sheet by reading it?
2. The unit slip made a speed 31.6 times too large. Why 31.6 and not 1,000?
3. Your predicted and observed pass times differed by some seconds. List what contributes: the TLE's age, your clock, your reaction, your judgment of "highest".

Then explain aloud why the Station is visible only near dusk and dawn. Use the tutor prompt in [tutor/lesson-4.md](tutor/lesson-4.md), which covers this session.

## 4. Industry note (5 min)

Independent checking is built into how spaceflight organizations work. A navigation solution, a load calculation or a maneuver plan is recomputed by a second person or team using different software before anyone acts on it. The Mars Climate Orbiter report you met in Lesson 2 is, among other things, a description of what happens when two teams exchange numbers and each assumes the other checked the units.

One way it could be better: an independent check is often scheduled last, when changing anything is expensive and the pressure is to sign. The check is cheapest when it runs every time the numbers change. Your tests do that for your functions. A mission sheet that is generated by tested code, and never typed, has far fewer places for these four faults to live.

## 5. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): how many of the four faults you found before the reveal, and your predicted against observed pass time. One photo: the sky in the direction of the pass from where you stood, or a long phone exposure of the pass itself if you can hold the phone still.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md), and the module's last line: done, or what is still open.

### Sources

- [NASA: Spot the Station](https://www.nasa.gov/spot-the-station/) (the official app, what its "Time", "Above the Horizon", "Maximum Height", "Appears" and "Disappears" values mean, sightings within a few hours of sunrise or sunset, the Station's 51.6 degree inclination)
- [sgp4 on PyPI](https://pypi.org/project/sgp4/) (version 2.27 installed and run on 2026-12-08)
- [CelesTrak](https://celestrak.org/) for current element sets. Could not be opened from the authoring network: see [TO-VERIFY.md](TO-VERIFY.md)
- [NASA: Mars Climate Orbiter Mishap Investigation Board, Phase I Report](https://llis.nasa.gov/llis_lib/pdf/1009464main1_0641-mr.pdf). Read as a search summary only

How the pass predictor was checked, and what it was not checked against, is in [code/README.md](code/README.md).
