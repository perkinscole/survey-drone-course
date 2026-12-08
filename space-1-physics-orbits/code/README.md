# Space 1 code

Python 3.9 or newer, standard library only. `pytest` runs the tests. One tool, the pass predictor for Build Session B, also needs the `sgp4` package, which that session has you install on purpose:

```
pip install sgp4
```

## How this code was tested. Read this first

What was run on 2026-12-08:

- `python3 -m pytest -q` in this folder, Python 3.13, pytest 9.1.1, no extra packages: **151 passed, 12 skipped**. Ten skips are your exercises (`LEARNER=1` turns them on). Two are pass predictor tests that need `sgp4`.
- The same command in a virtual environment with `sgp4` 2.27 installed from PyPI: **153 passed, 10 skipped**.
- The ten learner tests were run once against a reference solution kept outside this folder, and all passed. They are solvable as written.
- **The pass predictor's geometry was cross-checked against Skyfield 1.55**, a separate and widely used library. For the sample element set, seen from 42.36 N, 71.06 W over three days, azimuth and elevation agreed to better than 0.02 degrees, and all 17 rise, peak and set times agreed to within 1 second. The expected values in `tests/test_passes.py` come from that comparison.
- The constants in `orbitlab/constants.py` are standard published values typed in from memory of the standard figures, then cross-checked against each other: the Sun's mu and the astronomical unit give the length of the year, Mars's distance gives the Mars year, the Earth's mu and radius give surface gravity. `tests/test_constants.py` holds those checks.
- The sample element set in `data/iss_sample.tle` is a real Space Station set from September 2008 that is widely reproduced as a format example. Both of its checksums verify.

What that does not prove:

1. **Nothing was checked against the sky.** No one stood outside and timed a pass while this module was written. Build Session B is that test.
2. **The sunlight test was not cross-checked.** Whether the Station is lit, and the moment it fades into shadow, come from a short Sun position formula and a simple cylinder for the Earth's shadow. The Sun formula gives the right declination at the 2026 solstices and March equinox. Expect the fade time to be good to roughly 10 seconds, not 1.
3. **No current element set was read.** The CelesTrak site could not be reached from the authoring network, so the download address in Lesson 3 is from its documentation as summarized by a search, not from a successful download.
4. **The drag numbers are examples.** A coffee filter mass of 1.5 g and a Cd times A of 0.031 m^2 are plausible round values, not measurements. Yours replace them.

Where the sky, a scale or a stopwatch disagrees with this code, the measurement is right. Fix the code and note it in [../TO-VERIFY.md](../TO-VERIFY.md).

## Run the tests

```
cd space-1-physics-orbits/code
python3 -m pytest -q
LEARNER=1 python3 -m pytest -q tests/test_learner_exercises.py
```

## Files

| File | Use | Session |
| --- | --- | --- |
| `orbitlab/constants.py` | G, g0, mu for the Earth and the Sun, radii, distances, day lengths | all |
| `orbitlab/units.py` | A short unit checker: multiply and divide meters, kilograms and seconds | 1 |
| `orbitlab/kinematics.py` | Constant acceleration, the drop, the pendulum, error budgets, gravity by latitude | 1 |
| `orbitlab/energy.py` | Kinetic and potential energy, work, power, momentum, impulse, the bounce | 2 |
| `orbitlab/drag.py` | Drag force, terminal speed, a fall stepped through time, fitting Cd times A | 2 |
| `orbitlab/integrator.py` | The reference simulator: Euler, semi-implicit Euler, leapfrog, orbit and projectile runs. **Do not open before your own steps pass** | A |
| `orbitlab/gravity.py` | Newton's law of gravitation, g at altitude | 3 |
| `orbitlab/orbits.py` | Circular speed, period, Kepler's third law, orbital energy, vis-viva, ellipse geometry | 3, 4 |
| `orbitlab/transfers.py` | Hohmann transfer, synodic period, departure angle, burn from a parking orbit | 4 |
| `orbitlab/rocket.py` | Rocket equation, mass ratio, propellant fraction, specific impulse, staging | 4 |
| `orbitlab/tle.py` | Two line element set fields by column, checksum, derived period and altitude | 3, B |
| `orbitlab/passes.py` | Julian date, sidereal time, observer position, look angles, Sun position, shadow, pass finder | B |
| `orbitlab/sheet.py` | The training mission sheet and its four planted faults | B |
| `orbitlab/my_work.py` | **Your functions and your numbers.** Every `TODO(learner)` is here | 1 to 4, A |
| `tools/g_drop.py`, `tools/g_pendulum.py` | g and its error budget from a drop or a pendulum | 1 |
| `tools/bounce.py`, `tools/fall.py` | Bounce energy and impulse. A fall with drag, and the drag fitted from a timed fall | 2 |
| `tools/projectile.py`, `tools/orbit_sim.py` | The thrown ball and the orbit. `--mine` runs your steps. `--svg` writes a picture | A, 4 |
| `tools/periods.py`, `tools/read_tle.py` | Speed and period from altitude. A TLE field by field | 3 |
| `tools/transfer.py`, `tools/rocket_eq.py` | Hohmann transfers, launch window numbers, the rocket equation | 4 |
| `tools/mission_sheet.py` | `make` a faulty sheet with a sealed answer, `reveal` it | B |
| `tools/iss_passes.py` | Passes of a satellite over a place, and which you can see | B |
| `data/iss_sample.tle` | The September 2008 Space Station element set used in Lesson 3 and the tests | 3, B |

## Conventions

- **SI units inside every function**: meters, kilograms, seconds, unless the name ends in `_km`, `_min` or similar.
- **r is always from the center** of the body being orbited. Altitude is converted in one place, `orbits.radius_from_altitude`.
- The Earth's radius is the equatorial value, 6,378.137 km, so altitudes are heights above the equator's radius.
- Times in the pass predictor are UTC inside the code and converted only when printed.

## What the pass predictor does and does not do

It asks `sgp4` for the satellite's position at a time, turns the Earth under it using Greenwich sidereal time, places you on the WGS84 ellipsoid, and works out the direction from you to the satellite. It then asks whether the Sun is more than 6 degrees below your horizon and whether the satellite is outside the Earth's shadow.

It ignores polar motion, the bending of light near the horizon, and the fuzzy edge of the Earth's shadow. Those matter at the level of hundredths of a degree and a few seconds. A TLE more than a few days old matters far more, which is why the tool warns you.

It is for satellites you can look up in public data, to know when to look up or to listen. It is not for anything else.
