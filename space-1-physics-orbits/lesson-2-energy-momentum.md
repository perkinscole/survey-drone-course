# Space 1, Lesson 2: Energy, work, power and momentum

**Goal:** use energy accounting to predict a speed without following the motion, measure how much energy a bounce throws away, and write the time step that predicts a fall when air drag makes the accounting incomplete.

**Serves:** the module goal. Energy is how Lesson 4 prices an orbit change. **Impulse**, met here as the kick a floor gives a ball, is the quantity printed on every model rocket motor in Space 2. The time step you write today is the engine of the simulator in Build Session A.

**You need:**

- The tennis ball, tape measure, masking tape and phone from Lesson 1
- A hard floor beside a wall
- 8 basket-style paper coffee filters (the flat-bottomed, fluted kind)
- A kitchen scale that reads to 1 g
- Laptop with this module's [code/](code/README.md) folder

> **Safety check.** Soft, light objects only: a tennis ball and paper coffee filters. Both feet on the floor. Clear the floor where the ball will bounce.

## 1. On the job (3 min)

A recovery engineer needs the speed at which a 12 kg capsule mock-up hits the water after a 3 m drop test. She does not integrate anything. She writes "energy of height in, energy of motion out", gets 7.7 m/s in one line, and spends her time on the part the one-liner leaves out: how much the air took. **Energy accounting gives you the answer at the end without the story in the middle.** Knowing when the accounting is complete, and when something like drag is quietly taking a share, is the skill.

## 2. Concept (12 min)

**Work** is force times the distance moved along the force, in joules (J). 1 J = 1 N times 1 m. **Energy** is stored work, also in joules.

**Potential energy** near the ground is **PE = m g h**: mass (kg) times g (m/s^2) times height (m). Double the height and it doubles.

**Kinetic energy** is **KE = (1/2) m v^2**. Read it term by term. **m** is mass in kg. **v** is speed in m/s, squared. The result is in joules: kg times (m/s)^2 is kg m^2/s^2, which is N times m. Double the mass and the energy doubles. **Double the speed and the energy is four times as large.** Sanity check: a 0.058 kg tennis ball at 4.43 m/s carries 0.57 J.

![Energy exchange](diagrams/l2-concept-energy-exchange.svg)

**Conservation.** Energy is not created or destroyed. It changes form. For a fall with no air, m g h at the top becomes (1/2) m v^2 at the bottom, so **v = sqrt(2 g h)**. The mass cancels. From 1.00 m that is 4.43 m/s, and you never needed the fall time. When the numbers do not balance, the missing energy went somewhere: heat, sound, air.

**Power** is energy per second, in watts (W). 1 W = 1 J/s. One horsepower is 746 W.

**Momentum** is **p = m v**, in kg m/s. Unlike energy it has a direction, so a ball going down at 4 m/s and the same ball coming up at 4 m/s have opposite momentum. With no outside force, total momentum stays the same. That one fact is how a rocket works (Lesson 4).

**Impulse** is force times the time it acts: **J = F t**, in newton seconds (N s). **Impulse equals the change in momentum.** A large force for a short time and a small force for a long time give the same change if F times t is the same. A model rocket motor's label is its total impulse.

**When accounting is not enough.** Air drag takes energy at a rate that depends on speed, which changes all the way down. Then you follow the motion in small time steps: force now, acceleration now, a small change in speed, a small change in position, repeat.

**Picture it.** A child on a playground swing. The height of the seat at the end of each swing is **m g h**. The speed through the bottom is **(1/2) m v^2**. The same energy goes back and forth between the two: highest and stopped at the ends, lowest and fastest in the middle, which is why v = sqrt(2 g h) needs only the height. Where the picture breaks: a real swing loses a little to air and the chains on every pass and dies away unless someone pushes, while the equation with no loss term says it would swing for ever.

## 3. Bench demo (20 min)

![Bounce setup](diagrams/l2-bench-bounce.svg)

### Stage 1: predict with energy (5 min)

1. Weigh the tennis ball. Write the mass in kg.
2. Tape the tape measure up a wall with zero at the floor. Mark 1.00 m.
3. Before dropping anything, write down: the speed at the floor from 1.00 m, the ball's kinetic energy there, and your guess for how high it bounces.

### Stage 2: the bounce (15 min)

1. Prop the phone about 2 m back, level with where you expect the bounce to top out.
2. Hold the ball with its **bottom** at 1.00 m. Start recording. Let go. Do it five times.
3. Step through each clip to the frame where the ball is highest after the first bounce. Read the height of its bottom on the tape.
4. Take the middle of your five heights and run:

```
cd space-1-physics-orbits/code
python3 tools/bounce.py --drop 1.00 --bounce 0.55 --mass 0.058
```

Use your own bounce height and mass. Record in `build-record/space-1/energy.md`:

| Quantity | Predicted | Measured or computed |
| --- | --- | --- |
| Speed into the floor, m/s | | |
| Energy kept by the bounce, % | | |
| Speed out of the floor, m/s | | |
| Impulse from the floor, N s | | |
| Energy lost, J | | |

5. The contact lasts a few thousandths of a second. Take 0.005 s as a round figure and work out the average force from F = J / t. Compare it with the ball's weight.
6. Predict the height of the **second** bounce from your energy-kept figure. Check it on one of your clips.

## 4. Build task (35 min)

A coffee filter is the opposite of a tennis ball: so light for its area that air decides everything. Energy accounting alone cannot give its fall time. A time step can.

![Stepping a fall with drag](diagrams/l2-build-filter-fall.svg)

The drag force is **F = (1/2) rho v^2 Cd A**: air density rho (about 1.2 kg/m^3), speed squared, a drag coefficient Cd for the shape (a pure number), and frontal area A in m^2. Double the speed and the drag is four times as large. Cd and A always appear together, so the code treats Cd times A as one number.

### Step 1: write the step (10 min)

In `orbitlab/my_work.py`, write `my_fall_step`. One step is three lines: acceleration from the forces now, new speed, new position.

```
LEARNER=1 python3 -m pytest tests/test_learner_exercises.py -k lesson_2
```

Two tests: your step must settle at the terminal speed sqrt(g / k), and it must take the same time over 2 m as the library's version to within 1%.

### Step 2: one filter gives you the drag (10 min)

1. Weigh all 8 filters together and divide by 8. Write the mass of one in kg.
2. Hold one filter flat, open side up, bottom at your 2.00 m mark from Lesson 1. Film it at normal speed. Let go. Do it three times. Reject any drop where it slides sideways or tumbles.
3. Count frames from release to the floor and divide by your true frame rate from Lesson 1.
4. Fit the drag that matches your middle time:

```
python3 tools/fall.py --mass 0.0015 --height 2.0 --fit-time 2.30
```

Write down the Cd times A it prints, and the terminal speed.

### Step 3: predict four filters, then measure (10 min)

1. Nest four filters. Same shape and area, four times the mass.
2. **Predict before you run anything:** terminal speed goes as the square root of mass, so the stack's terminal speed is twice one filter's. Is its fall time over 2 m exactly half? Write yes or no and why.
3. Run the simulation with four times the mass and **your** Cd times A:

```
python3 tools/fall.py --mass 0.0060 --height 2.0 --cd-area 0.0307
```

4. Write down the predicted time at the smallest time step. Then drop the stack three times and measure.

### Step 4: what the time step size does (5 min)

Look at the three lines the tool prints for dt = 0.1, 0.01 and 0.001 s. Add to `energy.md`:

| Stack | Mass, kg | Predicted time, s | Measured time, s | Difference, % |
| --- | --- | --- | --- | --- |
| 1 filter (used for the fit) | | | | 0 by construction |
| 4 filters | | | | |

and one line: how much the predicted time moved between dt = 0.01 and dt = 0.001.

### Definition of done

- Your measured **energy kept by the bounce** is written as a percentage, with the predicted and measured second bounce height.
- The two Lesson 2 learner tests pass.
- **Your measured fall time for four filters is within 10% of the time your simulation predicted** from the one-filter fit. If it is not, the first thing to check is whether the stack fell flat.
- The predicted time changes by **less than 1%** between dt = 0.01 s and dt = 0.001 s, and you have written what that tells you about which step is small enough.

## 5. Predict and explain (10 min)

**The predictions.** Before Stage 2: impact speed and bounce height. Before Step 3: whether four filters fall in exactly half the time.

After measuring:

1. The bounce lost a share of the ball's energy. Momentum is "conserved". So where did the ball's downward momentum go when it reversed?
2. With the example numbers, one filter takes 2.30 s and four take 1.24 s: a ratio of 1.85, not 2. What happens in the first few tenths of a second that explains the gap?
3. Run `python3 tools/fall.py --mass 0.058 --height 2.0 --cd-area 0.0018` (a tennis ball, with a rough Cd times A). How much did air change your Lesson 1 drop time? Was it fair to ignore?

Then explain KE = (1/2) m v^2 and J = F t aloud, term by term. Use the tutor prompt in [tutor/lesson-2.md](tutor/lesson-2.md).

## 6. Industry note (5 min)

Impulse is where one of spaceflight's best known losses began. NASA's Mars Climate Orbiter was lost at Mars in 1999. The mishap investigation board's report gives the root cause as a ground software file that supplied thruster impulse in pound-force seconds where the navigation software expected newton seconds. The two differ by a factor of 4.45. Each number looked reasonable on its own.

One way it could be better: a bare number in a file has no unit, so the unit lives in a document that someone has to read. Carrying the unit with the value, in the file format or the variable's type, lets the software refuse the wrong one. `orbitlab/units.py` is a very small version of that idea. You will hunt this exact fault in Build Session B.

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): energy kept by the bounce, your fitted Cd times A, and predicted against measured time for four filters. One photo: the tape on the wall with the ball or the filter stack held at the mark.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [FAA: Aviation Maintenance Technician Handbook, General (FAA-H-8083-30B)](https://www.faa.gov/regulations_policies/handbooks_manuals/aviation/amtg_handbook.pdf), Chapter 5: potential energy, kinetic energy, force, work, power and torque are section headings there
- [NASA: Mars Climate Orbiter Mishap Investigation Board, Phase I Report](https://llis.nasa.gov/llis_lib/pdf/1009464main1_0641-mr.pdf), 10 November 1999 (the units finding). Read as a search summary only: see [TO-VERIFY.md](TO-VERIFY.md)

The equations are standard physics. Every worked number is checked in `code/tests/test_energy_drag.py`. The filter mass of 1.5 g and Cd times A of 0.031 m^2 are example values, not measurements: yours replace them.
