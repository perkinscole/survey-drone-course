# Space 2, Lesson 2: Stability

**Goal:** explain why a rocket flies nose first, compute your kit's center of pressure in code with tests, state its stability margin in calibers, and confirm it with a swing test.

**Serves:** SR-3 (stability margin of 1.0 caliber or more with the heaviest motor loaded). Safety code rule 5 asks you to check the stability of an untested rocket before flight. This lesson is how.

**You need:**

- The built kit, its package, and your Lesson 1 numbers in `code/rocketlab/my_rocket.py`
- One motor of the heaviest type the kit allows, in its package until the build task
- Stiff cardboard (a cereal box), scissors, pencil, ruler, masking tape
- 2.5 m of string
- An outdoor space with 5 m clear all round
- Laptop with this module's [code/](code/README.md) folder

> **Safety check.** No motor is ignited in this session. One motor is slid into the rocket for the balance and the swing test, **with no starter in it**, outdoors, away from heat and flame, and goes back into its package afterward. Nobody stands inside the swing circle.

## 1. On the job (3 min)

A sounding rocket team adds an instrument to the payload section late in the program. The instrument is light, but the fins were sized a year ago. Before anything else, an engineer recomputes two numbers: where the vehicle balances, and where the air's sideways force acts. If the second is not safely behind the first, the vehicle does not fly, however good the instrument is. That calculation is the oldest gate in rocketry and you run it today.

## 2. Concept (12 min)

![Center of gravity and center of pressure](diagrams/l2-concept-cg-cp.svg)

A rocket in flight is free to turn, and it turns about its **center of gravity (CG)**, the balance point you measured in Lesson 1.

When a gust tilts the rocket, air meets it slightly from the side and pushes sideways on the nose and on the fins. All those pushes add up to one force acting at one point: the **center of pressure (CP)**.

**If the CP is behind the CG, the sideways force swings the tail back into line. If the CP is ahead of the CG, it swings the nose further off, and the rocket tumbles.** Fins exist to put a large area at the back and so pull the CP aft.

**Stability margin.** Read it aloud:

**margin = (X_cp - X_cg) / d**

- **X_cp** is the CP's distance from the nose tip, in mm.
- **X_cg** is the CG's distance from the nose tip, in mm.
- **d** is the body tube diameter, in mm. One diameter is one **caliber**.

Move the CP back by one diameter and the margin rises by 1. Double the diameter with the same gap and the margin halves. **Sanity check:** CP at 244.3 mm, CG at 198.2 mm, diameter 25 mm gives 46.1 / 25 = **1.84 calibers**.

**The one caliber rule of thumb:** aim for a margin of 1 to 2. Below 1 there is too little room for error. Far above 2 the rocket turns hard into any wind. The CG moves forward as propellant burns, so check the margin **with the heaviest motor loaded**.

**Finding the CP.** Two methods:

- **Cardboard cutout.** Cut the rocket's side view from cardboard and balance it. That finds the middle of the side area. It is the CP only for air hitting the rocket square from the side, so it sits too far forward. Designing to it gives more fin than you need.
- **Barrowman equations.** For small tilt angles, each part gets a force coefficient and a position, and the CP is their weighted average:

**X_cp = (C_nose × X_nose + C_fins × X_fins) / (C_nose + C_fins)**

A plain body tube adds nothing at small angles. The bench demo reads the fin term.

**Picture it.** A weather vane on a roof. The pin it turns on is the **CG**. The broad tail is the **fins**, and the point where the wind's push on the whole vane adds up is the **CP**. The tail is behind the pin, so the wind swings the vane to point into it, and the distance from pin to tail is the **(X_cp - X_cg)** in the margin equation: a longer arm turns it more firmly. Put the broad end ahead of the pin and the vane flips round. Where the picture breaks: the vane's pin is fixed, while a rocket's CG moves as the motor burns, and the vane sits in the wind at any angle, while the Barrowman numbers hold only for small angles.

## 3. Bench demo (20 min)

### Stage 1: read the fin term on a worked example (10 min)

![Fin measurements](diagrams/l2-bench-fin-dimensions.svg)

The example rocket is `code/data/example_rocket.json`. **Its numbers are made up for teaching. It is not a real kit.** Nose: ogive, 70 mm long. Body: 25 mm diameter. Three fins: root 50, tip 30, span 40, sweep 25, front of the root chord 250 mm from the nose tip.

**The nose.** Its coefficient is **2** for any pointed shape. Its force acts at 0.466 of the nose length for an ogive (a curved nose), 0.667 for a cone, 0.5 for a parabola. Here: 0.466 × 70 = 32.6 mm.

**The fins.** Work through it with a calculator, one piece at a time:

**C_fins = K × 4 × n × (s / d)² / (1 + √(1 + (2 × l / (a + b))²))**

| Symbol | Meaning | Example |
| --- | --- | --- |
| n | number of fins | 3 |
| s | span, body surface to tip | 40 mm |
| d | body diameter | 25 mm |
| a, b | root chord, tip chord | 50, 30 mm |
| l | length of the mid chord line: √(s² + (sweep + b/2 - a/2)²) | √(40² + 15²) = 42.7 mm |
| K | body interference: 1 + r / (s + r), with r = d / 2 | 1 + 12.5 / 52.5 = 1.238 |

1. (s / d)² = 1.6² = 2.56. Times 4 × 3 = **30.72**. This is the part that matters most: **double the span and it goes up four times.**
2. 2 × l / (a + b) = 85.4 / 80 = 1.068. Squared, plus 1, square root: 1.463. Plus 1: **2.463**. This divides. A long swept fin (large l) is a little less effective than an upright one of the same span.
3. 30.72 / 2.463 = 12.47. Times K: **15.44**. K is more than 1 because a fin next to a body works better than a fin alone.

Where the fins' force acts:

**X_fins = X_le + (sweep / 3) × (a + 2b) / (a + b) + (a + b - a × b / (a + b)) / 6**

250 + 11.5 + 10.2 = **271.7 mm**. For an unswept rectangle this comes out a quarter of the chord back from the front edge.

**Together:** (2 × 32.6 + 15.44 × 271.7) / (2 + 15.44) = **244.3 mm**. The fins carry 15.44 of the 17.44, so the CP sits close to the fins. Check it:

```
cd space-2-model-rockets/code
python3 tools/stability_report.py --nose ogive --nose-length 70 --diameter 25 --body-length 230 \
  --fins 3 --root 50 --tip 30 --span 40 --sweep 25 --fin-le 250 --cg 198.2
```

### Stage 2: the cardboard cutout of your kit (10 min)

1. Lay the kit on the cardboard and trace its side view at full size: nose, body, and one fin on each side. Cut it out in one piece.
2. **Predict** (part 5, Prediction 1).
3. Balance the cutout across the ruler's edge. Mark the point and measure it from the nose tip. That is the cutout CP.

## 4. Build task (35 min)

### Step 1: measure the kit's shape (8 min)

Measure the six fin numbers in the diagram, the nose length you can see, and note the nose shape. Type them into the Lesson 2 block of `code/rocketlab/my_rocket.py`.

If your kit's fins are not plain trapezoids, use the trapezoid with the same root, tip and span, and write down that you did. It is one of the errors in your answer.

### Step 2: write the calculator (15 min)

Open `code/exercises/my_barrowman.py`. Write the three functions from the equations above. **Do not open `rocketlab/stability.py` first.** Then:

```
LEARNER=1 python3 -m pytest -q tests/test_learner_exercises.py -k barrowman
```

The test compares your functions with the reference on three rockets: an ogive with swept fins, a cone with four rectangular fins, and a parabola with triangular fins. When it passes, run your function on your kit's numbers and compare with `tools/stability_report.py` on the same numbers. They should agree within 1 mm.

### Step 3: the margin (4 min)

Use the CG you measured in Lesson 1 **with the heaviest motor loaded**:

margin = (your CP - your loaded CG) / diameter

Then run the check that reads your own numbers:

```
LEARNER=1 python3 -m pytest -q tests/test_learner_exercises.py -k lesson_2
```

### Step 4: the swing test (8 min)

![Swing test](diagrams/l2-build-swing-test.svg)

1. Outdoors. Prepare the rocket as for flight: wadding, parachute, nose cone, and the heaviest allowed motor, **no starter**.
2. Find the loaded balance point again. Tie a loop of string snugly round the body at that point and tape it so it cannot slide. The rocket should hang level.
3. Check that nobody is within 5 m. **Predict** (part 5, Prediction 2).
4. With about 2 m of string, start the rocket moving slowly with the nose pointing forward, then swing it in a level circle over your head.
5. Watch which end leads. Do three separate swings.
6. Take the motor out and put it back in its package.

If the nose leads every time, the rocket is stable. If it flies sideways or tail first on every try, **do not fly it**: re-measure the CG and the CP. The swing test is harsher than flight, because the air meets the rocket at large angles and the string pulls on it. A rocket with a small positive margin can fail the swing and still fly straight. A fail still means stop and check.

Write `build-record/test-cards/s2-kit-stability.md`: the six fin measurements, your CP, the cutout CP, the loaded CG, the margin, and the three swing results.

### Definition of done

- Your own Barrowman functions pass their test, and your CP for the kit agrees with `stability_report.py` **within 1 mm**.
- The margin with the heaviest motor loaded is written down and is **1.0 caliber or more**. Both Lesson 2 tests pass.
- The cutout CP and the Barrowman CP are both recorded, with the **difference in millimeters**.
- The swing test result is recorded: **nose first on 3 of 3 swings**.

## 5. Predict and explain (10 min)

**Prediction 1, before you balance the cutout.** Will the cutout CP be ahead of or behind your Barrowman CP, and by roughly how many millimeters? For the example rocket the two are 45 mm apart.

**Prediction 2, before the swing.** Nose first or not? Say what margin you are relying on.

After measuring:

1. Was the cutout CP ahead? By how much, in calibers? If you had designed the kit's fins with the cutout method, would they be larger or smaller than they are?
2. Recompute the margin with the CG you measured with **no** motor. Which way did it move, and what does that say about the margin at burnout compared with liftoff?
3. Run `stability_report.py` on your kit with the span halved. What happens to the fin coefficient and to the margin?

Then explain aloud why moving weight into the nose and making the fins bigger both make a rocket more stable, and which of the two costs altitude. Use the tutor prompt in [tutor/lesson-2.md](tutor/lesson-2.md).

## 6. Industry note (5 min)

Launch vehicle and sounding rocket programs track the margin between CG and CP through the whole flight, because both move: the CG as propellant burns, the CP with speed and angle. The margin is recomputed whenever mass moves, and a mass change anywhere on the vehicle goes through a controlled record for that reason. The slender-body method you used today was written up by James Barrowman in a 1967 thesis that NASA hosts on its technical reports server.

One way it could be better: a single margin number at liftoff hides the worst moment. The rocket is slowest, and so most easily tilted by wind, just as it leaves the rod. A better check states the margin at liftoff and at burnout, and the speed off the rod against the wind. Your design sheet in Lesson 3 does all three.

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): Barrowman CP, cutout CP, loaded CG, margin in calibers, swing result. One photo: the cutout balanced on the ruler next to the kit.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [NASA Rockets Educator Guide](https://www.nasa.gov/wp-content/uploads/2012/07/rockets-educator-guide-20.pdf), "Rocket Stability Determination (Swing Test)" (center of mass ahead of center of pressure for stability, the cardboard silhouette method, the swing test with the rocket set up as for launch, adding nose mass or fin area to fix an unstable design)
- [James S. Barrowman, "The Practical Calculation of the Aerodynamic Characteristics of Slender Finned Vehicles", 1967](https://ntrs.nasa.gov/citations/20010047838), NASA Technical Reports Server (the citation record was read on 2026-12-08. The equations in this lesson are written in the form commonly published for model rocketry and were **not** checked line by line against the thesis)
- NAR Model Rocket Safety Code, revision of August 2012, rule 5 (check the stability of an untested rocket before flight), read in a reprint. Details in [TO-VERIFY.md](TO-VERIFY.md)

The equations' form, the nose factors and the one caliber rule are listed as open in [TO-VERIFY.md](TO-VERIFY.md). Lesson 3 has you compare your CP with OpenRocket's, which is an independent check.
