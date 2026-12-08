# Module 8, Lesson 3: Stability and control

**Goal:** place the center of gravity of your fixed wing design ahead of its neutral point by a chosen margin, size its tail by tail volume, and explain why a multirotor has no such margin at all.

**Serves:** MR-8 (the weight budget becomes a balance budget), MR-9 (an aircraft that holds its attitude in gusts), MR-10 (the aircraft must still fly when a part fails or is left off).

**You need:**

- Your glider and `my_throws.csv` from Build Session A, the steel ruler, a pencil, thin card, scissors, masking tape
- Your `designs/my_glider.json` and `designs/my_fixed_wing.json`
- Laptop with this module's [`code/`](code/README.md) folder
- The quadcopter, **battery out and props off**, for a two minute look
- One flight log from Module 4 (simulator or real)

> **Battery handling.** No battery is connected in this lesson. Throwing rules are the ones from Build Session A.

## 1. On the job (3 min)

A survey crew swaps their camera for a lighter one the night before a job. The camera sat in the nose. Nobody re-does the balance. The next morning the fixed wing leaves the hand, the nose rises, and no amount of down elevator from the autopilot holds it. It stalls and breaks its wing on the bank. The aircraft was built correctly and the software was correct. The weight had moved, and a wing aircraft only flies with its weight in the right place.

## 2. Concept (12 min)

![Center of gravity and neutral point](diagrams/l3-concept-cg-np.svg)

**Center of gravity (CG)** is the balance point: the one place where all the weight acts.

**Neutral point (NP)** is the place where the extra lift from a gust acts. When a gust tilts the nose up, the wing and the tailplane both make a little more lift. The neutral point is where those additions, taken together, push.

**Stable** means the aircraft returns to its attitude by itself after a disturbance.

- **CG ahead of NP:** the extra lift pushes up behind the balance point and the nose comes back down. Stable.
- **CG behind NP:** the extra lift pushes up ahead of the balance point and the nose goes up further. Unstable.

**Static margin** is the distance from CG to NP as a fraction of the wing chord. The course rule is **5% to 20%**. Aim for 10% to 15%. Too little and the aircraft wanders. Too much and it needs a lot of up elevator, which costs drag and can run out at low speed.

**Tail volume** says how strong the tail is for the wing it serves:

> horizontal tail volume = (tailplane area x tail arm) / (wing area x chord)
>
> vertical tail volume = (fin area x fin arm) / (wing area x span)

A wing alone has its neutral point near 25% of the chord. A tailplane moves it aft. More tail volume, more room for the CG.

**Roll and yaw.** The fin keeps the nose pointing into the airflow. **Dihedral**, the upward angle of the wings, rolls the aircraft level again when it slips sideways.

**Control surfaces** are hinged flaps that turn the aircraft on purpose. The **elevator** on the tailplane pitches the nose. **Ailerons** on the wing roll it. The **rudder** on the fin yaws it. Each makes a turning force around the CG, so the CG position also sets how much control you have.

**A multirotor has none of this.** Tilt a quadcopter and its four thrusts tilt with it. Nothing in the airframe turns it back. It stays upright only because the autopilot reads the gyroscopes and changes motor speeds many times each second. A sensor or software failure is a loss of control. A stable fixed wing with a dead autopilot is still a glider.

**Picture it.** Think of a dart. Its heavy metal tip puts the balance point (the CG) near the front, and its flights put the place where the air pushes when the dart is knocked crooked (the NP) near the back. Knock it crooked and the air pushes on the flights behind the balance point and swings it straight again, which is CG ahead of NP, but throw it flights first and it swaps ends, which is CG behind NP. The distance between the two points is the static margin, and bigger flights on a longer shaft are more tail volume. Where the picture breaks: a dart carries no weight on a wing, so it never needs up elevator to hold its nose up, and it cannot show why too much static margin costs drag and can run out of elevator at low speed.

## 3. Bench demo (20 min)

### Stage 1: where the glider balances, and where the code says it must (8 min)

![Balancing the glider](diagrams/l3-bench-balance.svg)

1. Set the glider's clay back to the design balance point. Balance it on the ruler edge, mark the line, and measure from the wing's leading edge. Three times. Take the middle value.
2. Check `cg_aft_of_le_m` in `designs/my_glider.json` matches, then run:

```
cd module-8-aircraft-design/code
python3 tools/check_sheet.py designs/my_glider.json
```

3. Read "Neutral point aft of leading edge". Mark it on the wing in a different color.
4. Now look at Build Session A: the last station that gave a steady glide. **How many millimeters is it from the computed neutral point?** Write that down. The estimate ignores the stick and treats the flat wing as an ideal one, so a gap of 5% to 10% of the chord is not a surprise. A gap of 30% means a measurement or an entry is wrong.

### Stage 2: make the tail bigger (8 min)

1. **Predict** (part 5, prediction 1).
2. Move the clay to the first station where the glider would not fly steadily. Throw it three times to confirm it still misbehaves.
3. Cut two card strips the length of the tailplane's span and 15 mm wide. Tape them along the trailing edge so the tailplane is 15 mm deeper. Weigh the card. Put the balance back on the same mark with a pinch of clay, because card on the tail moves the CG aft.
4. Three throws, retrimming once if needed.
5. Work out the new tail volume by hand, then enter the new tailplane area in a copy of the sheet and read the new neutral point.

### Stage 3: the quadcopter has nothing to compare (4 min)

1. Hold the quadcopter level by two arms, battery out, props off. Tilt it 20 degrees. Ask what part of the airframe would make a force to bring it back in flight. There is none.
2. Open a Module 4 log and plot the motor outputs in a hover (the `RCOU` message, channels 1 to 4). They are never still. That constant small correction is the autopilot doing the job a tail does for nothing.

## 4. Build task (35 min)

Give your fixed wing design a tail, a balance point and a place for the battery.

![Tail volume and the moment table](diagrams/l3-build-tail-volume.svg)

1. Do predictions 2 and 3 in part 5.
2. **Write two functions** in `code/learner_exercises.py`:
   - `cg_limits_mm`: the forward and aft CG limits in millimeters aft of the leading edge, for margins of 20% and 5%.
   - `cg_from_items`: the CG from a list of (mass, station) pairs. A **station** is how far the middle of an item sits aft of the wing's leading edge. Items ahead of the leading edge have negative stations.

```
LEARNER=1 python3 -m pytest -q tests/test_learner_exercises.py -k "cg_limits or cg_from_items"
```

3. **Tail.** Choose a tail arm between 2.5 and 3.5 chords. Run `size_wing.py` again with `--tail-arm`, `--vh 0.5` and `--vv 0.035`, and enter the tail areas, the tailplane span and both arms in `designs/my_fixed_wing.json`. Work out the horizontal tail volume by hand once and compare.
4. **Limits.** From the checker's neutral point and mean chord, use your `cg_limits_mm` to get the forward and aft limits. Choose a target at a 10% to 15% margin. Write all three on the three view sketch.
5. **Moment table.** List every line of `mass_items_g` with a station in millimeters. Put the motor and propeller at the nose, the tail surfaces' share of the airframe at the tail, the servos where they would sit. Leave the battery's station as the unknown. A spreadsheet or a Python list both work:

```
python3 -c "from learner_exercises import cg_from_items; print(cg_from_items([(90, -250), (500, 20), (128, 60)]))"
```

6. **Place the battery.** Move the battery's station until the CG lands on your target. If it has to go where no fuselage is, change the layout: a longer nose, or the payload further forward. Do not fix it with dead weight unless nothing else works, and if you do, add the weight to `mass_items_g` and run the Lesson 2 checks again.
7. **Take the payload off.** Remove the payload line and work the CG out again. **It must stay between your limits**, because the aircraft will be test flown without its pod and because MR-10 asks what happens when a part is missing. If it does not, move the payload station closer to the CG and repeat step 6.
8. Enter `cg_aft_of_le_m` and run the checker. C6 and C7 must pass.
9. **Controls.** On the sketch, draw the elevator, ailerons and rudder. Label each with its ArduPilot Plane output: output 1 aileron (`SERVO1_FUNCTION` 4), output 2 elevator (19), output 3 throttle (70), output 4 rudder (21). These are the defaults on ArduPilot's four channel plane page.

### Definition of done

- `LEARNER=1 python3 -m pytest -q tests/test_learner_exercises.py -k lesson_3` reports **3 passed**.
- The checker shows **C6 PASS and C7 PASS**, with a static margin **between 10% and 15%** of the chord.
- A moment table in `build-record/mission/m8-balance.md` with every item, its station, the battery station you solved for, and **the CG with and without the payload, both inside your limits, in millimeters**.
- Your hand value of horizontal tail volume is within 0.02 of the checker's.
- From stage 1: the distance in millimeters between the glider's computed neutral point and its last steady station.

## 5. Predict and explain (10 min)

Write these down before the step that answers them:

1. With the bigger card tailplane and the same balance mark, will the glider fly steadily at the station where it failed? Say why in one sentence.
2. For your fixed wing design, where is the neutral point as a percent of the chord? (Wing alone is about 25%.)
3. Will the battery end up ahead of the wing's leading edge, under the wing, or behind it?
4. Your quadcopter's camera plate is moved 30 mm toward the nose. Does it become unstable in the way an aircraft with a wing would? What does change?

Compare each with the result. Then explain aloud what the neutral point is, without using the words "neutral point". Use [tutor/lesson-3.md](tutor/lesson-3.md).

## 6. Industry note (5 min)

Every certificated aircraft has CG limits set by its maker, and the pilot or loadmaster works out weight and balance before flight with the same moment table you just made: weight x arm for each item, summed, divided by the total weight. The FAA's Pilot's Handbook devotes a chapter to it and ties the limits directly to stability and control. Loading outside them is treated as an unsafe condition, not a performance penalty.

One way it could be better: for small unmanned aircraft the balance check is often a fingertip under the wing at a mark, done once when the aircraft is new. Payload swaps, a different battery, or a repair with extra glue then go unrecorded. A short moment table kept with the aircraft's weight budget, updated whenever a part changes, costs five minutes and would have saved the wing in the story at the top. Your quadcopter's Module 3 weight budget has room for a station column. Add one.

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): tail volumes, neutral point, CG target and limits in millimeters, battery station, and the glider's computed against measured aft limit. One photo: the glider with the CG and neutral point marks and the card tailplane.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [FAA Pilot's Handbook of Aeronautical Knowledge, chapter 5](https://www.faa.gov/sites/faa.gov/files/07_phak_ch5_0.pdf) (longitudinal stability and the position of the CG, dihedral and lateral stability). Read 2026-12-07.
- [FAA Pilot's Handbook of Aeronautical Knowledge, chapter 10, Weight and Balance](https://www.faa.gov/sites/faa.gov/files/12_phak_ch10.pdf) (CG limits, moments and arms, effect of CG on stability and control). Read 2026-12-07.
- [FAA Glider Flying Handbook, chapter 3](https://www.faa.gov/regulations_policies/handbooks_manuals/aviation/glider_handbook/gfh_chapter_3.pdf) (static stability, dihedral). Read 2026-12-07.
- [ArduPilot Plane: four channel plane setup](https://ardupilot.org/plane/docs/guide-four-channel-plane.html) (`SERVO1_FUNCTION` 4 aileron, `SERVO2_FUNCTION` 19 elevator, `SERVO3_FUNCTION` 70 throttle, `SERVO4_FUNCTION` 21 rudder). Read 2026-12-07.
- [ArduPilot Copter: log messages](https://ardupilot.org/copter/docs/logmessages.html) (`RCOU`, servo channel output values). Read 2026-12-07.
- [MISSION.md](../MISSION.md) for MR-8, MR-9 and MR-10.

What was confirmed on 2026-12-07 and what is still open are in [TO-VERIFY.md](TO-VERIFY.md). Still open and used in this lesson: the tail volume ranges (0.30 to 0.80 and 0.02 to 0.08) and the static margin range (5% to 20%) are common first-design ranges that were read as search summaries only. The neutral point formula in `code/sizing/stability.py` is the usual wing and tail estimate and was not read at a source today. Your glider's sweep is the check on it.
