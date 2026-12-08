# Space 1, Build Session A: a time-step simulator

**Goal:** write a simulator that moves a body forward in small time steps, run a thrown ball and then an orbit through it, and measure how the step size and the stepping method decide whether the orbit's energy stays put or runs away.

**Serves:** the module goal. This is where you learn what calculus does without doing any. The same loop flies the model rocket in Space 2 and the transfer orbit in Lesson 4.

**You need:**

- Laptop with Python 3.9 or newer, `pytest`, and this module's [code/](code/README.md) folder
- Your `my_fall_step` from Lesson 2
- A browser, to look at the pictures the tool writes

> **Safety check.** This session is all at the keyboard. Nothing to drop, swing or power.

**One rule for today.** `orbitlab/integrator.py` holds a finished simulator. **Do not open it until your own steps pass their tests.** The tools will run your code when you add `--mine`.

## 1. On the job (3 min)

A trajectory analyst is handed a simulation that shows a satellite slowly climbing, a few kilometers per orbit, with no thruster firing. Is that physics or is it the code? She does not argue from the plot. She turns off every force except gravity, runs ten orbits, and prints the total energy at the start and the end. Gravity alone cannot change it, so any change is the simulator's own error. **A conserved quantity is a free test of your code.** Every team that runs a simulation it has to trust keeps a check like this.

## 2. Build task (70 min)

![Two ways to take a time step](diagrams/bsa-time-steps.svg)

**The idea.** You know the forces on a body right now, so you know its acceleration right now. Over a short time dt, velocity changes by a times dt and position changes by v times dt. Do that, then ask for the forces again at the new place. Calculus is what this becomes as dt shrinks toward zero. You will not shrink it to zero. You will shrink it until the answer stops changing, and prove that it has.

A **state** is the tuple `(x, y, vx, vy)` in meters and meters per second. An **acceleration function** takes a state and returns `(ax, ay)`. A **step function** takes `(state, accel, dt)` and returns the next state.

**Picture it.** Walk around a lamp post blindfolded, taking instructions only between steps: "turn this much toward the post". Each straight stride is one time step: its length is **v times dt**, and the turn between strides is **a times dt**. A straight stride along a circle always ends a little outside the circle, so with long strides you spiral outward, and that outward creep is the energy your Euler step invents. Where the picture breaks: a walker who opens his eyes can see the post and correct, but plain Euler has no way to notice its own drift, and the better methods do not correct afterward either: they order the turn and the stride so the errors cancel.

### Part 1: two step functions and a thrown ball (20 min)

1. In `orbitlab/my_work.py`, write `my_euler_step`: new position from the **old** velocity, new velocity from the acceleration at the **old** position.
2. Write `my_better_step`. Start with the smallest possible change: update the velocity first, then move with the **new** velocity. This is semi-implicit Euler. (Leapfrog, in the diagram, is the next refinement. Either passes.)
3. Run both on a thrown ball, first with no air, where there is a formula to check against:

```
cd space-1-physics-orbits/code
python3 tools/projectile.py --speed 12 --angle 40
python3 tools/projectile.py --speed 12 --angle 40 --mine
```

   With no air the range formula is v^2 sin(2 times angle) / g, which gives **14.46 m**. Your stepped range at dt = 0.001 s must agree to within 2 cm.

4. Now add air, which no formula handles, using the rough tennis ball figure from Lesson 2:

```
python3 tools/projectile.py --speed 12 --angle 40 --mass 0.058 --cd-area 0.0018 --mine
```

   Write down both ranges in `build-record/space-1/simulator.md`. The simulator just answered a question that has no neat formula. That is why it exists.

### Part 2: an orbit, and the energy test (25 min)

The body starts 400 km above the Earth, at radius 6,778.1 km, moving sideways at 7.669 km/s. The only force is gravity toward the center, with acceleration mu / r^2, where mu = 3.986 x 10^14 m^3/s^2 for the Earth (Lesson 3 explains mu). The energy per kilogram is **v^2 / 2 - mu / r**: kinetic minus a gravity term that grows less negative as you climb. Gravity alone cannot change it.

1. **Predict first** (part 3 of this page): what does plain Euler do to the orbit over 10 orbits at dt = 10 s?
2. Run your two steps:

```
python3 tools/orbit_sim.py --mine --dt 10 --orbits 10 --svg orbit.svg
LEARNER=1 python3 -m pytest tests/test_learner_exercises.py -k session_a
```

3. Open `orbit-my_euler.svg` and `orbit-my_better.svg` in a browser. Copy them to `build-record/space-1/`.
4. Now you may open `orbitlab/integrator.py`. Compare your steps with `euler_step`, `symplectic_euler_step` and `leapfrog_step`.
5. Run the full comparison and copy it into `simulator.md`:

```
python3 tools/orbit_sim.py --table
```

| Method | dt, s | Energy at end of 10 orbits, % | Worst energy error, % | Highest radius, km |
| --- | --- | --- | --- | --- |
| euler | 1 | | | |
| euler | 10 | | | |
| euler | 60 | | | |
| symplectic | 1 | | | |
| symplectic | 10 | | | |
| symplectic | 60 | | | |
| leapfrog | 1 | | | |
| leapfrog | 10 | | | |
| leapfrog | 60 | | | |

"Symplectic" is the name for the family of methods, semi-implicit Euler and leapfrog among them, whose energy error wobbles inside a fixed band and does not pile up orbit after orbit.

### Part 3: how the error shrinks with the step (15 min)

Run one orbit at four step sizes with plain Euler and with semi-implicit Euler:

```
python3 tools/orbit_sim.py --method euler --orbits 1 --dt 0.1
python3 tools/orbit_sim.py --method euler --orbits 1 --dt 1
python3 tools/orbit_sim.py --method euler --orbits 1 --dt 10
python3 tools/orbit_sim.py --method symplectic --orbits 1 --dt 1
python3 tools/orbit_sim.py --method symplectic --orbits 1 --dt 10
python3 tools/orbit_sim.py --method symplectic --orbits 1 --dt 60
```

Write under your table:

1. Euler's energy drift after one orbit at dt = 0.1, 1 and 10 s. By what factor does it shrink when the step shrinks ten times?
2. Semi-implicit Euler's **worst** energy error at dt = 1 and 10 s. By what factor does that shrink?
3. How many steps plain Euler would need for one orbit to match what the better step does at dt = 10 s. Is that practical for a year of orbits?

### Part 4: an ellipse to carry forward (10 min)

Give the body 10% more speed than the circle needs:

```
python3 tools/orbit_sim.py --speed-factor 1.1 --orbits 1 --svg ellipse.svg
```

Record in `simulator.md`: the lowest and highest radius, and the period. Then work out by hand the speed at the highest point, using this fact: at the lowest and highest points, **radius times speed is the same number**. The start is 6,778.1 km at 8.435 km/s.

You cannot yet say why the orbit reaches exactly that height or takes exactly that long. Lesson 3 explains the period and Lesson 4 the height. Keep the three numbers.

### Definition of done

- Your no-air range matches **14.46 m** to within 0.02 m at dt = 0.001 s.
- Both Build Session A learner tests pass: your Euler step gains **about 42% in energy** over 10 orbits at dt = 10 s (the test accepts 41.5% to 43.5%), and **your better step ends within 0.01%** of the starting energy with a period within 0.5% of 5,553.6 s.
- `simulator.md` holds the nine row table, your three answers on how the error shrinks, and the ellipse's lowest radius, highest radius and period.
- Two pictures saved: the Euler spiral and the closed orbit.

## 3. Predict and explain (10 min)

**The prediction.** Before Part 2 step 2, write one of these and a reason: plain Euler at dt = 10 s (a) holds the circle, (b) spirals inward and hits the Earth, (c) spirals outward. Then write a number: your guess for the energy change after 10 orbits, in percent.

After the session:

1. Semi-implicit Euler differs from plain Euler by the order of two lines. Why does using the **new** velocity to move stop the energy from climbing?
2. Your better step ends 10 orbits with almost no energy change, but its radius still wobbles by tens of kilometers at dt = 10 s. Which number would you report to someone who asks "how accurate is it", and why is "energy at the end" a flattering answer?
3. If the energy of a gravity-only run drifts steadily upward, what do you now suspect first?

Then explain one time step aloud, line by line, as if to a student. There is no separate tutor prompt for this session: the Lesson 2 prompt in [tutor/lesson-2.md](tutor/lesson-2.md) covers it.

## 4. Industry note (5 min)

Organizations that fly hardware on the strength of a simulation write down how far that simulation can be trusted. NASA's standard for this is **NASA-STD-7009, Standard for Models and Simulations**. Only its title and status were read for this lesson, so nothing here is quoted from it. The common practice it belongs to has two halves: **verification**, which asks whether the code solves its equations correctly (your energy test and your step size study are verification), and **validation**, which asks whether those equations describe the real thing (your coffee filter drop in Lesson 2 was validation).

One way it could be better: a simulation result is usually reported as a single number. Report it as you did today, with the step size, the method, and what the answer did when the step was halved. A result that has not been shown to survive a smaller step is not yet a result.

## 5. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): Euler's and your better step's energy change over 10 orbits at dt = 10 s, and what broke on the way. One photo or screenshot: the two orbit pictures side by side.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [NASA Technical Standards: NASA-STD-7009, Standard for Models and Simulations](https://standards.nasa.gov/standard/NASA/NASA-STD-7009) (listed there as version B with Change 1, active). Title and status only

The step methods are standard numerical methods. Every number on this page was produced by `code/tools/orbit_sim.py` and `code/tools/projectile.py` and is checked in `code/tests/test_integrator.py`.
