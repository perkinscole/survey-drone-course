# Module 10 code

Plain Python. The standard library and numpy run everything here. `pymavlink` is needed only to export your own autopilot logs (you installed it in Module 2). Pillow is needed only to read and mark your own photos. scikit-learn is optional and used by one comparison script.

No flight simulator is downloaded or run by this folder. The forest simulator is a small teaching model written for this course. **It has not been compared with a real flight.**

## Run the tests

```
cd module-10-forest-autonomy/code
python3 -m pytest -q
```

Expect **43 passed, 5 skipped**. The 5 skipped are yours: three exercises in `learner_exercises.py` and the two planted faults in `fault_hunt/`. Run them with:

```
LEARNER=1 python3 -m pytest -q
```

They fail until you have done the work.

## What is where

| Folder | Used in | What it does |
| --- | --- | --- |
| `lidar_bench/` | Lesson 1 | `range_error.py` turns your tape and lidar readings into an error and miss table for each surface. `sample_readings.csv` is made up, to show the format |
| `nav/` | Lesson 2 | `dead_reckoning.py` adds up IMU readings and fuses a velocity measurement. `drift_demo.py` prints drift for the sample log or for your own still log (`--still`). `export_log.py` writes IMU, RFND or PRX messages from an ArduPilot `.bin` log to CSV. `make_sample_log.py` wrote the synthetic sample in `data/` |
| `forest_sim/` | Build Session A | `forest.py` scatters trunks. `planners.py` has a reactive planner and a grid A* planner. `sim.py` flies one. `compare.py` prints the density table. `speed_limit.py` works out and tests the top speed for a sensor range |
| `avoid/` | Lesson 3 | `stop_model.py` is a short model of a stop before an obstacle, with three setup faults you can switch on. `approach_log.py` reads your cart approach or flight log and prints PASS or FAIL. `data/sample_cart_approach.csv` is made up |
| `detect/` | Lesson 4 | `features.py` (nine numbers per tile), `tiny_forest.py` (a random forest in numpy), `evaluate.py` (random split against location split), `tile_photos.py`, `predict.py`, `make_synthetic.py`, `make_demo_photos.py`, and `compare_sklearn.py` (optional) |
| `fault_hunt/` | Build Session B | `buggy_planner.py` and `leaky_eval.py` each hold one planted fault. `hunt_planner.py` prints the evidence. Do not open the two faulty files until the session tells you to |
| `learner_exercises.py` | Session A, Lessons 2 and 4 | Three functions marked `TODO(learner)` |
| `tests/` | all | The tests. `dflog.py` writes tiny ArduPilot logs so the export can be tested without an aircraft |

## What is synthetic

Every data file in this folder was written by a script or typed as an example: the IMU log, the cart approach, the lidar readings, the tiles and the demo photos. Each says so at the top or in the lesson. The numbers the lessons quote from them (for example drift of 43.7 m at 60 s, or location split precision 0.82) describe those made-up files and nothing else. Your own logs and photos replace them.

## Commands the sessions use

```
python3 -m lidar_bench.range_error my_readings.csv
python3 -m nav.drift_demo
python3 -m nav.export_log path/to/log.bin IMU my_imu.csv
python3 -m nav.drift_demo --still my_imu.csv
python3 -m forest_sim.compare
python3 -m forest_sim.speed_limit --range 6 --margin 2
python3 -m avoid.stop_model --speed 1.0 --margin 2 --seen-from 6
python3 -m avoid.approach_log cart.csv --margin 2 --tape-stop 2.05
python3 -m detect.evaluate
python3 -m detect.tile_photos my_photos work --tile 128 --every 4
python3 -m detect.evaluate --labels work/labels.csv
python3 -m detect.predict work/labels.csv my_photos/ONE_PHOTO.jpg marked.png --tile 128
python3 -m fault_hunt.hunt_planner
python3 -m fault_hunt.leaky_eval
```

Every script prints its options with `--help`.
