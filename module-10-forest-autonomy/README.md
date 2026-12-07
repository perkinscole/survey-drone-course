# Module 10: Forest autonomy

Two weeks. Six sessions of 90 minutes. Take it after Module 6, when you have survey photos of your own. Everything also runs on the module's sample data if you take it earlier.

**The gap this module closes:** your aircraft flies itself over an open marsh at 60 m, where there is nothing to hit and the GPS has a clear sky. Under trees both of those stop being true. This module teaches how an aircraft senses obstacles, knows where it is without GPS, and plans a path, and it gives you a working detector for reed in your own photos.

## The limit on this module, stated plainly

**You never fly among trees, and you never fly out of your sight.** Flight under a forest canopy is taught here in a simulator written in plain Python, on the bench with props off, on a cart, and in one hover test in an open field in front of one soft panel.

Three reasons:

1. **The law.** 14 CFR 107.31 requires that you can see the aircraft for the whole flight, well enough to know where it is, which way it is going, and whether it endangers anything. Trunks and leaves between you and the aircraft break that within meters. Your Remote ID broadcast module adds the same requirement (see [faa-study/rules-for-this-mission.md](../faa-study/rules-for-this-mission.md)).
2. **The risk.** A 2 kg aircraft with four 10 inch propellers that touches a branch falls or tumbles. Under trees it does that near you, with no room to recover. Published under-canopy flights use small, light aircraft built for it, carrying sensors and computers yours does not have.
3. **Wildlife.** MR-10 keeps the aircraft away from nests and has you leave when any animal reacts. A forest interior in any season is where the animals are, and you cannot walk the edge and look first as you can on a marsh.

ArduPilot's own avoidance features are taught from its documentation and set up on your real autopilot on the bench. No flight simulator binary is downloaded for this module.

## Outcome

At the end you can:

- Say why forests are hard for aircraft, with your own measurements of what a low cost lidar can and cannot see.
- Show in numbers how fast position drifts on inertial sensors alone, and how much one velocity sensor helps.
- Compare a reactive planner and a map based planner on the same forests, and work out the speed at which a given sensor range is no longer enough.
- Set up a rangefinder as a proximity sensor on ArduPilot, and test simple avoidance against one soft obstacle with a written abort action.
- Train a classifier for reed on image tiles and report its precision and recall honestly, split by location.

## What gets built

| Thing | Where it ends up |
| --- | --- |
| A forward facing lidar rangefinder (Benewake TFmini Plus) on wire **W10** to the Pixhawk 6C GPS2 port | On the aircraft for the Lesson 3 test. Removed again for survey flights unless you repeat the Module 5 weight and balance with it fitted |
| A range and error table for that sensor on bark, leaves and a thin stick | `build-record/test-cards/` |
| A drift record from your own autopilot's inertial sensors | `build-record/test-cards/` |
| A forest simulator, two planners and a planner comparison table | `code/forest_sim/`, results in `build-record/test-cards/` |
| Test cards M10-G (cart approach) and M10-A (stop short of the panel) | `build-record/test-cards/` |
| A reed detector for your survey photos, with its scores | `code/detect/`, results in `build-record/mission/` |
| A two page design for an under-canopy survey aircraft | `build-record/mission/under-canopy-design.md` |

W10 is new in this module. Add it to your copy of the wire list and your schematic before you build it.

## Session order

| Session | File | What you do |
| --- | --- | --- |
| 1 | [Lesson 1: Why forests are hard](lesson-1-forest-sensing.md) | Wire the lidar on the bench with test lead T1. Measure its range and error against a tape on bark, leaves and a thin stick |
| 2 | [Lesson 2: Where am I without GPS](lesson-2-no-gps-navigation.md) | Log your own inertial sensors standing still and measure the drift. Fuse a simulated velocity sensor in code and measure the improvement |
| 3 | [Build Session A](build-session-a.md) | The Python forest simulator: two planners, rising tree density, and the speed where sensor range runs out |
| 4 | [Lesson 3: Avoidance on the real autopilot](lesson-3-autopilot-avoidance.md) | Proximity sensor and simple avoidance set up with props off. Cart approach to the panel. Then, if you are legal to fly, the stop test in an open field |
| 5 | [Lesson 4: Finding the plants](lesson-4-plant-detection.md) | Features, a small random forest, a split by location, precision and recall on your own photos |
| 6 | [Build Session B](build-session-b.md) | **Fault hunt** (a planner, a rangefinder setup, a scoring script), then the under-canopy design |

Each lesson has a tutor prompt in [tutor/](tutor/). Paste it into an AI assistant for the Predict and explain step.

## Mission requirements this module serves

| ID | How |
| --- | --- |
| MR-1, MR-12 | Lesson 4: a detector that marks reed in your photos, scored against your Module 6 ground check |
| MR-6 | Lesson 2: what the 5 m position stamp depends on, and how fast it is lost without GPS |
| MR-8 | Lesson 3: the sensor and W10 are weighed and added to the weight and balance sheet |
| MR-9, MR-11 | Every session: the aircraft stays in sight, and nothing flies without the legal gate |
| MR-10 | The README limit above, and the Lesson 3 site rules |

## You need

From earlier modules: the aircraft with W1 to W9 as built, test lead T1 (Module 1), multimeter, smoke stopper, a charged battery, the laptop with Mission Planner or QGroundControl, your SITL setup (Module 4), the Module 5 test card and weight and balance templates, and your survey or rehearsal photos with `annotations.csv` and the ground check (Module 6).

New for this module, listed with prices in [parts.md](parts.md): the lidar rangefinder, one sheet of rigid foam insulation board and four garden canes. **About $72.**

Also:

- Tape measure of 8 m or longer, masking tape, a ruler
- Bench targets you collect: a piece of bark or a log, a leafy branch (evergreen in winter), a straight stick about 10 mm thick, a white wall or sheet of card
- A wagon, garden cart or trolley for the cart approach, or a second person to help carry
- Python 3 with numpy and pytest on the laptop. Pillow for Lesson 4 (`pip install pillow`, already used in Module 6). pymavlink for log export (already used in Module 2)

## Code in this module

One folder, one test run. See [code/README.md](code/README.md).

| Folder | What | Used in |
| --- | --- | --- |
| `code/lidar_bench/` | `range_error.py`: lidar against tape, by surface | Lesson 1 |
| `code/nav/` | Dead reckoning, velocity fusion, log export, a synthetic sample log | Lesson 2 |
| `code/forest_sim/` | Random forests, a reactive planner, a grid A* planner, the comparison and speed limit tools | Build Session A |
| `code/avoid/` | A rehearsal model of the stop test, and a reader for approach logs | Lesson 3 |
| `code/detect/` | Features, a small random forest, synthetic tiles, the photo tiler, scoring by location | Lesson 4 |
| `code/fault_hunt/` | A planner and a scoring script, each with one planted fault | Build Session B |

`python3 -m pytest -q` in `code/` gives 43 passed and 5 skipped. The 5 are yours: three exercises and two fault fixes, run with `LEARNER=1`.

## How it is graded

There are no scores. The module is done when each of these has its evidence in `build-record/`:

1. **Lidar measured.** A table of lidar reading against tape for four surfaces at five distances, and the usable range of each surface written as a number in meters.
2. **Drift measured.** Position drift of your own autopilot's inertial sensors, standing still, at 10 s and 30 s, in meters. The sample log table reproduced, with the velocity sensor cutting the 30 s error by a factor of 5 or more.
3. **Planners compared.** A table of reached, crashed and stuck for both planners at five tree densities, and the highest safe speed for a 6 m sensor from both arithmetic and the simulator, agreeing within 0.5 m/s.
4. **Avoidance set up.** Parameter screenshot, and a cart approach log on which `approach_log.py` prints `RESULT: PASS`.
5. **Stop test.** Card M10-A flown with three stops, each 1.0 m or more from the panel, or marked "waiting on legal gate" with the cart result attached.
6. **Detector scored.** Precision and recall with a split by location, with the counts behind them, on your own photos or on the synthetic set if you have none yet (say which).
7. **Faults found.** Three rows in the fault table, each with the measurement that showed it. `LEARNER=1 python3 -m pytest -q` passes.
8. **Design written.** The under-canopy design, two pages, naming what the aircraft would need and which rules stand in the way.

## Other files

- [parts.md](parts.md): what to buy, and what was checked.
- [PHOTOS-NEEDED.md](PHOTOS-NEEDED.md): the photos to take.
- [TO-VERIFY.md](TO-VERIFY.md): what was read at its source on 2026-12-07, and what was not.
- `quiz-area.json`: the placement quiz entry for this module.
