# Space 2 code

Python 3, standard library only. `pytest` runs the tests. numpy is not used.

## How this code was tested. Read this first

**None of it has been compared with a real flight.** No rocket was built or flown and no motor was handled while this module was written.

What was run on 2026-12-08:

- `python3 -m pytest -q` in this folder: **125 passed, 13 skipped**. The 13 skips are yours. Seven belong to sessions 1 to 6: 4 check the code you write in `exercises/`, 3 check the numbers you type into `rocketlab/my_rocket.py`. Six belong to the capstone: 4 check your capstone exercises, 2 check your trade study and your gate record. `LEARNER=1` turns them on.
- The eight exercise tests were run once against reference solutions in a temporary copy, and passed. The reference solutions are not in this folder.
- Every worked number in the lessons is pinned by a test, so a change to the code that moves a lesson's number fails the run.

What that proves: the arithmetic is what the lessons say it is, and the simulator agrees with hand calculations in simple cases (no drag, constant thrust, steady descent).

What it does not prove:

1. **That a real rocket does what the simulator says.** The simulator is one dimension, straight up. It has no wind, no weathercocking, no rod friction, and one fixed drag coefficient. Build Session A is where you compare it with a flight and fit the drag coefficient.
2. **That the Barrowman equations in `rocketlab/stability.py` match the 1967 thesis.** They were written from standard knowledge and tested against hand arithmetic of the same formulas. Lesson 2's cutout and swing test and Lesson 3's OpenRocket comparison are the independent checks.
3. **That the thrust curves match your motors.** They are published averages. See [data/motors/SOURCE.md](data/motors/SOURCE.md).
4. **That the limits in `rocketlab/design.py` and `rocketlab/stackdesign.py` are right for your field.** They are this course's choices, not standards. The club's range safety officer decides what flies.
5. **That the motor-out model in `rocketlab/motor_out.py` is right.** It is a flat, two-dimensional model: one thrust offset, one fin restoring force from the Barrowman total, a simple damping term. It gives the direction and rough size of a lean. It was checked against the hand formula for the balance angle and against nothing else.
6. **That the staged simulator's separation is realistic.** Stages part instantly, the next motor lights at once unless you pass a lag, and a dropped stage falls with one fixed drag area. The center of pressure for a stack adds a transition term written from standard knowledge and not checked against a source.
7. **That `rocketlab/limits.py` is the law.** It holds the numbers the README quotes from 14 CFR 101.22 and from a reprint of the safety code. Read the rules yourself.
8. **That any example stack in `data/stacks/` could be built.** They are made-up numbers that show what the tools print.

Where a measurement disagrees with this code, the measurement is right. Fix the code or the input and note it in [../TO-VERIFY.md](../TO-VERIFY.md).

## Run the tests

```
cd space-2-model-rockets/code
python3 -m pytest -q
LEARNER=1 python3 -m pytest -q tests/test_learner_exercises.py
LEARNER=1 python3 -m pytest -q tests/test_learner_capstone.py
```

The second command fails until you have written the four exercises and filled in `my_rocket.py`. The third fails until the capstone exercises are written, the trade study exists and all five gates are closed in order. That is the point of them.

## Files

| File | Use | Session |
| --- | --- | --- |
| `rocketlab/motors.py` | Reads a motor code, loads a thrust curve file, total impulse, burn time, average thrust | 1 |
| `rocketlab/atmosphere.py` | Air density from pressure and temperature, and with height | A |
| `rocketlab/stability.py` | Center of gravity from parts, Barrowman center of pressure, margin in calibers, cutout balance point | 2 |
| `rocketlab/sim.py` | The time-step flight simulator, best delay, drag coefficient fit, ideal speed change | A, 3 |
| `rocketlab/recovery.py` | Descent rate, parachute size for a rate, drop test fit, drift | 3 |
| `rocketlab/tracking.py` | Altitude from one or two angle sightings, and its error | A |
| `rocketlab/design.py` | Evaluates a design file against the requirements and lists what fails | 3, 4, B |
| `rocketlab/faults.py` | The answer key for the five review designs. **Do not open before Build Session B** | B |
| `rocketlab/my_rocket.py` | **Your numbers.** Every `TODO(learner)` is here | 1 onward |
| `exercises/my_impulse.py` | **You write:** total impulse from thrust curve points | 1 |
| `exercises/my_barrowman.py` | **You write:** fin force, fin CP, whole rocket CP | 2 |
| `exercises/my_sim.py` | **You write:** the simulator's `fly` function | A |
| `exercises/my_recovery.py` | **You write:** descent rate and parachute diameter | 3 |
| `tools/motor_report.py` | Motor code and thrust curve report | 1 |
| `tools/stability_report.py` | CP, CG and margin from measurements | 2 |
| `tools/simulate.py` | One simulated flight. `--trace` prints the time steps | A, 3, B |
| `tools/fit_cd.py` | Drag coefficient that matches a measured peak altitude | A, B |
| `tools/recovery_report.py` | Descent rate, parachute size, drift, drop test fit | 3 |
| `tools/track_altitude.py` | Altitude from inclinometer angles | A |
| `tools/design_sheet.py` | Prints the design sheet for a design file and every failed check | 3, 4, B |
| `tools/review_key.py` | Prints the Build Session B answer key, after you confirm your slips are written | B |
| `rocketlab/cluster.py` | **Capstone.** Motor layouts, a cluster as one motor, thrust offset and moment with a motor out, ignition odds | C2 |
| `rocketlab/staging.py` | **Capstone.** Stack files, CG and CP for every configuration, the rocket equation per stage, the staged simulator, falling stages | C1, C3 |
| `rocketlab/motor_out.py` | **Capstone.** Balance angle and a flat flight model with one motor out or a side wind | C2 |
| `rocketlab/limits.py` | **Capstone.** Model rocket limits, the launch site table, and a classifier that says which limit a design crosses | C3 |
| `rocketlab/stackdesign.py` | **Capstone.** Evaluates a stack file against CR-1 to CR-9 and lists what fails | C1 to C4 |
| `rocketlab/progression.py` | **Capstone.** The five gates, and your ignition record | C1 to C4 |
| `rocketlab/my_capstone.py` | **Your capstone record.** Every flight, the trade study, the mentor | C1 to C4 |
| `exercises/my_staging.py` | **You write:** rocket equation per stage, and a staged simulator | C1 |
| `exercises/my_ignition.py` | **You write:** all light, exactly one fails, the per-motor chance you need | C2 |
| `exercises/my_cluster.py` | **You write:** summed thrust and impulse, moment, balance angle | C2 |
| `tools/stack_sheet.py` | The capstone design sheet for a stack file and every failed check | C1 to C4 |
| `tools/ignition_odds.py` | Chance that all motors light, and what a clean record supports | C2 |
| `tools/cluster_report.py` | Sums for N motors, the circle a layout needs, and which limit it crosses | C2, C3 |
| `tools/motor_out.py` | One motor out: moment, speed off the rod, tilt | C2 |
| `tools/trade_study.py` | Several stack files side by side | C3 |
| `tools/progression.py` | Which gate you are at | C1 to C4 |
| `data/stacks/` | Seven made-up stack files: a two-stage, a cluster, a pathfinder and four ten motor candidates. **None is a design to build** | C1 to C4 |
| `data/motors/` | Four published thrust curves and where they came from. The D12 is there only to show where the model rocket limit is crossed | 1, C3 |
| `data/example_rocket.json` | A made-up rocket used for every worked example. It is not a kit and not a recommendation | all |
| `data/faulty/design-1.json` to `design-5.json` | The five designs you review in Build Session B | B |

Every tool prints its options with `-h`.

## Units

Design files and tool options use the units you measure in: **grams, millimetres, seconds, metres, m/s**. Inside `rocketlab`, functions whose names end in `_kg`, `_m`, `_n` or `_ms` take or return SI units. Positions along the rocket are always in millimetres from the nose tip.

## Clean up

Running the tests leaves `__pycache__` folders and a `.pytest_cache` folder inside `code/`. They are safe to delete.
