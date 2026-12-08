# Space 2, Capstone 1: Staging

**Capstone, gate 2 of 5.** This session takes you from one motor to two, one above the other. You build and fly a **commercial two-stage kit**, exactly to its instructions, and you measure and predict it as two rockets: the full stack, and what is left after the booster drops.

**Goal:** read the rocket equation one stage at a time, find the center of gravity, center of pressure and margin of **every flight configuration**, write a staged simulator, and fly a two-stage kit twice with predictions written first.

**Serves:** CR-1, CR-2, CR-3, CR-6, CR-7 and CR-10 in [README.md](README.md). It closes gate 2.

**Gate check.** Gate 1 must be closed: your own single motor design from [Build Session B](build-session-b.md) has flown and its flight report is written. Run `python3 tools/progression.py` in `code/`.

**You need:**

- A commercial two-stage kit that takes 18 mm motors, and the motors **its own instructions list** for the booster and for the upper stage. See [parts.md](parts.md)
- The 0.1 g scale, ruler, tape measure, string, the altimeter
- Laptop with this module's [code/](code/README.md) folder and your passing `exercises/my_sim.py`
- For the flight: the launch day check and the capstone rules in [README.md](README.md), and [templates/capstone-flight-card.md](templates/capstone-flight-card.md)

> **Safety check.** No motor is ignited at the bench. Motors come out of their package only to be weighed and fitted for balancing, with no starter anywhere near. **You join the booster motor to the upper stage motor only at the field, only the way the kit's instructions show, and you change nothing about either motor.** A staged rocket flies only at a club launch, after the range safety officer has seen your numbers and said yes.

## 1. On the job (3 min)

A launch vehicle's first stage is most of its mass and is empty two or three minutes after liftoff. Every kilogram of empty tank carried further costs speed at the end. So the vehicle is cut in two: the empty part is dropped, and a smaller engine pushes a much lighter rocket. The price is a separation that must work, an engine that must start in flight, and a vehicle that changes its mass, its balance and its shape in a fraction of a second. The stability engineer signs off each of those shapes separately. Today you do the same on a rocket the length of your forearm.

## 2. Concept (12 min)

![Staging: drop the dead mass, then burn again](diagrams/c1-concept-staging.svg)

**Why stage.** From Space 1, the rocket equation gives the speed one burn can add, with no gravity and no drag. Read it aloud:

**Δv = Isp × g0 × ln(m_start / m_end)**

- **Δv** is the speed gained, in m/s.
- **Isp** is specific impulse, in seconds: about 80 s for these motors (Lesson 1).
- **g0** is 9.81 m/s².
- **m_start** is everything attached when the burn begins. **m_end** is the same, less the propellant burned.
- **ln** is the natural logarithm. It grows slowly: the ratio must be squared to double the gain.

A staged rocket uses the equation **once per stage and adds the results**. The trick is in m_start: for the second burn it no longer contains the spent booster.

**Sanity check** with the example stack in `code/data/stacks/example-two-stage.json`. Booster burn: 84.9 g to 79.3 g, ratio 1.071, gain 53 m/s. The 23 g booster drops. Upper burn: 56.4 g to 53.0 g, ratio 1.062, gain 42 m/s. **Total 95 m/s. The same two motors in one burn with nothing dropped: 83 m/s.**

**How a kit stages.** A **booster motor** is marked with a **-0**: no delay, no ejection charge. When its propellant burns through, the flame reaches the motor above and lights it. This is **direct staging**. The kit's instructions show exactly how the two motors are joined. You do that, and nothing else.

**Two rockets, two margins.** At separation the tail mass goes, so the **CG moves forward**. The booster's fins go too, so the **CP moves forward**. The margin after separation is a new number. **Every flight configuration needs its own CG, CP and margin**, at ignition and at burnout.

**Recovery, per piece.** The upper stage has a delay, an ejection charge and a parachute, as before. A light booster usually has no recovery device and **tumbles**: unstable on purpose, falling flat and slow. Whether that is slow enough is a number you compute and then measure.

**Picture it.** A hiker sets out with two full water bottles. When the first is empty, carrying it further costs effort and gives nothing, so it is left at a hut. The hiker and pack are **m_end** of the last stage, each full bottle is one stage's **propellant**, and leaving the empty bottle is **separation**: it makes **m_start** of the next leg smaller. Where the picture breaks: a bottle costs nothing to drop, while a dropped stage needs its own fins, a joint and an ignition in mid-air, each of which adds mass and can fail.

## 3. Bench demo (20 min)

### Two configurations of one stack

![CG and CP shift at separation](diagrams/c1-bench-configurations.svg)

The example stack is the Lesson 3 example rocket with a booster added below it. Its numbers are made up. It is not a kit.

1. Open `code/data/stacks/example-two-stage.json`. Stages are listed **booster first**. Every position is in mm from the nose tip **of the whole stack**. Find the booster's `"codes": ["B6-0"]` and the upper stage's `"A8-5"`.
2. **Predict** (part 5, Prediction 1) before you run anything.
3. Print the sheet:

```
cd space-2-model-rockets/code
python3 tools/stack_sheet.py data/stacks/example-two-stage.json
```

4. Read the **Configurations** block. Full stack: 84.9 g, CG 247.1 mm, CP 294.5 mm, margin **1.89 calibers**. Upper stage alone: 56.4 g, CG 199.2 mm, CP 244.3 mm, margin **1.80**. Separation moved the CG forward 48 mm and the CP forward 50 mm.
5. Check one CG by hand with the Lesson 1 formula: sum of mass × position, divided by total mass, for the eleven masses and two motors in the file. You should land within 0.2 mm of 247.1.
6. Read the **Rocket equation** block and redo the booster's line on a calculator: 78.8 × 9.81 × ln(84.9 / 79.3), which is 53 m/s.
7. Read the **Flight** block: the booster burns out at 0.86 s, 21 m up, at 43 m/s. The upper stage lights there, and the peak is **208 m**. The booster, 23 g with its spent motor, tumbles in at 8.3 m/s with 0.8 J.
8. Read **What can go wrong**. If the upper stage does not light, 56 g comes down with no parachute at about 37 m/s. The sustainer's ejection charge sits behind a motor that never burned, so nothing opens. **This is the failure the range is cleared for**, and why the range safety officer wants to see this line.
9. The sheet ends with `Checks failed: 3`. All three are blanks the file leaves for you: the propellant mass and the maximum liftoff weight, read off the package.

## 4. Build task (35 min at the bench, glue time, and two flights)

![Measure the kit in both configurations](diagrams/c1-build-two-stage-measure.svg)

### Step 1: write the staged simulator (15 min)

In `code/exercises/my_staging.py`, write `delta_v`, `stack_delta_v` and `fly_stack`. Start from your own `my_sim.fly`: the physics lines are the same four. What is new is a loop over stages, each with its own motor clock starting at zero, its own carried mass, and its own drag coefficient and diameter.

```
LEARNER=1 python3 -m pytest -q tests/test_learner_capstone.py -k staging
```

### Step 2: build the kit to its instructions

1. **Read the motor lists on the package first**: which booster motors, which upper stage motors, and which pair is named for a first flight. Buy only those. Photograph the panel.
2. Build both stages exactly as instructed. Do not paint yet.
3. Read the instructions' staging page twice: how the stages fit together, how the motors are joined, and where any vent holes are. Do not alter any of it.

### Step 3: measure it as two rockets

1. Weigh the upper stage ready to fly with no motor, the booster with no motor, and each motor. Then the full stack. **The stack must equal the sum within 0.5 g.**
2. Balance the **full stack** with both motors in. Then the **upper stage alone** with its motor in. Write both CGs from the nose tip.
3. Measure both fin sets as in Lesson 2, and where the stages part.
4. Copy the example file to `code/data/stacks/my-two-stage.json` and replace every number. Put your weighed motor masses in `"weighed_mass_g"`. Read **propellant mass per motor** and the **maximum liftoff weight** off the packages or the maker's chart into `"propellant_g_from_package"` and `"maker_max_liftoff_g"`.
5. Run `stack_sheet.py` on your file. Your measured CGs and the sheet's computed CGs should agree **within 5 mm**. If not, a mass or a position in the file is wrong.

### Step 4: the booster's fall

The booster has no parachute. Find out how it lands **before** it flies.

1. Tape a weighed dummy mass inside the booster equal to a spent motor. Use coins. No motor is involved.
2. **Predict** its fall time over your Lesson 3 drop height (Prediction 2).
3. Drop it 5 times from rest, tail first, and time it as you did the parachute. Does it turn flat and tumble, or does it fall straight like a dart?
4. Put the fitted area and drag coefficient in `"recovery"`. If the sheet reports more than **1.0 J** at landing, or the booster fell like a dart, show the club before flying.

### Step 5: review, then fly twice

1. Fill in [templates/capstone-flight-card.md](templates/capstone-flight-card.md): both margins, the predicted staging height and speed, the peak, and the upper-stage-fails line.
2. At the field, do the launch day check, then **show the card and the sheet to the range safety officer and say: "two-stage, direct staging, first flight."** Ask what standoff distance they want for a staged rocket. Stand where they say.
3. Prepare the motors only as the kit's instructions show. Fly the motor pair the kit names for a first flight.
4. Watch for: straight boost, the moment of staging, the booster falling away, the upper stage's smoke trail, ejection.
5. Recover **both pieces**. Read the altimeter. Inspect the booster's forward end and the upper stage's tail for scorching.
6. Log the flight in `code/rocketlab/my_capstone.py` under gate 2. Fly a second time only if the inspection finds nothing.

### Definition of done

- `my_staging` passes its tests: burnout speeds and peak **within 1%** of the reference on three cases.
- `data/stacks/my-two-stage.json` holds measured numbers, and `stack_sheet.py` on it prints **`Checks failed: 0`**.
- **Both configurations have a margin of 1.0 caliber or more**, at ignition and at burnout, and measured CGs agree with computed CGs within 5 mm.
- The booster's fall was predicted, timed over 3 kept drops, and its landing energy is written down.
- **Two flights** with the range safety officer's approval, staging seen on both, both pieces recovered both times, each with a card written first. `tools/progression.py` shows **gate 2 CLOSED**.

If no launch has happened, everything but the last item is done and gate 2 reads "open, waiting on launch date". **Gate 3 does not open until it closes.**

## 5. Predict and explain (10 min)

**Prediction 1, before the sheet.** When the booster drops, does the margin go up, go down, or stay about the same? Write your answer and one sentence of reasoning.

**Prediction 2, before the drops.** The booster's fall time, from its side area and a drag coefficient of 1.0.

**Prediction 3, on the flight card.** Height and speed at staging, peak altitude with a range, and which piece lands first.

After:

1. Your measured peak against the prediction: high or low? The staged simulator has every error the single stage one had, plus one new one. What is it?
2. Change the upper stage motor's delay in your file to the next one sold. What happens to the speed at ejection?
3. Direct staging is not instant. If the upper motor took 0.2 s to light, the stack would coast for 0.2 s with no thrust. Which way does the peak move, and what else changes while the rocket coasts with a dead booster still attached or just gone?

Then explain aloud why a staged rocket needs a stability margin for each configuration, and which way each point moves at separation. Use the tutor prompt in [tutor/capstone-1.md](tutor/capstone-1.md).

## 6. Industry note (5 min)

Launch vehicle programs treat each flight configuration as its own vehicle for analysis: mass properties, aerodynamics and control are worked out for the full stack, for each stage after separation, and for the instants in between. Separation is tested as an event of its own, on the ground where it can be, because it cannot be tried twice in flight. The FAA's rule for the largest amateur rockets asks for the same thinking in writing: 14 CFR 101.29(b) requires, for a Class 3 rocket, "the planned flight profile and sequence of events" and "all nominal impact areas, including those for any spent motors and other discarded hardware".

One way it could be better: analysis usually covers the planned sequence well and the off-nominal ones thinly. Your sheet prints "upper stage fails to light" on every run for that reason. A line that is always on the page gets read.

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): kit, motor pair, both margins, predicted and measured peak, staging seen yes or no, pieces recovered. One photo: both stages on the scale, or both recovered pieces side by side.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [14 CFR 101.22, 101.23 and 101.29](https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-101/subpart-C), read through the eCFR API on 2026-12-08 (the quoted words of 101.29(b) are from that text)
- NAR Model Rocket Safety Code, revision of August 2012, rules 2, 5 and 10, read in a reprint. Details in [TO-VERIFY.md](TO-VERIFY.md)
- [openrocket/motor-database](https://github.com/openrocket/motor-database) (thrust curves and motor masses. The B6 file describes the B6-0 booster motor)
- That a -0 motor has no delay and no ejection charge, and which motors a given kit takes, were read as web search summaries of the maker's product pages only. **The kit's own instructions are the source for how its motors are joined.** See [TO-VERIFY.md](TO-VERIFY.md)

The example stack is made up. Every number quoted for it was produced by the code in [code/](code/README.md) and is pinned by a test. The 1.0 J limit for a tumbling part is this course's choice, not a standard.
