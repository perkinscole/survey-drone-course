# Module 10, Build Session A: the forest simulator

**Goal:** fly two planners through random forests of rising tree density in a simulator you can read end to end, measure how each one fails, and find the speed at which a given sensor range and braking distance stop being enough.

**Serves:** MR-9 and MR-10. This session is where under-canopy flight happens in this course: on the laptop. The reasons are in the [module README](README.md).

**You need:**

- Laptop with Python 3, numpy and pytest
- `code/forest_sim/` and `code/learner_exercises.py`
- Your usable range on bark from Lesson 1
- Paper for the predictions

Laptop only. No battery is connected and nothing flies, so there is no safety check block.

## 1. On the job (3 min)

A research group wants to fly between trees at 5 m/s with a sensor that sees 6 m. Their planner looks fine at walking pace. Before any hardware is risked, one engineer spends an afternoon with a simulator much like this one and finds that above 4 m/s the aircraft cannot stop inside what it can see. The group buys a longer range sensor. The afternoon cost nothing. The crash would have cost the aircraft.

## 2. Build task (70 min)

![The model forest, the sensor circle and two kinds of path](diagrams/bsa-forest-sim.svg)

**What the model is.** A plot 30 m wide and 60 m long. Tree trunks are circles scattered at random, 0.08 m to 0.30 m in radius. Density is in **stems per hectare**, the foresters' unit: one hectare is 10,000 square meters, so 400 stems per hectare is one tree per 25 square meters, about 5 m apart. The aircraft is a circle of radius 0.40 m (yours, prop tip to prop tip, rounded up). It has a top speed and a limit on acceleration, so turning and stopping both take distance. A flight **crashes** if the circle touches a trunk, **reaches** if it gets within 1 m of the goal, and is **stuck** if it sits still for 5 seconds.

**What the model is not.** It has no wind, no branches, no height, and a perfect sensor. Real results will be worse. Treat every number here as the best case.

**The two planners** (read `forest_sim/planners.py`, about 150 lines):

- `ReactivePlanner` knows only what its sensor sees now. Each step it probes bearings to either side of the goal direction and takes the first one that is clear for its lookahead distance. It follows the idea of ArduPilot's BendyRuler. It is not ArduPilot's code.
- `GridAStar` is handed the whole map before takeoff. It lays a 0.25 m grid, blocks every cell too close to a trunk, and searches for the shortest path. **A\*** is a search that expands the most promising cell first. ArduPilot's Dijkstra planner is the same family, and its documentation says it plans around fences and stay-out zones, not around objects seen by a sensor.

### Part 1: run it and read it (12 min)

1. Run the tests, then the comparison:

```
cd module-10-forest-autonomy/code
python3 -m pytest tests/test_forest_sim.py -q
python3 -m forest_sim.compare
```

It takes about half a minute. Each row is one planner at one density over 20 random forests.

2. Open `forest_sim/sim.py` and find where the acceleration limit is applied. Open `forest_sim/forest.py` and find `sensed_trunks`. Say aloud what "perfect sensor" means in that function.
3. In a Python prompt, fly one forest and look at the track:

```
from forest_sim.forest import make_forest
from forest_sim.planners import ReactivePlanner
from forest_sim.sim import fly
r = fly(make_forest(1000, 3), ReactivePlanner())
print(r.success, r.stuck, r.time_s, r.path_length_m, r.closest_approach_m)
```

If you have matplotlib, plot `r.track` over the trunks. If not, print every 40th row of `r.track`.

### Part 2: density (18 min)

1. **Predict** (part 3, questions 1 and 2) before you run anything more.
2. Run the comparison at 100, 300, 600, 1000 and 1500 stems per hectare and save it:

```
python3 -m forest_sim.compare --csv density.csv
```

3. For each planner, find the density at which it first fails to reach the goal in 2 or more of 20 forests. Write both numbers.
4. Look at **how** each fails. The reactive planner's failures are in the "stuck" column, not "crashed". Fly one of its stuck forests by hand in the Python prompt and print the last 10 track points. It has flown into a pocket with no clear bearing and stopped. Real BendyRuler has the same weakness in a dead end, which is why ArduPilot offers `OA_TYPE` 3, Dijkstra with BendyRuler.
5. A* fails differently. When it prints "stuck" there was no path at all at that margin. Run 1500 again with a smaller margin and see how many forests open up:

```
python3 -m forest_sim.compare --densities 1500 --margin 0.2
```

6. Compare mean path length for the two planners where both reach the goal. Write one sentence on what knowing the map in advance is worth, and one on what it costs to get that map under a canopy.

### Part 3: speed against sensor range (25 min)

![Reaction distance, braking distance and margin inside the sensor range](diagrams/bsa-stopping-distance.svg)

To stop short of something, three distances must fit inside what the sensor can see:

```
speed x delay  +  speed x speed / (2 x deceleration)  +  margin   <=   sensor range
```

**Delay** is the time from the obstacle being visible to the brakes being on: sensing, computing, and the aircraft tilting back.

1. On paper: sensor range 6 m (the `RNGFND1_MAX` you set), margin 2 m, deceleration 2.5 m/s/s, delay 0.3 s. Work out the distance used at 2, 3, 4 and 5 m/s. Mark the first speed that does not fit. **Your survey speed is 5 m/s.**
2. Finish `max_safe_speed_m_s` in `learner_exercises.py`. It is the same formula solved for speed. Run:

```
LEARNER=1 python3 -m pytest tests/test_learner_exercises.py -k speed -v
```

3. Now the experiment:

```
python3 -m forest_sim.speed_limit --range 6 --margin 2 --decel 2.5 --latency 0.3
```

The first table drives straight at a wall. The second flies the reactive planner through 20 forests at each speed. Compare the wall table with your paper numbers and with your function.

4. Repeat with **your own** usable range on bark from Lesson 1 in place of 6, and again with 12:

```
python3 -m forest_sim.speed_limit --range YOUR_RANGE --margin 2
python3 -m forest_sim.speed_limit --range 12 --margin 2
```

5. Look at the forest table for range 12. Crashes still rise with speed. Stopping is not the only thing that takes distance: so does steering around a trunk. Halve the delay and see which helps more, range or delay:

```
python3 -m forest_sim.speed_limit --range 12 --margin 2 --latency 0.15
```

6. Write the result as one line a pilot could use: "With a sensor that sees X m on bark, this aircraft may not exceed Y m/s near obstacles."

### Part 4: record it (15 min)

1. Put `density.csv`, the three speed tables and your one line rule in `build-record/test-cards/m10-forest-sim/`.
2. Add a short `README.md` there: the commands you ran, the commit of the course repository, and the model's limits in your own words. A table without its assumptions will be misread, most likely by you in six months.
3. Change **one** thing in the model that you think matters and re-run the density table: a narrower field of view (`--fov 90`), thinner trunks (`--trunk-radius 0.01 0.05`), or a delay (`--latency 0.3`). Write what changed and whether it moved the result the way you expected.

### Definition of done

- `python3 -m pytest tests/test_forest_sim.py -q` passes, and so does your `max_safe_speed_m_s` test.
- `density.csv` has **10 rows**: two planners at five densities, 20 forests each.
- You have written the highest safe speed for a 6 m sensor three ways: paper, your function, and the wall table. **They agree within 0.5 m/s.**
- You have written the highest safe speed for your own measured range on bark.
- One change to the model is made, re-run and written up.

## 3. Predict and explain (10 min)

Write these before the runs they belong to:

1. At 2 m/s, which planner fails first as density rises, and does it fail by crashing or by getting stuck?
2. At 1500 stems per hectare the trees are about 2.6 m apart on average. The aircraft needs a gap of 2 x (0.40 + 0.50) = 1.8 m to pass with its margin. Will A* find a path in most forests, about half, or few?
3. The highest speed that fits a 6 m sensor with a 2 m margin, 2.5 m/s/s and 0.3 s. One number, in m/s.
4. If you double the sensor range to 12 m, does the safe speed double?

Compare, then explain aloud why a faster aircraft needs a longer sensor even if its brakes are just as good. Use [tutor/lesson-2.md](tutor/lesson-2.md), and tell the tutor you are reporting Build Session A.

## 4. Industry note (5 min)

The published forest flights you will read about in Build Session B were developed mostly in simulation. One well known result trained its flight software only in simulation and then flew real forests. That works because the simulator's sensor noise was made realistic on purpose, and because the group still tested on real hardware. Flight software groups call the general practice **software in the loop** testing, and they keep a fixed set of test worlds with fixed random seeds, so that a change to the planner can be compared against last month's numbers on the same forests.

One way it could be better: simulation results are usually reported as a success rate. Two planners with the same success rate can fail in different ways, as yours did: one stops safely in a dead end and the other never had a path. A report that splits failures into crashed, stuck and no path tells the next engineer what to fix. Your table already does.

## 5. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): the density where each planner first failed, and your one line speed rule. One photo or screenshot: the density table next to your written predictions.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [ArduPilot: Object avoidance](https://ardupilot.org/copter/docs/common-object-avoidance-landing-page.html)
- [ArduPilot: Object avoidance with BendyRuler](https://ardupilot.org/copter/docs/common-oa-bendyruler.html) (probing many directions for open space, `OA_BR_LOOKAHEAD`, `OA_MARGIN_MAX`, AUTO, GUIDED and RTL modes only)
- [ArduPilot: Object avoidance with Dijkstra's](https://ardupilot.org/copter/docs/common-oa-dijkstras.html) (plans around fences and stay-out zones, does not avoid objects sensed with lidar or proximity sensors)
- [ArduPilot Copter 4.7.3: complete parameter list](https://ardupilot.org/copter/docs/parameters-Copter-stable-V4.7.3.html) (`OA_TYPE` 0 disabled, 1 BendyRuler, 2 Dijkstra, 3 Dijkstra with BendyRuler)
- [Loquercio and others, 2021, "Learning high-speed flight in the wild", Science Robotics](https://rpg.ifi.uzh.ch/AgileAutonomy.html) (trained only in simulation, then flown in forests. Read as a search summary only)

The ArduPilot pages were read on 2026-12-07. The simulator in this session is the course's own teaching model and has not been compared with a real flight. See [TO-VERIFY.md](TO-VERIFY.md).
