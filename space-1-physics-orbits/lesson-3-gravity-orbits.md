# Space 1, Lesson 3: Gravity and orbits

**Goal:** read Newton's law of gravitation and the circular orbit equations term by term, predict the periods of real satellites from their altitudes to within 1% of published values, and read a two line element set field by field.

**Serves:** the module goal. The period and altitude you compute here are the inputs to Lesson 4's transfers, and the element set you learn to read is what Space 3 uses to predict when a satellite is overhead.

**You need:**

- Laptop with this module's [code/](code/README.md) folder and an internet connection
- Your `simulator.md` from Build Session A, with the ellipse's lowest radius, highest radius and period
- A calculator, a pencil and a ruler or a strip of paper

> **Safety check.** This session is at the desk. Nothing to drop, swing or power.

## 1. On the job (3 min)

A ground station operator is told a new satellite will fly at 550 km and asked how many times a day it will come round and how long the team has between passes. Nobody has launched it yet, so there is nothing to look up. One equation turns the altitude into a period, and the period into a count of orbits per day. **Altitude fixes speed and period. Nothing else about the satellite matters: not its mass, not its shape.** The operator who knows that answers in a minute, and also spots the mission sheet that claims an orbit physics does not allow.

## 2. Concept (12 min)

**Newton's law of gravitation:** **F = G m1 m2 / r^2**. Read it term by term. **F** is the pull between two bodies, in newtons. **m1** and **m2** are their masses in kg. **r** is the distance between their **centers**, in m. **G** is a fixed constant, 6.674 x 10^-11 N m^2/kg^2, tiny because gravity is weak. Double either mass and the force doubles. **Double the distance and the force is a quarter.** Sanity check: the Earth (5.97 x 10^24 kg) and a 70 kg person 6,378 km from its center gives 686 N, which is 70 kg times 9.8.

G and the Earth's mass always appear together, so they are multiplied once and named **mu**, the gravitational parameter: **3.986 x 10^14 m^3/s^2** for the Earth. Then the acceleration of anything at distance r is **mu / r^2**.

**An orbit is continuous falling.** Throw a ball level and it curves down to the ground. Throw it faster and it lands farther away. Fast enough, and the ground curves away beneath it as fast as it falls.

![An orbit is falling](diagrams/l3-concept-orbit-is-falling.svg)

**Circular orbit speed:** **v = sqrt(mu / r)**. v is in m/s, mu in m^3/s^2, r in m from the center. Units: m^3/s^2 divided by m is m^2/s^2, and its root is m/s. Four times the radius gives half the speed: **higher orbits are slower.** At 400 km altitude, r = 6,778 km and v = 7.67 km/s. The satellite's mass is not in the equation.

**Period:** one lap is 2 pi r, so **T = 2 pi sqrt(r^3 / mu)**. Four times the radius gives eight times the period. At 400 km, T = 92.6 minutes.

**Kepler's three laws** describe every orbit, circular or not:

1. An orbit is an **ellipse** with the central body at one focus. A circle is the special case.
2. The body moves **faster when it is closer**: the line joining it to the central body sweeps equal areas in equal times.
3. **T^2 is proportional to a^3**, where a, the semi-major axis, is half the long width of the ellipse. The period formula above is this law, with a in place of r.

**Low Earth orbit** (LEO) is the region up to about 2,000 km. A **geostationary** orbit is the one height where the period equals one turn of the Earth, so the satellite stays over one spot on the equator.

**Picture it.** Stand on a field and throw a ball level, harder each time. The speed of your throw is **v**. The Earth's surface drops about 5 m in every 8 km of level distance, and a ball falls about 5 m in its first second, so a ball thrown at 8 km/s falls exactly as fast as the ground curves away: that is v = sqrt(mu / r) at the surface, 7.9 km/s. Where the picture breaks: on a real field the air stops the ball long before that, and the picture hides two things an orbit has: "down" keeps turning to point at the Earth's center, and gravity weakens with height.

## 3. Bench demo (20 min)

You check the two equations against published figures for four real orbits.

![Three orbits to scale](diagrams/l3-bench-orbits-to-scale.svg)

### Stage 1: one orbit by hand (7 min)

NASA gives the International Space Station's altitude as **370 to 460 km**. Take 420 km.

1. r = 6,378 km + 420 km. Write it in meters.
2. v = sqrt(mu / r). Write it in km/s.
3. T = 2 pi r / v. Write it in minutes.
4. Orbits per day = 1,440 / T.
5. Check yourself: `python3 tools/periods.py 420`.

### Stage 2: four orbits against published values (13 min)

**Predict first** (part 5). Then run:

```
cd space-1-physics-orbits/code
python3 tools/periods.py 370 460 20200 35786 --moon
python3 tools/periods.py --period-hours 23.9345
```

Fill in `build-record/space-1/orbit-table.md`:

| Orbit | Published | Your computed value | Difference, % |
| --- | --- | --- | --- |
| Space Station, 370 to 460 km | NASA: "about every 90 minutes", 16 orbits in 24 hours | | |
| GPS, 20,200 km | NASA: "circling the Earth every 12 hours" | | |
| Geostationary | one turn of the Earth: 23.9345 hours | altitude: | |
| Moon, 384,400 km from the Earth's center | 27.32 days | | |

Three things to notice and write under the table:

1. **The Station.** NASA's "90 minutes" and "16 orbits" are round figures. Your range for 370 to 460 km is what the physics gives.
2. **Geostationary.** The Earth turns once against the stars in 23 hours 56 minutes, not 24 hours. Solving for that period gives **35,786 km**. A NASA student page rounds the altitude to "about 23,000 miles (37,015 km)". Run `python3 tools/periods.py 37015`: that altitude would take 25.0 hours. A published number is still a number you can check.
3. **The Moon.** Your value is about 0.5% long. The formula assumes the orbiting body's mass is negligible. The Moon is 1/81 of the Earth's mass, and the tool's second line adds it to mu.

## 4. Build task (35 min)

### Step 1: your own period functions (10 min)

In `orbitlab/my_work.py`, write `my_period_minutes(altitude_km)` and `my_altitude_from_mean_motion(rev_per_day)`. The second runs the period formula backward: revolutions per day gives T, and a = (mu T^2 / (4 pi^2))^(1/3).

```
LEARNER=1 python3 -m pytest tests/test_learner_exercises.py -k lesson_3
```

### Step 2: Kepler's third law against your own simulator (5 min)

Take the ellipse from Build Session A. Its semi-major axis is (lowest radius + highest radius) / 2. Put that into T = 2 pi sqrt(a^3 / mu) and compare with the period your simulator measured. With the example numbers, a = 8,580.2 km gives 7,909.6 s.

### Step 3: a two line element set, by hand (12 min)

A **two line element set (TLE)** is the standard public record of an orbit: two lines of 69 characters with every field at fixed columns. The US military's satellite tracking data is published this way, and the CelesTrak site redistributes it.

![TLE fields](diagrams/l3-build-tle-fields.svg)

1. Open `data/iss_sample.tle`. With a ruler or paper strip, find and write down by hand: the catalog number, the epoch year and day, the inclination, the eccentricity (a decimal point is assumed in front) and the mean motion.
2. Turn the epoch day into a calendar date. Day 1.0 is the start of 1 January.
3. Turn the mean motion into a period in minutes, then into a mean altitude with your function.
4. Add up the digits of line 2, not counting the last, with each minus sign counting 1. The last digit of your sum must equal the line's last character. That is the checksum.
5. Check all of it:

```
python3 tools/read_tle.py data/iss_sample.tle
```

### Step 4: today's Space Station (8 min)

1. In a browser, open `https://celestrak.org/NORAD/elements/gp.php?CATNR=25544&FORMAT=TLE`. 25544 is the Station's catalog number. Save the three lines as `iss_today.tle` in `code/data/`.
2. Run `python3 tools/read_tle.py data/iss_today.tle`.
3. Write in `orbit-table.md`: the epoch, the mean motion, the period, the mean altitude, and whether that altitude is inside NASA's 370 to 460 km. Compare with the September 2008 sample, which sat at 353 km.

If the page will not open, search for "CelesTrak ISS TLE" and use the current address CelesTrak gives. The course could not reach that site to confirm the address.

### Definition of done

- Both Lesson 3 learner tests pass: **your periods are within 1% of the published values** for the Station, GPS and geostationary orbits.
- `orbit-table.md` has four rows with a difference in percent, and your three notes.
- The period of your Build Session A ellipse from Kepler's third law is **within 0.1%** of the period your simulator measured.
- Your hand-decoded mean motion, period and checksum for the sample TLE match the tool, and **today's mean altitude of the Station is written down** with its epoch.

## 5. Predict and explain (10 min)

**The predictions.** Before Stage 2, write down:

1. GPS satellites are about 3.9 times as far from the Earth's center as the Station. Is their period 3.9 times as long, less, or more? Give a number.
2. Will the Moon's computed period come out longer or shorter than the real 27.32 days, and why?

After measuring:

1. Gravity at the Station's height is 8.7 m/s^2, 88% of its surface value. Why does the crew float?
2. A satellite's thruster fires forward and it ends up in a higher orbit. Is it now moving faster or slower than before? (Lesson 4 resolves this. Commit to an answer now.)
3. Your TLE altitude is a "mean" altitude good to a few kilometers. Name two reasons it is not exact.

Then explain T = 2 pi sqrt(r^3 / mu) aloud, term by term. Use the tutor prompt in [tutor/lesson-3.md](tutor/lesson-3.md).

## 6. Industry note (5 min)

A TLE is not a raw measurement. It is a set of averaged elements fitted to tracking data, and it is meant to be fed to one particular model, called SGP4, which puts back the effects the averaging removed. Feed the same numbers to a different model and the answer is worse. Operators who need precision, for a docking or a collision warning, use far more accurate orbit data than the public sets.

One way it could be better: a TLE carries no statement of its own accuracy, and its format still shows its age, with a two digit year and a five digit catalog number. You can see both limits in the columns you just read. A record that carried its own uncertainty would let every user decide how far to trust a prediction made from it. Build Session B has you measure that for one pass.

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): your four computed periods with their differences, and today's Station altitude from its TLE. One photo: your hand-decoded TLE fields on paper beside the tool's output.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [NASA: International Space Station reference](https://www.nasa.gov/reference/international-space-station/) (altitude 370 to 460 km, inclination 51.6 degrees)
- [NASA: Space Station facts and figures](https://www.nasa.gov/international-space-station/space-station-facts-and-figures/) ("about every 90 minutes", 16 orbits in 24 hours, five miles per second)
- [NASA: GPS](https://www.nasa.gov/directorates/somd/space-communications-navigation-program/gps/) (at least 24 satellites, six planes, about 20,200 km, every 12 hours)
- [NASA: What is an orbit?](https://www.nasa.gov/learning-resources/for-kids-and-students/what-is-an-orbit/) (an orbiting object is always falling, 17,000 miles per hour at 242 km, and the rounded "23,000 miles (37,015 km)" for geostationary orbit)
- [CelesTrak: NORAD two-line element set format](https://celestrak.org/NORAD/documentation/tle-fmt.php) (the column layout and checksum). Read as a search summary only: see [TO-VERIFY.md](TO-VERIFY.md)

The Moon's distance and period, the sidereal day and the constants G and mu are standard published values, held in `code/orbitlab/constants.py` and cross-checked against each other in `code/tests/test_constants.py`. Every computed number in this lesson is checked in `code/tests/test_orbits.py` and `code/tests/test_tle.py`.
