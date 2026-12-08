# Space 1, Lesson 4: Getting around

**Goal:** read the vis-viva equation and the rocket equation term by term, compute the speed changes and travel time for a transfer to geostationary orbit and from Earth's orbit to Mars's, and say what share of a vehicle must be propellant to pay for a given speed change.

**Serves:** the module goal, and the bridge to Space 2. Exhaust velocity, mass ratio and specific impulse are the numbers you will read off a model rocket motor's data sheet there.

**You need:**

- Laptop with this module's [code/](code/README.md) folder
- Your simulator from Build Session A and your `simulator.md`
- A calculator and a pencil

> **Safety check.** This session is at the desk. Nothing to drop, swing or power.

## 1. On the job (3 min)

A mission planner is asked whether a satellite's small thruster can raise it from its drop-off orbit to its working orbit with the propellant it carries. Nobody asks how far it has to go. Distance is free in orbit: you coast. What costs propellant is **changing speed**. The planner totals the speed changes the trip needs, called **delta-v**, and compares that with the delta-v the tank can deliver. Every mission is budgeted this way. Delta-v is the currency, and the rocket equation is the exchange rate into kilograms.

## 2. Concept (12 min)

**Orbital energy.** For each kilogram in orbit, energy = v^2 / 2 - mu / r. It stays the same all the way round, and it depends only on the orbit's size: **energy per kg = -mu / (2 a)**, where a is the semi-major axis. A bigger orbit has more energy (less negative).

Put those two together and you get the **vis-viva equation**: **v = sqrt(mu (2/r - 1/a))**. It gives the speed at any distance r on an orbit of size a. On a circle r = a and it becomes sqrt(mu / r) again.

**Delta-v** is a change in speed, in m/s. Burn forward and a grows: the far side of your orbit rises.

**The Hohmann transfer** moves between two circular orbits with two burns. Burn 1 puts you on an ellipse that just touches the higher orbit. You coast half an ellipse. Burn 2, at the top, makes the orbit circular there.

![Hohmann transfer](diagrams/l4-concept-hohmann.svg)

**The rocket equation** (Tsiolkovsky): **dv = ve ln(m0 / mf)**. Read it term by term.

- **dv** is the speed change the burn delivers, in m/s.
- **ve** is the exhaust velocity: how fast the engine throws gas backward, in m/s. Double it and dv doubles.
- **m0** is the mass when the burn starts, propellant included. **mf** is the mass when it ends. Their ratio, **m0 / mf, is the mass ratio**. It is a pure number, always above 1.
- **ln** is the natural logarithm. It grows slowly: a ratio of 2.72 gives 1, a ratio of 7.39 gives 2, a ratio of 20.1 gives 3. To double dv you must **square** the mass ratio.

Sanity check: ve = 3,000 m/s and a vehicle that is half propellant (ratio 2) gives 3,000 times 0.693 = 2,079 m/s.

**Specific impulse** (Isp) is exhaust velocity quoted in seconds: **ve = Isp times 9.80665 m/s^2**. An Isp of 300 s is 2,942 m/s.

**Why staging exists.** Turned around, the propellant share of the starting mass is 1 - e^(-dv / ve). For dv equal to 2.5 times ve it is 92%, leaving 8% for tanks, engines and payload together. Dropping empty tanks part way means later burns do not have to push them.

**Picture it.** Stand on a skateboard holding a pile of heavy balls and throw them backward one at a time. The speed of each throw is **ve**. You, the board and the balls still in your arms are the mass being pushed, which starts at **m0** and ends at **mf**. The first throws have to move every ball you have not thrown yet, so they change your speed least, and that is why speed grows only as the logarithm of m0 / mf. Where the picture breaks: a skater throws separate lumps and the wheels drag, while a rocket throws a continuous stream with nothing to push against or rub on, and the exact logarithm belongs to the continuous stream.

## 3. Bench demo (20 min)

You test vis-viva and the Hohmann numbers against the simulator you wrote.

![Vis-viva on an ellipse](diagrams/l4-bench-vis-viva.svg)

### Stage 1: explain your Build Session A ellipse (8 min)

In Build Session A you started at r = 6,778.1 km with 8.435 km/s and watched the orbit climb to a height you could not explain.

1. Turn vis-viva around: 1/a = 2/r - v^2/mu. Compute a, in km. Work in meters and m/s, then convert.
2. The highest radius is 2a minus the lowest radius. Compute it.
3. Compare with the highest radius in your `simulator.md`. With the example numbers both give about 10,382 km.

### Stage 2: fly a Hohmann transfer (12 min)

1. **Predict first** (part 5). Then, by hand, for 400 km to geostationary:
   - r1 = 6,778.1 km, r2 = 42,164 km, a = (r1 + r2) / 2
   - speed on the circle at r1: sqrt(mu / r1)
   - speed on the ellipse at r1: vis-viva with r = r1
   - burn 1 is the difference
2. Check with `python3 tools/transfer.py --from-alt 400 --to-alt 35786`.
3. Divide the speed after burn 1 by the circular speed. That ratio, about **1.3126**, is the speed factor. Fly it:

```
cd space-1-physics-orbits/code
python3 tools/orbit_sim.py --speed-factor 1.3126 --orbits 1.05 --dt 10 --svg transfer.svg
```

4. Read off the highest radius and the period. The coast time of the transfer is half the period.
5. Add `--mine` and run it again with your own step function.

| Quantity | From the equations | From the simulator |
| --- | --- | --- |
| Highest radius, km | 42,164 | |
| Coast time, hours | | |
| Speed at the top, km/s (radius times speed is the same at both ends) | | |

## 4. Build task (35 min)

### Step 1: your Hohmann function (12 min)

In `orbitlab/my_work.py`, write `my_hohmann(mu, r1, r2)`. Return burn 1, burn 2 and the coast time. The coast time is half the period of the transfer ellipse: pi sqrt(a^3 / mu).

```
LEARNER=1 python3 -m pytest tests/test_learner_exercises.py -k hohmann
```

The test runs two cases. The second swaps the Earth for the Sun: mu of the Sun, r1 the Earth's distance from the Sun (one astronomical unit, 1.496 x 10^11 m), r2 Mars's distance (1.524 times that). Both orbits are treated as circles in one plane.

```
python3 tools/transfer.py --from-alt 400 --to-alt 35786 --mars
```

Record in `build-record/space-1/transfers.md`:

| Case | Burn 1, km/s | Burn 2, km/s | Total, km/s | Coast time |
| --- | --- | --- | --- | --- |
| 400 km to geostationary | | | | hours |
| Earth's orbit to Mars's orbit | | | | days |

### Step 2: launch windows (5 min)

The Mars coast takes about 259 days, and Mars moves along its own orbit the whole time. You must leave when Mars is the right angle **ahead** of the Earth, so that it arrives at the meeting point when you do. The tool prints that angle, about 44 degrees. The Earth laps Mars, so the same line-up returns only every **780 days**: about 26 months. That gap is the **launch window** spacing. NASA's own figures agree: Mars missions planned "every 26 months", and a trip of "seven to ten months".

Write both numbers in `transfers.md`, with one sentence on why a missed window costs two years.

One caution on the Mars numbers: they are speed changes **relative to the Sun**, far from both planets. The burn a spacecraft actually makes from a 400 km Earth orbit is a different number, 3.57 km/s on the tool's last line, because it is made deep in the Earth's gravity. Getting from the Earth's surface to orbit, and landing on Mars, are separate costs this module does not compute.

### Step 3: delta-v into propellant (12 min)

![The rocket equation as a curve](diagrams/l4-build-rocket-equation.svg)

Write `my_propellant_fraction(dv, ve)` and run:

```
LEARNER=1 python3 -m pytest tests/test_learner_exercises.py -k propellant
python3 tools/rocket_eq.py --table
python3 tools/rocket_eq.py --dv 3854 --ve 3000 --empty-mass 1500
```

The examples use ve = 3,000 m/s, a round figure in the range of chemical rocket engines, not a quoted engine. Add to `transfers.md`:

| Job | dv, m/s | ve, m/s | Mass ratio | Propellant share of starting mass |
| --- | --- | --- | --- | --- |
| 400 km to geostationary | 3,854 | 3,000 | | |
| The same, with a better engine | 3,854 | 4,400 | | |
| A speed change equal to low orbit speed | 7,669 | 3,000 | | |

The last row is not a launch: a real climb to orbit also fights gravity and air on the way up and needs more. It shows the scale of the problem with one stage.

### Step 4: staging (6 min)

Two designs, each with 90,000 kg of propellant at ve = 3,000 m/s, tanks and engines weighing one tenth of the propellant they hold, and a 1,000 kg payload:

- **One stage:** 90,000 kg propellant, 9,000 kg dry.
- **Two stages:** 75,000 kg and 7,500 kg dry below, 15,000 kg and 1,500 kg dry above.

By hand, compute the dv of each burn from dv = ve ln(m0 / mf) and add them. For the two stage design the first burn pushes everything, then the empty first stage is dropped. Check against `staged_delta_v` in `orbitlab/rocket.py`.

### Definition of done

- The two Lesson 4 learner tests pass. Your numbers: **3.854 km/s and 5.29 hours** to geostationary, **5.594 km/s and 259 days** between the Earth's and Mars's orbits.
- Your simulator, started at speed factor 1.3126, reaches a highest radius **within 0.5% of 42,164 km**.
- `transfers.md` holds both tables, the 44 degree lead angle and the 780 day window spacing.
- Your hand staging sums: **about 6,908 m/s for one stage and 9,997 m/s for two**, from the same propellant.

## 5. Predict and explain (10 min)

**The prediction.** Before Stage 2, answer the question left open in Lesson 3: a Hohmann transfer upward has two burns, both forward. After both, is the satellite moving faster or slower than when it started? Write your answer and a number for the final speed.

After the work:

1. You sped up twice and ended up slower. Where did the speed go? Use the energy equation.
2. To double the delta-v of a stage, what must happen to its mass ratio? What does that do to the propellant share if the ratio was already 4?
3. The two stage design gave about 3,000 m/s more from the same propellant. What exactly did the second burn not have to push?

Then explain dv = ve ln(m0 / mf) aloud, term by term. Use the tutor prompt in [tutor/lesson-4.md](tutor/lesson-4.md).

## 6. Industry note (5 min)

A spacecraft program keeps a **delta-v budget**: a table with one line for each maneuver the mission needs, from orbit raising through years of station keeping to disposal at the end of life, plus a margin. The total, through the rocket equation, sets the propellant load, and the propellant load sets the tank size and much of the launch mass. The table is reviewed like a cost budget, because that is what it is.

One way it could be better: budgets often carry one margin on the bottom line. A margin on each line, sized by how well that maneuver is understood, shows where the uncertainty actually is. A well-rehearsed transfer burn and a first-of-its-kind landing do not deserve the same percentage.

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): your two transfer totals and times, and the highest radius your simulator reached. One photo or screenshot: `transfer.svg` open beside your hand calculation of burn 1.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [NASA: How long does it take to get to the Moon, Mars, Jupiter? We asked a NASA expert](https://www.nasa.gov/directorates/smd/how-long-does-it-take-to-get-to-the-moon-mars-jupiter-we-asked-a-nasa-expert-episode-51/) ("To get to Mars takes seven to ten months")
- [NASA Technical Reports Server: Report on the Loss of the Mars Polar Lander and Deep Space 2 Missions, record 20000061966](https://ntrs.nasa.gov/citations/20000061966) (its summary describes plans "to send spacecraft to Mars every 26 months")
- [NASA: What is an orbit?](https://www.nasa.gov/learning-resources/for-kids-and-students/what-is-an-orbit/) (satellites bound for geostationary orbit first enter an elliptical orbit, then fire at the high point to make it round)

The vis-viva, Hohmann and rocket equations are standard. Every worked number is checked in `code/tests/test_orbits.py`. The Sun's mu, the astronomical unit and Mars's distance are standard published values, cross-checked in `code/tests/test_constants.py` by recovering the length of the Earth's and Mars's years from them.
