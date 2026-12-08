# Space 2, Capstone 2: Clusters

**Capstone, gate 3 of 5.** Several motors side by side, lit at the same instant. You work out what adds and what does not, what the odds are that every motor lights, and what the rocket does when one does not. Then you fly a **three motor cluster** twice.

**Goal:** sum thrust and impulse for a cluster, compute the probability that all N motors light, compute the turning moment and the balance angle when one fails, and fly a three motor cluster with those numbers on the card.

**Serves:** CR-1 to CR-5 and CR-10 in [README.md](README.md). It closes gate 3.

**Gate check.** Gate 2 must be closed: two logged flights of the two-stage kit. Run `python3 tools/progression.py`.

**You need:**

- A three motor cluster rocket for 18 mm motors: a commercial kit built to its instructions, or your own design from the parts in [parts.md](parts.md)
- Motors on the kit's list, or class A or B motors for your own design, **all three identical and from the same pack date where you can**
- The 0.1 g scale, ruler, string, the altimeter
- Laptop with this module's [code/](code/README.md) folder
- A named mentor at the club who has flown clusters. You need their name before the build task ends

> **Safety check.** No motor is ignited at the bench and no starter is fitted there. **You do not build, modify or improvise any ignition equipment.** A cluster is lit with the club's range equipment, or a commercial launch controller whose maker says it is for clusters, using the starters that came with the motors, fitted as the maker's instructions say. A cluster flies only at a club launch, after the range safety officer has approved the design.

## 1. On the job (3 min)

An engine-out review asks one question of a vehicle with several engines: if one fails at the worst moment, what happens next? The answer is a table. For each engine, the thrust that remains, the moment the missing one leaves behind, how fast the vehicle turns, and whether what is left can correct it. Vehicles that pass get to say "engine-out capable" for part of the flight. Vehicles that fail the table get fewer engines, a different layout, or a longer wait on the pad. You fill in that table today for three motors.

## 2. Concept (12 min)

![One motor out](diagrams/c2-concept-motor-out.svg)

**What adds.** Motors lit together push together. **Thrust adds. Total impulse adds. Propellant mass adds.** Three B6 motors give 3 × 4.33 = 13.0 N s, which is class D. **Burn time does not add**, and neither does specific impulse: the cluster burns as long as one motor.

**The odds.** If one motor lights with probability p each time the button is pressed, and the motors do not affect each other, then

**P(all light) = p^N**

- **p** is the chance for one motor, between 0 and 1.
- **N** is the number of motors.
- Doubling N **squares** the result. At p = 0.98: one motor 98%, three 94.1%, seven 86.8%, ten 81.7%.

Nobody can hand you p. You estimate it from your own logged ignitions, and a clean record proves less than it seems: **30 ignitions with no failure still allow a failure rate near 10%**.

**One motor out.** The remaining thrust no longer passes through the centerline. A force off to one side is a **moment**:

**M = T_out × r**

- **M** is the turning moment, in newton-meters.
- **T_out** is the thrust the dead motor would have given, in newtons.
- **r** is its distance from the centerline, in meters.

The nose turns **toward the dead motor's side**. The fins push back with a moment that grows with speed squared. The two balance at an angle of attack:

**angle = (T_out × r) / (0.5 × ρ × v² × A × CNα × arm)**

Here **A** is the area of the tube at the nose's base, **CNα** is the Barrowman total from Lesson 2, and **arm** is CP minus CG. **Double the speed and the angle falls to a quarter.** The danger is the first meters after the rail, where v is small. **Sanity check**, example cluster: 5.05 N × 0.0121 m = 0.061 N m. At 15 m/s the balance angle is 8.3°, at 30 m/s it is 2.1°.

**Picture it.** Push a loaded shopping trolley with both hands, then let one hand go. The trolley swings toward the side you let go of. Each hand is a motor's **thrust**, the distance from the handle's middle to your hand is **r**, and push times that distance is the **moment M**. Wide hands turn it harder than hands close together, which is why motors are packed near the centerline. Where the picture breaks: a trolley's wheels resist turning at any speed, while fins resist in proportion to **v²**, so a rocket has almost no correction in its first meters and plenty later.

## 3. Bench demo (20 min)

### The odds table, and what your record supports

![Ignition odds](diagrams/c2-bench-odds.svg)

1. **Predict** (part 5, Prediction 1).
2. Run:

```
cd space-2-model-rockets/code
python3 tools/ignition_odds.py --p 0.98 --n 3
python3 tools/ignition_odds.py --p 0.98 --n 7
python3 tools/ignition_odds.py --target 0.95 --n 7
python3 tools/ignition_odds.py --trials 30 --failures 0
```

3. Read the third result: for seven motors to all light 95 times in 100, each must light **99.27%** of the time.
4. Read the fourth: 30 clean ignitions support a planning value of 0.905 per motor, not 1. **The 0.98 in the first two lines was an assumption.** Count the ignitions you have logged so far in this module and run the tool on your own count.
5. The formula assumes the motors fail independently. Name one thing that would make them fail **together**. A launch system that cannot deliver enough current for three starters is the usual answer, and it is why clusters use the club's equipment.

### Three motors, one out

6. Run:

```
python3 tools/cluster_report.py --motor B6-4 --count 3 --layout triangle --pitch-mm 21
python3 tools/motor_out.py data/stacks/example-cluster-3.json
```

7. Read the cluster report: 12.98 N s, class D by total impulse, a tube of at least 42.2 mm inside, and with one motor out a thrust line 6.1 mm off center and a moment of **0.061 N m**.
8. Read the two columns of `motor_out.py`. All lit: 20.6 m/s off the rod, no tilt. One out: **16.2 m/s off the rod, tilt 8.0 degrees at burnout**, thrust to weight down from 9.4 to 6.3. The straight-up simulator says the peak falls from 139 m to 83 m.
9. Run it again with `--rod-m 1.8`. A longer rail means more speed before the fins are on their own, and the tilt falls to 6.6 degrees.

## 4. Build task (35 min at the bench, glue time, and two flights)

![Cluster layouts](diagrams/c2-build-layouts.svg)

### Step 1: write the sums (10 min)

Write `exercises/my_ignition.py` and `exercises/my_cluster.py`.

```
LEARNER=1 python3 -m pytest -q tests/test_learner_capstone.py -k "ignition or cluster"
```

### Step 2: the rocket

**Either** a commercial three motor cluster kit, built to its instructions, with motors from its list. **Or** your own design:

1. A body tube wide enough for three 18 mm motor tubes in a triangle. Measure the motor tubes you bought and compute the circle with `cluster_report.py`. Do not trust the 21 mm in the examples.
2. A three tube motor mount: three motor tubes glued side by side, two centering rings cut to fit, a thrust ring in each tube, and a retainer for each motor. **Every gap between the tubes is sealed**, or the ejection charges vent backward past the motors and the parachute stays in. Lesson 4's practice joint applies: build a spare ring joint and break it.
3. Fins, nose, recovery and altimeter bay as in Lesson 3, sized for three motors' worth of mass in the tail. Expect to add nose weight.

### Step 3: the design file and the checks

1. Copy `data/stacks/example-cluster-3.json` to `data/stacks/my-cluster.json`: one stage, three motors, your numbers. Fill in the propellant mass and maximum liftoff weight **per motor**, from the package.
2. Run `stack_sheet.py`. Change one thing at a time until it prints **`Checks failed: 0`**. Two checks are new:
   - `motor-out-slow`: with one motor out it must still leave the rod at 3 times your wind limit.
   - `motor-out-tilt`: with one motor out the tilt at burnout must be 30 degrees or less.
3. Usual cures, in order: a longer rail (ask the club what they have), more margin, motors closer together, less mass.

### Step 4: the mentor, and the ignition plan

1. Show your sheet to your mentor. Write their name in `MENTOR_NAME` in `rocketlab/my_capstone.py`.
2. Ask the club's launch control officer, **before launch day**: does the range equipment light three motor clusters, what do they want you to bring, and how do they want the starters connected? Write their answers on the flight card. **Follow their procedure and the starter maker's instructions. This course gives none of its own.**

### Step 5: ground tests, then fly twice

1. Ground tests G1 to G7 from Lesson 4, with G2 and the swing test done **with all three motors in**.
2. At the field: the launch day check. Show the range safety officer the sheet and say **"three motor cluster"**, with the one-out line. Ask the standoff distance.
3. Fly. Watch the first second: did all three light? A straight boost and three smoke trails say yes. A lean off the rail says count the trails.
4. After recovery, **look into each motor's nozzle end. A motor that did not light is still live.** Treat it as the misfire procedure says: tell the range safety officer and follow their instruction.
5. Log the flight under gate 3 with `pad_motors` 3 and how many lit at the first press.

### Definition of done

- `my_ignition` and `my_cluster` pass their tests.
- Your own ignition count is written down, with the planning value `ignition_odds.py --trials` gives for it.
- `stack_sheet.py` on `my-cluster.json` prints **`Checks failed: 0`**: margin **1.0 caliber or more**, one-out speed off the rod **at least 3 times your wind limit**, one-out tilt **30 degrees or less**.
- A named mentor has seen the sheet, and the launch control officer's ignition procedure is written on the card.
- **Two flights**, range safety officer approved, **all three motors lit on both**, recovered, each with a card written first. `tools/progression.py` shows **gate 3 CLOSED**.

A flight with a motor out is logged honestly and **does not count** toward the gate. It is still the most useful flight you will have: compare what you saw with the one-out column.

## 5. Predict and explain (10 min)

**Prediction 1, before the tools.** If one motor lights 98 times in 100, how often do all seven of a cluster light? Write a number before you compute it.

**Prediction 2, before `motor_out.py`.** With one of three motors out, does the rocket turn toward the dead motor or away from it? And is the tilt worse with a short rod or a long one?

**Prediction 3, on the flight card.** Peak altitude with all three lit, and with one out.

After:

1. Your record so far: how many ignitions, how many failures, what planning value? How many more clean ignitions would you need before 0.98 is supported?
2. In `my-cluster.json`, move the motors 5 mm further apart. What happens to the moment and the tilt? What does that say about where to put motors?
3. Why does the same missing motor matter less 0.5 s into the flight than at the end of the rod?

Then explain aloud what a missing motor does, using force, arm and speed. Use the tutor prompt in [tutor/capstone-2.md](tutor/capstone-2.md).

## 6. Industry note (5 min)

Multi-engine vehicles are analyzed with one engine out as a standard case, and reliability of a system that needs every part to work is computed as the product of the parts' reliabilities, as you did. Reliability numbers come from test counts, and a count of successes with no failures is reported as a bound, not as "100%".

One way it could be better: the product formula is only as good as the independence it assumes. Failures with a shared cause, such as one power supply feeding every igniter, are the ones that take out several at once, and they are easy to leave out because each part looks fine alone. Ask of every cluster: what do these motors share?

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): layout, motors, margin, one-out tilt, your ignition count and planning value, motors lit, predicted and measured peak. One photo: the motor mount from behind with a ruler across it.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- NAR Model Rocket Safety Code, revision of August 2012, rules 2, 3, 4, 5 and 7, read in a reprint. Details in [TO-VERIFY.md](TO-VERIFY.md)
- [14 CFR 101.22](https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-101/subpart-C/section-101.22), read through the eCFR API on 2026-12-08
- [openrocket/motor-database](https://github.com/openrocket/motor-database) (the B6 thrust curve: 4.33 N s, 5.05 N average)
- The probability formulas are standard: independent events multiply, and the bound from a clean record is the exact binomial bound, close to 3 divided by the number of trials.

The example cluster is made up. Every number quoted for it comes from [code/](code/README.md) and is pinned by a test. **The motor-out model is rough and has never been compared with a flight**: it uses the small-angle Barrowman slope, point masses and still air. The 30 degree limit and the 0.98 used in examples are this course's choices, not data. No reliability figure for any starter was found or is claimed.
