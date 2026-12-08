# Space 1, Lesson 1: Motion and force

**Goal:** read the equations of motion and Newton's laws term by term, check an equation by its units, and measure the acceleration of gravity in your own house to within 2%, with an error budget that says why you should believe it.

**Serves:** the module goal. Every later equation in this module, and every thrust and drag number in Space 2, is built from the six quantities in this lesson: position, velocity, acceleration, mass, force and time.

**You need:**

- A soft, light ball: a tennis ball is ideal
- 1.5 m of thin string, a sock or small cloth bag, and about 100 g of dry rice (or the tennis ball in the sock)
- A tape measure of 3 m or longer, masking tape, a pencil
- A phone that records video, ideally with a slow motion mode, and something to prop it on
- A second device that shows a running stopwatch with hundredths of a second (a laptop will do)
- Laptop with Python 3.9 or newer and `pytest`
- This module's [code/](code/README.md) folder
- Parts and prices are in [parts.md](parts.md)

> **Safety check.** Nothing here uses power, heat or height. Drop and swing only soft, light things: a tennis ball, a sock of rice. Keep both feet on the floor: 2.00 m is a raised arm, not a ladder. Clear the floor under the drop and the space around the swing.

## 1. On the job (3 min)

A procedure calls for lifting an 180 kg test article with a sling rated in newtons, and the crane's scale reads in pounds. Three units, two different physical quantities, one decision: is the sling strong enough? The technician who knows that **mass is how much stuff, and weight is the force gravity puts on it**, converts once, writes the units beside every number, and gets it right. The same habit, units beside every number, is what catches a wrong equation before it reaches hardware.

## 2. Concept (12 min)

**Position** is where something is, in meters (m). **Velocity** is how fast position changes, in meters per second (m/s), with a direction. **Acceleration** is how fast velocity changes, in meters per second, per second (m/s^2).

With a steady acceleration a, starting from rest:

- speed after time t: **v = a t**
- distance covered: **x = (1/2) a t^2**

Read the second one aloud. x is distance in m. a is acceleration in m/s^2. t is time in s, squared. Double a and the distance doubles. **Double t and the distance is four times as large.** Sanity check: a dropped ball has a = 9.81 m/s^2, so after 1 s it has fallen 4.9 m and is moving at 9.81 m/s.

**Newton's three laws:**

1. With no net force, a thing keeps its velocity. At rest it stays at rest. Moving, it keeps moving in a straight line.
2. **F = m a.** Net force equals mass times acceleration.
3. Forces come in pairs. If A pushes B, B pushes A equally hard the other way.

![Force, mass and acceleration](diagrams/l1-concept-force-mass-acceleration.svg)

Read the second law term by term. **F** is the net force in newtons (N). **m** is mass in kilograms (kg). **a** is acceleration in m/s^2. Double the force and the acceleration doubles. Double the mass, with the same force, and the acceleration halves. Sanity check: 2 N on 1 kg gives 2 m/s^2.

**Mass against weight.** Mass is the amount of matter, in kg. It is the same on the Moon. **Weight is a force: W = m g**, in newtons, where g is the local acceleration of gravity, about 9.81 m/s^2 at the Earth's surface. A 1 kg mass weighs 9.81 N here.

**Checking by units.** Every term in an equation must come out in the same unit. In x = (1/2) a t^2 the right side is (m/s^2) times s^2, which is m. Good. If someone writes x = (1/2) a t, the right side is m/s, a speed, not a distance. The equation is wrong and you did not need a single number to know it. Pure numbers such as 1/2 and pi carry no unit, so a units check cannot catch a missing 2.

**Picture it.** Push an empty shopping cart, then a full one, with the same shove. Your shove is **F**, the load in the cart is **m**, and how quickly the cart picks up speed is **a**. The full cart gains speed more slowly for the same shove, which is F = m a with m made bigger. Where the picture breaks: a real cart has friction in its wheels, so it slows down when you let go, and that hides the first law, which says that with no friction it would roll on at the same speed for ever.

## 3. Bench demo (20 min)

You time a 2 m drop with video. It gives g, and it shows how much a timing error costs.

![Drop test setup](diagrams/l1-bench-drop-setup.svg)

### Stage 1: find your camera's true frame rate (6 min)

1. Read the frame rate of your phone's slow motion mode in its camera settings. Typical values are 120 or 240 frames per second (fps). Normal video is 30 or 60 fps. Write down what the screen says.
2. Film the running stopwatch for 5 seconds in the mode you will use.
3. Open the clip in a player that steps one frame at a time. Count the frames between the stopwatch showing 1.00 and 2.00.
4. **That count is your real recorded frames per second.** Use it, not the number in the settings, if they differ.

### Stage 2: the drop (14 min)

1. Tape a mark on a wall or door frame **2.00 m** above the floor. Measure it twice.
2. Prop the phone 2 to 3 m back so the mark and the floor are both in the frame.
3. **Predict first** (part 5): the fall time in seconds and in frames.
4. Hold the ball with its bottom level with the mark. Start recording. Let go without pushing. Do it three times.
5. For each drop, step through the clip. Count frames from the first frame where the ball has left your fingers to the first frame where it touches the floor.
6. Run the numbers for each drop, with your own frame count and frame rate:

```
cd space-1-physics-orbits/code
python3 tools/g_drop.py --height 2.00 --frames 153 --fps 240
```

| Drop | Frames | Time, s | g, m/s^2 | Worst-case error |
| --- | --- | --- | --- | --- |
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |

The tool assumes you could be wrong by 2 frames in total, one at each end. Look at what that costs: at 240 fps it is about 3% in g, at 60 fps about 11%, at 30 fps about 21%. **Time is squared in g = 2 h / t^2, so a 1% error in time is a 2% error in g.**

## 4. Build task (35 min)

A drop lasts 0.64 s, which is hard to time. A pendulum repeats, so you can time 20 swings and divide. That is how you get g to within 2%.

![Pendulum setup](diagrams/l1-build-pendulum.svg)

### Step 1: run the tests and read the units file (5 min)

```
cd space-1-physics-orbits/code
python3 -m pytest -q
```

Expected: **151 passed, 12 skipped**. Open `tests/test_units.py`. Each test is one equation from this module checked by its units. Open `orbitlab/units.py` and check the pendulum formula yourself in a Python prompt:

```
from orbitlab.units import M, S
g = M / S**2
(M / g) ** 0.5        # prints: s
(g / M) ** 0.5        # the formula upside down prints: s^-1
```

### Step 2: build the pendulum (8 min)

1. Put about 100 g of rice in the sock and knot it tight, or use the tennis ball in the sock. This is the **bob**.
2. Tie the string to the sock and hang it from a fixed point so that the bob swings clear: a hook, a door frame with the string trapped under tape and a pencil, a shelf edge. The pivot must not move.
3. Make the length about 1 m. **Measure L from the pivot to the middle of the bob**, to the nearest millimeter if you can. Write down L and how wrong it could be. The middle of a sock of rice is a judgment: 5 mm either way is honest.

### Step 3: predict, then time (10 min)

1. **Predict** the time for 20 swings from T = 2 pi sqrt(L / g) with your L and g = 9.81. Write it down.
2. Pull the bob about 15 cm to the side for a 1 m string (under 10 degrees) and let go without pushing.
3. Let it settle for two swings. Start the stopwatch as the bob passes the lowest point, counting "zero". Stop on "twenty" at the same point, moving the same way.
4. Do it three times. Write down all three times.

### Step 4: your g and its error budget (12 min)

Open `orbitlab/my_work.py`. Write `my_g_from_pendulum` yourself from g = 4 pi^2 L / T^2, and fill in the five Lesson 1 numbers using your middle time.

```
LEARNER=1 python3 -m pytest tests/test_learner_exercises.py -k lesson_1
python3 tools/g_pendulum.py --length 1.000 --swings 20 --time 40.1 --length-error 0.005 --time-error 0.2
```

Use your own numbers in the second command. For the time error, use half the spread of your three runs or 0.2 s, whichever is larger.

Create `build-record/space-1/g-measurement.md` with this table:

| Method | g, m/s^2 | Error from length or height | Error from time | Worst case | Reference inside the budget? |
| --- | --- | --- | --- | --- | --- |
| Drop, best of 3 | | | | | |
| Pendulum, 20 swings | | | | | |

The reference is the value the tool prints for your latitude, about **9.80 m/s^2** in Massachusetts. The round figure 9.81 is fine for everything else in this course.

Under the table write two lines: which single term dominates each budget, and what you would change to halve it.

### Definition of done

- `python3 -m pytest -q` reports **151 passed**, and the two Lesson 1 learner tests pass with `LEARNER=1`.
- **Your pendulum g is between 9.61 and 10.01 m/s^2** (within 2% of 9.81), and the reference value lies inside your own worst-case budget. If it does not, you have found an error you did not budget for: find it before moving on.
- `g-measurement.md` has both rows, with the dominant error term named for each.
- Your predicted and measured times for 20 swings are written side by side.

## 5. Predict and explain (10 min)

**The predictions.** Before Stage 2 step 4: the fall time from 2.00 m, from t = sqrt(2 h / g), in seconds and in frames at your real frame rate. Before Step 3 of the build: the time for 20 swings at your L.

After measuring:

1. Your drop and your pendulum gave two values of g. Which do you trust more, and what in the budgets says so?
2. You timed 20 swings. What would the time error term be if you had timed 5? Run the tool and see.
3. The pendulum formula has no mass in it. Swap the rice for the tennis ball at the same L and predict the change in period before you try it.

Then explain F = m a and W = m g aloud, term by term, and say why the bob's mass cancels. Use the tutor prompt in [tutor/lesson-1.md](tutor/lesson-1.md).

## 6. Industry note (5 min)

A measurement in an aerospace shop is never just a number. It comes with the instrument used, its calibration date and an **uncertainty**: how far the true value could be from the reading. The international reference for working that out is the Guide to the Expression of Uncertainty in Measurement, known as the GUM, published by the Joint Committee for Guides in Metrology. Its core idea is the one you just used: list each source of error, convert each to its effect on the result, then combine them.

One way it could be better: budgets are often filled in after the measurement, to justify it. You wrote yours with the dominant term named, which tells you what to fix. A budget that names its largest term and what would halve it is a plan, not paperwork.

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): your two values of g, the worst-case error of each, and the dominant term. One photo: the pendulum hanging, with the tape measure beside it.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [FAA: Aviation Maintenance Technician Handbook, General (FAA-H-8083-30B)](https://www.faa.gov/regulations_policies/handbooks_manuals/aviation/amtg_handbook.pdf), Chapter 5, Physics for Aviation (mass and weight, force, motion and Newton's laws are section headings there)
- [FAA: Aviation Mechanic General, Airframe and Powerplant Airman Certification Standards (FAA-S-ACS-1)](https://www.faa.gov/training_testing/testing/acs/Aviation_Mechanic_Certification_Standards.pdf), Subject J, Physics for Aviation
- Guide to the Expression of Uncertainty in Measurement (JCGM 100), from the [BIPM](https://www.bipm.org/en/committees/jc/jcgm/publications). Named only. Nothing is quoted from it

The equations in this lesson are standard physics. Every worked number is checked by a test in `code/tests/test_kinematics.py` and `code/tests/test_units.py`. What was confirmed at a source and what is still open is in [TO-VERIFY.md](TO-VERIFY.md).
