# Space 2, Lesson 1: How a model rocket flies

**Goal:** name the four phases of a flight and the forces in each, read a motor code character by character, and get total impulse out of a published thrust curve. Then build the kit, weigh it and find its center of gravity.

**Serves:** SR-1 and SR-2 (a legal model rocket on a certified motor that can lift it). It produces the measured kit that Lesson 2 and Build Session A work on.

**You need:**

- The beginner launch set from [parts.md](parts.md) and the glue its instructions ask for
- The three packs of motors, **unopened until step 3 of the build task**
- The 0.1 g scale, a ruler of 300 mm or longer, a pencil, a paper strip, masking tape
- Laptop with Python 3 and `pytest`, this module's [code/](code/README.md) folder

> **Safety check.** No motor is ignited in this session. Motors come out of their package only to be weighed and slid into the rocket for balancing, on a clear table, away from heat, flame and anything that sparks. No starter goes near a motor today. The rules are in [README.md](README.md).

## 1. On the job (3 min)

A solid rocket motor arrives at a test stand with a data sheet that promises a total impulse. The stand measures thrust a few thousand times a second while the motor burns. The engineer does not judge the motor by its peak, or by how long it burned. They add up thrust times time across the whole burn and compare that one number with the data sheet. Today you do the same sum on a motor you can hold in two fingers.

## 2. Concept (12 min)

![The four phases of a flight](diagrams/l1-concept-flight-phases.svg)

**Four phases.** **Boost**: the motor pushes. **Coast**: the motor is out, and the rocket rises on the speed it has. **Peak**, also called apogee: the highest point, where speed is zero. **Descent**: the recovery system is out.

**Three forces.** **Thrust** pushes along the rocket's axis. **Weight** pulls down: mass times 9.81 m/s². **Drag** is the air's push against the motion. Net force divided by mass is acceleration, as in Space 1.

**The motor.** A model rocket motor is a thick paper tube holding a solid propellant, a clay nozzle, a slow-burning delay element that makes smoke and no thrust, and a small ejection charge that pushes the nose cone and parachute out. It is sealed at the factory and used once. You never open or alter one.

**The code.** Take **C6-5**:

- **C** is the total impulse class: more than 5 and up to 10 newton-seconds. **Each letter doubles the one before.** B is 2.5 to 5, A is 1.25 to 2.5.
- **6** is the average thrust in newtons, as printed.
- **5** is the delay in seconds from burnout to the ejection charge.

**Impulse** is the motor's whole push. Read the equation aloud:

**I = F × t**

- **I** is total impulse, in newton-seconds (N s).
- **F** is average thrust, in newtons.
- **t** is burn time, in seconds.

Double the thrust for the same time and the impulse doubles. Double the thrust for half the time and it is unchanged. **Sanity check** with the published Estes C6 data: 4.74 N × 1.86 s = 8.82 N s, inside class C.

Real thrust is not constant. A **thrust curve** plots thrust against time, and **total impulse is the area under that curve**. From Space 1: impulse equals change in momentum, so impulse divided by the rocket's mass is roughly the speed gained.

**Picture it.** Fill a bucket from a garden hose. How far the tap is open is the **thrust**. The seconds you hold it open are the **burn time**. The water in the bucket is the **total impulse**: tap wide open for a short time, or half open for twice as long, and the bucket holds the same. The thrust curve is a record of how far the tap was open at each moment, and the letter in the motor code is the size of the bucket. Where the picture breaks: water in a bucket just sits there, while impulse turns into speed, and how much speed depends on the rocket's mass and on how long gravity pulls back while the bucket fills.

## 3. Bench demo (20 min)

### Read a real thrust curve

![Motor code and thrust curve](diagrams/l1-bench-motor-code.svg)

The files in `code/data/motors/` are published thrust curves for the Estes A8, B6 and C6. Their comment lines say they were made from the certification test data that NAR publishes. Where they came from is in [code/data/motors/SOURCE.md](code/data/motors/SOURCE.md).

1. Open `code/data/motors/Estes_C6.eng` in a text editor. Find the header line: name, diameter 18 mm, length 70 mm, the delays sold, propellant mass 0.0108 kg, total mass 0.0231 kg. Below it, each line is a time in seconds and a thrust in newtons.
2. **Predict** (part 5, Prediction 1) before you go on.
3. Print the curve and the running sums:

```
cd space-2-model-rockets/code
python3 tools/motor_report.py C6-5 --table
```

4. Read down the `impulse_so_far_Ns` column. It ends at **8.82 N s**. Read down `motor_mass_g`: it falls from 23.1 g to 12.3 g as the propellant leaves.
5. Now write the sum yourself. Open `exercises/my_impulse.py`. Between two neighboring points the thrust is a straight line, so each slice is a trapezoid: the average of the two thrusts times the time between them. Add them up. Then:

```
LEARNER=1 python3 -m pytest -q tests/test_learner_exercises.py -k impulse
```

6. Run the report for `A8-3` and `B6-4` and fill in this table:

| Motor | Class range, N s | Impulse from the file, N s | Burn time, s | Average thrust on the label, N | Average thrust from the file, N |
| --- | --- | --- | --- | --- | --- |
| A8-3 | 1.25 to 2.5 | | | 8 | |
| B6-4 | 2.5 to 5 | | | 6 | |
| C6-5 | 5 to 10 | 8.82 | 1.86 | 6 | 4.74 |

   The label number and the file's average will not match. Write the gap down and do not explain it away. **The curve is the measurement. The label is a name.** Your simulator will use the curve.

7. Two numbers that tie back to Space 1. **Specific impulse** is total impulse divided by the weight of propellant burned: 8.82 / (0.0108 × 9.81) = **83 s**. And impulse over mass gives speed: for a rocket that averages 58 g during the burn, 8.82 / 0.058 = **152 m/s**, with no gravity and no drag. Build Session A shows how much of that a real flight keeps.

## 4. Build task (35 min, plus the kit build)

A beginner kit takes from half an hour to an evening to build, and glue needs time. If the kit is not finished when the session time is up, finish it and come back to step 2. Do not rush a glue joint to stay on the clock.

### Step 1: build the kit to its instructions

Follow the kit's instruction sheet exactly, in its order, with the glue it names. Change nothing. **Do not paint it yet**: paint adds mass, and you want the kit's mass as designed first. Keep the instruction sheet and the package. You need the list of recommended motors printed on them.

### Step 2: weigh it and find its center of gravity

![Weigh and balance](diagrams/l1-build-weigh-balance.svg)

1. Pack it as for flight, with no motor: recovery wadding in, parachute folded and in, nose cone on.
2. Weigh it to 0.1 g. Write the number down.
3. Measure the length from the nose tip to the back of the body tube, in millimeters.
4. Wrap the paper strip once around the body tube and mark the overlap. Lay it flat and measure the circumference. **Diameter = circumference / 3.1416.**
5. Balance the rocket across the edge of the ruler. Mark the balance point with a small piece of tape and measure it **from the nose tip**. Lift it off, balance again, measure again. Do it three times. The three should agree within 2 mm. This point is the **center of gravity (CG)**: the point the rocket's weight acts through and the point it turns about in flight.

### Step 3: the motors

1. Read the list of recommended motors off the kit's package or instruction sheet. Use only those.
2. Open one pack of each. Weigh one motor of each type to 0.1 g. Compare with the "motor mass in the file" line from `motor_report.py`. The file for the B6 describes the booster version, so expect your B6-4 to weigh more.
3. **Read the maker's maximum liftoff weight for each motor** off the motor package or the maker's engine chart. The course could not open the maker's chart, so this number comes from you.
4. **Predict** (part 5, Prediction 2). Then slide the heaviest allowed motor into the motor mount the way the instructions show, with **no starter**, and balance the rocket again. Measure the loaded CG three times.
5. Take the motor out and put it back in its package.

### Step 4: record it

1. Type every number into `code/rocketlab/my_rocket.py`, in the Lesson 1 block.
2. Write `build-record/test-cards/s2-kit-data.md` with the same numbers and one row per motor: code, class, impulse from the file, weighed mass, maker's maximum liftoff weight, and **your liftoff mass** (rocket plus that motor).
3. Run:

```
LEARNER=1 python3 -m pytest -q tests/test_learner_exercises.py -k lesson_1
```

### Definition of done

- The kit is built to its instructions, unpainted, and the instruction sheet is kept.
- Mass with no motor is recorded **to 0.1 g**.
- The CG is measured three times with no motor and three times with the heaviest allowed motor, and **each set agrees within 2 mm**.
- For every motor the kit allows, **your liftoff mass is under the maker's maximum liftoff weight**, with both numbers in the table.
- Both Lesson 1 tests pass: **2 passed**.

## 5. Predict and explain (10 min)

**Prediction 1, before step 3 of the bench demo.** From the label alone: what burn time does a B6 have if its total impulse is the top of class B? Use t = I / F. Write it down, then compare with the file.

**Prediction 2, before step 3.4 of the build task.** Where will the CG be with the heaviest motor in? You have the rocket's mass and CG, the motor's mass, and the motor's position: its middle is half a motor length (35 mm) ahead of its back end. The balance point of two masses is

CG = (m1 × x1 + m2 × x2) / (m1 + m2)

with every x measured from the nose tip. Write your number in millimeters before you balance it.

After measuring:

1. How far was the CG prediction off? More than 5 mm means a measurement to repeat: usually the motor's position.
2. Which way did the CG move when the motor went in, and why does that matter for a rocket whose fins are at the back? Lesson 2 answers it. Guess now.
3. The B6 and the C6 have peak thrusts within 2 N of each other in the files (12.1 N and 14.1 N). What is different about them?

Then explain aloud how you would tell two motors apart if you had only their thrust curves and no labels. Use the tutor prompt in [tutor/lesson-1.md](tutor/lesson-1.md).

## 6. Industry note (5 min)

Full-scale solid motors are accepted the way these small ones are certified: by firing samples on a static test stand and comparing measured thrust, burn time and total impulse with the specification. The numbers that go into a flight prediction are the measured ones, and the data sheet is a promise to be checked.

One way it could be better: each file here is one averaged curve. It does not say how much one motor differs from the next. A prediction made from an average should come with a range. In Build Session B you put a number on that yourself by changing the impulse by 10% and watching the altitude move.

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): kit name, mass with no motor, CG with no motor and loaded, and anything that went wrong in the build. One photo: the finished kit balanced on the ruler with the tape measure beside it.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [14 CFR 101.22](https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-101/subpart-C/section-101.22), read through the eCFR API on 2026-12-08 (Class 1 model rocket limits)
- [openrocket/motor-database](https://github.com/openrocket/motor-database), folder `data/thrustcurve.org/Estes Industries` (the three thrust curve files, whose comment lines say they were made from NAR published certification data, and the repository README, which says the data comes from ThrustCurve.org). [ThrustCurve.org](https://www.thrustcurve.org) is where to look up any other motor
- NAR Model Rocket Safety Code, revision of August 2012, read in a reprint (the total impulse ranges for A, B and C motors in its launch site table, and rule 2 on motors). Details in [TO-VERIFY.md](TO-VERIFY.md)
- [NASA Rockets Educator Guide](https://www.nasa.gov/wp-content/uploads/2012/07/rockets-educator-guide-20.pdf) (center of mass found by balancing)

The motor code convention, the description of a motor's parts and the kit's own facts were not read at a maker's page. What is open is in [TO-VERIFY.md](TO-VERIFY.md).
