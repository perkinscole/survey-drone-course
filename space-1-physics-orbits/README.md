# Space 1: Physics from the ground up to orbits

Two weeks. Six sessions of 90 minutes. This is the first module of the space track and needs nothing from any other module. No calculus anywhere: where calculus would appear, you write a small time step in Python.

**The gap this module closes:** you can program anything, and you have not used physics since school. Rockets and satellites are run by a small set of equations. This module teaches you to read each one term by term, to predict a number with it, and to check that number against a measurement or against published data.

## Goal

At the end you can look at the core equations of mechanics and orbital mechanics and say what each term means, predict a result from them and check it, and you have written a small orbit simulator. Concretely, you can:

- Read F = m a, the energy and momentum equations, Newton's law of gravitation, the circular orbit and period equations, vis-viva and the rocket equation aloud: each symbol, its unit, what happens when it doubles.
- Check an equation by its units, and say what a units check cannot catch.
- Measure something, write an error budget for it, and name the term that dominates.
- Step a system through time in code, and prove from a conserved quantity that the code can be trusted.
- Turn an altitude into a speed and a period, and read a two line element set field by field.
- Price an orbit change in delta-v, and turn delta-v into a propellant share.
- Find a unit slip, an altitude used as a radius, a broken Kepler ratio and an inverted mass ratio in someone else's numbers.

## What you build and produce

- **A measured value of g** from a pendulum made of string and a sock of rice, within 2% of 9.81 m/s^2, with an error budget.
- **A bounce and a drag measurement**: the energy a tennis ball keeps, and a coffee filter fall time predicted by your own time step and then measured.
- **A time-step simulator** in Python, written by you, that flies a thrown ball and an orbit, with a table showing how the step size and the method change the energy error.
- **An orbit table**: your computed periods for the Space Station, GPS, geostationary orbit and the Moon against published figures.
- **Transfer and propellant functions** with tests: delta-v and time to geostationary orbit and from the Earth's orbit to Mars's, and the propellant share a delta-v needs.
- **A fault hunt record**: four planted errors found in a mission sheet by recomputing.
- **One observation**: a pass of the International Space Station over your town, predicted with your own code from a current element set and timed against the sky.

## What you need

- A laptop with Python 3.9 or newer. The code is standard library only. `pytest` runs the tests. Build Session B installs the `sgp4` package on purpose.
- A tennis ball, string, a sock and rice, a tape measure, masking tape, paper coffee filters and a kitchen scale: see [parts.md](parts.md). **About $34 if you own none of it, every price an estimate.**
- A phone that records video and shows a clock with seconds.
- A hard floor beside a wall, a place to hang a 1 m pendulum, and for the last session a view of the sky.

**Limits for this module.** Nothing hazardous. Every drop, swing and bounce uses a soft or light object: a tennis ball, a sock of rice, a paper filter. Both feet stay on the floor. Nothing here is a rocket, a motor or a propellant: those start in Space 2, with their own rules.

## Session order

| Session | File | What you do |
| --- | --- | --- |
| 1 | [Lesson 1: Motion and force](lesson-1-motion-force.md) | Position, velocity, acceleration, Newton's three laws, mass against weight, checking an equation by its units. Time a 2 m drop by video, then measure g with a pendulum and write its error budget |
| 2 | [Lesson 2: Energy, work, power and momentum](lesson-2-energy-momentum.md) | Kinetic and potential energy, conservation, power, momentum and impulse. Measure a bounce's energy loss. Write a time step for a fall with drag and test it on coffee filters |
| 3 | [Build Session A](build-session-a.md) | Write a time-step simulator: a thrown ball with drag, then an orbit. Show how plain Euler gains energy, how a better step holds it, and how each error shrinks with the step |
| 4 | [Lesson 3: Gravity and orbits](lesson-3-gravity-orbits.md) | Newton's law of gravitation, an orbit as continuous falling, orbit speed and period, Kepler's three laws, mu. Check four real orbits against published values. Read a two line element set field by field |
| 5 | [Lesson 4: Getting around](lesson-4-getting-around.md) | Orbital energy, vis-viva, delta-v, the Hohmann transfer to geostationary orbit and to Mars, launch windows, the rocket equation, staging. Fly a transfer in your own simulator |
| 6 | [Build Session B](build-session-b.md) | **Fault hunt** on a mission sheet with four planted errors, then predict a visible Space Station pass over your town, go outside and time it |

Each lesson has a tutor prompt in [tutor/](tutor/). Paste it into an AI assistant for the Predict and explain step. The Lesson 2 prompt also covers Build Session A, and the Lesson 4 prompt covers Build Session B.

Every lesson has a **Picture it** block: one physical thing you have handled, mapped part by part onto the equation, with a sentence on where the picture stops being true.

## Where this module sits in the space track

- **Space 1 (this module):** the physics, from a dropped ball to a transfer orbit.
- **Space 2, Model rockets** (`space-2-model-rockets`): takes impulse from Lesson 2, drag from Lesson 2, the time-step simulator from Build Session A and the rocket equation from Lesson 4, and applies them to a rocket you design, fly and measure.
- **Space 3, Radio and satellites** (`space-3-comms-satellites`): takes the element set reader from Lesson 3 and the pass predictor from Build Session B, and uses them to know when a satellite is overhead to be heard.
- **Space 4, Rover** (`space-4-rover`): uses the energy and power accounting from Lesson 2 for its power budget.

## Parts and cost

[parts.md](parts.md) has the table. **Total about $34, all estimates, likely $0 to $15 in practice** because most of it is already in the house. Nothing is ordered online and nothing is specialized.

## Code in this module

| Folder | What | Tests |
| --- | --- | --- |
| [code/orbitlab/](code/README.md) | Units checker, kinematics, energy, drag, a time-step integrator, gravity, orbits and vis-viva, Hohmann transfers, the rocket equation, a TLE field reader, a pass predictor, the fault hunt sheet | `python3 -m pytest -q` in `code/`. **151 pass, 12 skipped** (10 learner exercises, 2 that need `sgp4`). With `sgp4` installed: 153 pass, 10 skipped |
| [code/tools/](code/README.md) | A command line tool for each session: `g_drop.py`, `g_pendulum.py`, `bounce.py`, `fall.py`, `projectile.py`, `orbit_sim.py`, `periods.py`, `read_tle.py`, `transfer.py`, `rocket_eq.py`, `mission_sheet.py`, `iss_passes.py` | Covered by the same run |

Your own work goes in `code/orbitlab/my_work.py`. Its ten tests are skipped until you run them with `LEARNER=1`.

**What was and was not tested** is in [code/README.md](code/README.md). In short: every equation is tested, the pass predictor's angles were cross-checked against a second library, and no part of it was checked against a real observation of the sky. That last check is yours, in Build Session B.

## How this module is graded

No scores. The module is done when all of these are in `build-record/space-1/`, each with its evidence:

1. **g measured.** `g-measurement.md`: g from the drop and from the pendulum, an error budget for each with the dominant term named, and a pendulum value between 9.61 and 10.01 m/s^2.
2. **Energy accounted.** `energy.md`: the energy kept by a bounce, the impulse from the floor, and a four-filter fall time measured within 10% of your simulation's prediction.
3. **Simulator trusted.** `simulator.md`: the nine row table of method against step size, your better step holding energy within 0.01% over 10 orbits, and the two orbit pictures.
4. **Orbits checked.** `orbit-table.md`: four periods against published values, each within 1% or with the reason it is not, the hand-decoded TLE, and today's Station altitude.
5. **Transfers priced.** `transfers.md`: 3.854 km/s and 5.29 hours to geostationary orbit, 5.594 km/s and 259 days to Mars's orbit, the propellant table and the staging comparison. Your simulator's transfer reaching within 0.5% of 42,164 km.
6. **Faults found.** `fault-hunt.md`: four faults, each with the mistake that produces the sheet's number and the check that exposed it, written before the reveal.
7. **Pass observed.** `iss-pass.md`: a prediction from a TLE less than two days old, and an observed time within 30 seconds of it, or the substitute comparison with NASA's published prediction, labeled as such.
8. **All ten learner tests pass** with `LEARNER=1`.

## Why this matters for the work you want

**For the A&P certificate.** The FAA's Aviation Maintenance Technician Handbook, General (the current edition is FAA-H-8083-30B, dated 2023) has a chapter called **Physics for Aviation**, Chapter 5. The FAA's Aviation Mechanic Airman Certification Standards (FAA-S-ACS-1), the document that defines what mechanic applicants are tested on, has a matching General subject, **Subject J, Physics for Aviation**. Both were read on faa.gov on 2026-12-08.

What overlaps with this module:

| In the ACS, Subject J | In the handbook's Chapter 5 | Here |
| --- | --- | --- |
| AM.I.J.K1 Matter and energy | Mass and weight. Potential energy, kinetic energy | Lessons 1 and 2 |
| AM.I.J.K2 Work, power, force, and motion | Force, work, power. Motion | Lessons 1 and 2 |
| AM.I.J.K6 Newton's Law of Motion | First, second and third law. Circular motion | Lessons 1 and 3 |
| AM.I.J.R4 Use of related units of measure | | The units check in Lesson 1, and the unit slip in Build Session B |
| AM.I.J.S8 Calculate horsepower | Power | Lesson 2 gives power in watts and 1 hp = 746 W |

What Subject J also covers and this module does **not**: simple machines and mechanical advantage, heat, pressure, the gas laws, fluid mechanics and Bernoulli's principle, sound, the atmosphere, density and pressure altitude, and the theory of flight. Study those from Chapter 5 itself. This module makes the mechanics third of that chapter easy. It does not replace the chapter.

**For rocket and satellite work.** Three things here are used daily by people who build and operate spacecraft, and each is supported by a public source cited in the lessons:

- **Units on every number.** NASA's own investigation of the Mars Climate Orbiter loss names a unit mismatch in impulse data as the root cause (Lesson 2).
- **A simulation is trusted only as far as it has been checked.** NASA has a standard for it, NASA-STD-7009 (Build Session A).
- **Orbits are public data you can read.** Element sets for the Space Station are published, and you will have read one and predicted a pass from it (Lesson 3, Build Session B).

This module does not qualify you for anything on its own. It makes the language of the work readable.

## Other files

- [parts.md](parts.md): what to buy, with every price marked as an estimate.
- [PHOTOS-NEEDED.md](PHOTOS-NEEDED.md): the photos to take for the build record.
- [TO-VERIFY.md](TO-VERIFY.md): what was read at its source on 2026-12-08 and what is still open, with the lesson step that covers each open item.
- [quiz-area.json](quiz-area.json): the placement questions for this module, for the course site.
