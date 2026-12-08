# Module 8, Lesson 1: Choosing the family from the mission

**Goal:** work out, from your own measurements, why the reed survey uses a quadcopter, and at what site size a fixed wing becomes the better aircraft.

**Serves:** MR-4 (area per flight), MR-5 (overlap sets a speed limit), MR-7 (flight time and the 30% reserve), MR-9 (wind, aircraft in sight), MR-10 (take off and land on a small dry spot).

**You need:**

- The quadcopter on the bench, props off, no battery. One loose kit propeller and a ruler
- Your build record: the Module 3 weigh-in and thrust stand test card, the Module 2 capture time, your sight limit (see "Prepare ahead" in the [module README](README.md))
- Three sheets of printer paper, masking tape, the 5 m tape measure, a calculator
- A hallway or room with 8 m of clear floor
- Laptop with this module's [`code/`](code/README.md) folder. Run `python3 -m pytest -q` in it once before you start: 60 pass, 8 skipped

> **Battery handling.** No battery is connected in this lesson. The aircraft is on the bench to be measured.

## 1. On the job (3 min)

A river group asks a survey team to map 40 hectares of marsh. The team's quadcopter covers a few hectares on each battery, so the job is nine flights and two trips home to charge. A second team brings a fixed wing that could do it in one flight, and then finds there is no clear ground at the marsh edge long enough to land it. Both teams chose the aircraft first and read the mission second. The family is decided by the mission, before any part is bought.

## 2. Concept (12 min)

![Three families and where their power goes](diagrams/l1-concept-three-families.svg)

**A multirotor** stays up by pushing air down, all the time. The power this takes depends on its weight and on its **disc loading**: weight divided by the total area its propellers sweep. Momentum theory gives the least power any rotor could use:

> ideal hover power = thrust x square root of (disc loading / (2 x air density))

Real motors and propellers use more: about two and a half times as much with the course's starting guesses. The ratio of ideal to measured power is the **hover efficiency**.

**A fixed wing** gets its lift from moving forward. Its motor only has to beat drag. The ratio of lift to drag, written **L/D**, says how small the drag is: at an L/D of 8, drag is one eighth of the weight.

> cruise power from the battery = weight x speed / (L/D) / propulsion efficiency

**Propulsion efficiency** is the share of battery power that reaches the air as thrust. **Wing loading**, weight divided by wing area, sets how fast the wing must fly. Lesson 2 covers it.

**Range.** For a battery aircraft, which weighs the same at landing as at takeoff:

> range = usable battery energy x propulsion efficiency x (L/D) / weight

This is the Breguet range idea in its battery form. It says three things matter: energy carried, how little of it is wasted, and L/D.

**One number for all three families:** weight x speed / battery power. For a wing it equals propulsion efficiency x L/D. With the course's starting guesses the quadcopter scores about 0.3 and a small fixed wing about 3.4, ten times more ground for each watt-hour.

**What the wing gives up.** It cannot stop, hover or land on a 3 m dry patch (MR-10). It flies faster than this camera can take overlapping photos unless it flies higher or the camera is turned (MR-5). It turns outside the site and is harder to keep in sight (MR-9).

**A hybrid** carries rotors to take off and land and a wing to cruise. It pays for both in weight and drag.

So the family follows from four mission facts: the size of the site, the launch and landing ground, the speed the camera accepts, and how far away you can see the aircraft.

**Picture it.** Think of paddling a canoe with a wide paddle, then with a soup spoon. To get the same push you can move a lot of water slowly or fling a little water fast, and flinging it fast tires you much sooner, because the effort goes up with the speed you give the water. The push is thrust, the blade area is the rotor disc area, the speed you give the water is the square root term in the hover power line, and your effort is hover power, so a small disc carrying the same weight (high disc loading) is the spoon. A wing is the widest paddle of all: by moving forward it meets a very large amount of air each second and pushes it down only gently. Where the picture breaks: a paddle works in strokes in water, which is about 800 times denser than air, and a rotor works without pause in air, so take the trend from the picture and the numbers from the equation and your thrust table.

## 3. Bench demo (20 min)

### Stage 1: the rotor disc of your own aircraft (8 min)

![Rotor disc](diagrams/l1-bench-rotor-disc.svg)

1. Measure one loose propeller tip to tip, in meters. The kit's are 10 inch, which is 0.254 m. Write down what your ruler says.
2. **Predict** (part 5, prediction 1) before you calculate anything.
3. By hand, with the calculator. The example uses the course guesses: 0.254 m and 1847 g.
   - Disc area of one propeller: 3.1416 x 0.127 x 0.127 = 0.0507 square meters. Four of them: 0.2027.
   - Weight: 1.847 kg x 9.81 = 18.1 N.
   - Disc loading: 18.1 / 0.2027 = 89 N per square meter.
   - Air speed through the disc: square root of (89 / (2 x 1.225)) = 6.0 m/s.
   - Ideal hover power: 18.1 N x 6.0 m/s = 109 W.
4. Now your measured hover power. From the Module 3 thrust table take the watts one motor drew at your hover thrust (takeoff weight / 4) and multiply by four. Do not add the electronics.
5. Hover efficiency = ideal power / measured power. Write all five numbers in `build-record/test-cards/m8-hover-check.md`.

An efficiency above 1 is impossible and means a unit went wrong, most often grams used where newtons belong.

### Stage 2: the glide ratio of a sheet of paper (8 min)

![Glide ratio of a paper glider](diagrams/l1-bench-paper-glide.svg)

1. Fold a plain paper dart. Any design that flies straight will do. Keep it: Lesson 2 uses it again.
2. Put a tape mark on the wall at shoulder height. Measure its height from the floor. This is H.
3. Lay the tape measure along the floor from below the mark.
4. Throw gently and level from the mark, at the speed the glider settles to by itself. Note where it first touches the floor. This is D.
5. Five good throws. Glide ratio = middle value of D, divided by H.

In a steady glide the glide ratio equals L/D. You have just measured the L/D of a folded sheet of paper with a tape measure.

### Stage 3: put them on one scale (4 min)

1. For the quadcopter, work out weight x speed / power at survey speed: your weight in newtons x 5 m/s / your hover power including electronics. With the course guesses: 18.1 x 5 / 274 = 0.33.
2. Write it next to the paper glider's glide ratio.

The paper glider has no motor, so its number has no propulsion losses in it, and the comparison flatters it. Even so, look at the size of the gap. The assumption that the quadcopter uses hover power while moving is on the careful side: the FAA's Helicopter Flying Handbook describes how a rotor becomes more efficient as it gains forward speed (translational lift).

## 4. Build task (35 min)

Build the trade study for the reed survey from your own numbers.

![What the trade study counts](diagrams/l1-build-trade-study.svg)

1. Make your numbers file:

```
cd module-8-aircraft-design/code
cp data/numbers_course_guesses.json my_numbers.json
```

2. Open `my_numbers.json`. Replace each `value` with the number from your build record and set `"measured": true` on it. The `from` line of each entry says where the number lives. Nine entries.
3. Run the study:

```
python3 tools/trade_study.py
```

4. Read the top table. Check two lines by hand: minutes to the reserve (51.8 Wh x 60 / your hover watts) and line spacing at 60 m (81.7 m x 0.35). Your hand value and the tool's must agree within 2%.
5. Read the flights table. Until Lesson 2 gives you your own wing, the fixed wing column is a stand-in design, `designs/review_sheet.json`, which reuses your battery and payload.
6. Look for the speed limit. "Fastest speed the camera allows" is the distance between photos divided by your capture time. For the quadcopter at 60 m it should be a little above 5 m/s. That is a second reason a slow aircraft suits this camera.
7. Try the quadcopter's best case. Each change breaks or bends a requirement, so write down which one:

```
python3 tools/trade_study.py --quad-height 90
python3 tools/trade_study.py --quad-height 90 --quad-speed 7
```

8. Write `crossover_site_ha` in `code/learner_exercises.py` (marked `TODO(learner)`). Then:

```
LEARNER=1 python3 -m pytest -q tests/test_learner_exercises.py -k lesson_1
```

9. Write the study, one page, in `build-record/mission/m8-trade-study.md`:
   - The top table and the flights table, pasted from the tool.
   - A decision table with one row for each of these and one column for each family (multirotor, fixed wing, hybrid): hectares in one visit with the packs you own, launch and landing ground it needs (MR-10), speed against the camera's limit (MR-5), headway in an 8 m/s wind (MR-9), keeping it in sight (MR-9), parts you already own, what a mistake costs a first-time pilot.
   - The decision for a 3 hectare site, in one sentence.
   - **The first number that would change the decision**, and its value. For most learners it is the site size at which the quadcopter needs more flights than there are packs.

### Definition of done

- Every entry in `my_numbers.json` is marked measured, and both Lesson 1 learner tests pass.
- Hover efficiency is written down and lies **between 0.20 and 0.80**.
- Your hand value for minutes to the reserve is **within 2%** of the tool's.
- The study names the site size, **in hectares**, at which the quadcopter runs out of packs, and the site size at which one pilot position can no longer keep the aircraft in sight.
- The one page study is in the build record with a decision and the number that would change it.

## 5. Predict and explain (10 min)

Write these down before the step that measures them:

1. Hover efficiency of your quadcopter (before bench demo stage 1, step 3).
2. The glide ratio of the paper dart (before stage 2).
3. How many times more ground per watt-hour the stand-in fixed wing covers than your quadcopter (before build task step 3).
4. The site size, in hectares, at which your quadcopter needs a third flight (before step 3).

Compare each with the result. Then explain aloud, as if to the river group, why you brought a quadcopter to their 3 hectare marsh and what you would bring to a 40 hectare one. Use [tutor/lesson-1.md](tutor/lesson-1.md).

## 6. Industry note (5 min)

Aircraft programs choose a configuration with a **trade study**: a short list of options, a list of criteria taken from the requirements, a number for each cell where one can be calculated, and a written decision. NASA's Systems Engineering Handbook describes the practice under decision analysis. The study is kept, so that when a requirement changes later, someone can see whether the old decision still holds.

One way it could be better: many trade studies are written after the choice has been made, and the criteria are picked to fit. Two habits guard against that. Write the criteria before you run the numbers. And record the **flip point**, the value of one input at which the decision changes, as you did in step 9. A decision with a known flip point can be checked again in a minute when the site doubles in size.

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): hover efficiency, the paper glider's glide ratio, and your flip point in hectares. One photo: the paper glider on the floor beside the tape at its landing mark.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [FAA Pilot's Handbook of Aeronautical Knowledge, chapter 5, Aerodynamics of Flight](https://www.faa.gov/sites/faa.gov/files/07_phak_ch5_0.pdf) (lift to drag ratio, induced and parasite drag). Read 2026-12-07.
- [FAA Helicopter Flying Handbook, chapter 2, Aerodynamics of Flight](https://www.faa.gov/sites/faa.gov/files/regulations_policies/handbooks_manuals/aviation/helicopter_flying_handbook/hfh_ch02.pdf) (induced flow through a rotor, translational lift). Read 2026-12-07.
- [FAA Glider Flying Handbook, chapter 3](https://www.faa.gov/regulations_policies/handbooks_manuals/aviation/glider_handbook/gfh_chapter_3.pdf) (glide ratio as distance forward for each unit of height lost). Read 2026-12-07.
- [ArduPilot Plane: QuadPlane overview](https://ardupilot.org/plane/docs/quadplane-overview.html) (what a hybrid adds: vertical takeoff and landing with more speed and range). Read 2026-12-07.
- [14 CFR 107.31, visual line of sight](https://www.ecfr.gov/current/title-14/section-107.31) and the course's [rules for this mission](../faa-study/rules-for-this-mission.md).
- [NASA Systems Engineering Handbook](https://www.nasa.gov/reference/systems-engineering-handbook/) (decision analysis and trade studies).
- [Hepperle, Electric Flight: Potential and Limitations, DLR, 2012](https://elib.dlr.de/78726/) (the range equation for battery aircraft). Read as a search summary only. The form used here follows from energy = power x time, and `code/tests/test_rotor_energy.py` checks that it equals endurance x speed.
- [MISSION.md](../MISSION.md) and [AIRCRAFT.md](../AIRCRAFT.md) for MR-4 to MR-10, the survey speed and the camera numbers.

What was confirmed on 2026-12-07 and what is still open are in [TO-VERIFY.md](TO-VERIFY.md). The momentum theory formula is standard rotor theory and was not read at a source today.
