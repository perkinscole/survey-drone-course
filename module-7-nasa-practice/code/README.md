# Module 7 starter code

Two things live here:

- `fprime/`: the hand-written source for an F Prime project. One working component, `DistanceTrigger`, with its FPP model, C++ implementation and unit tests, plus the two port types the payload components share.
- `tools/`: small Python 3 scripts for the other three weeks, standard library only, each with tests.

## What was built and tested, and where

**Built and tested in the authoring sandbox on 2026-12-06** (Ubuntu 24.04, x86_64, g++ 13.3, CMake 3.28, Python 3.13):

- F Prime **v4.4.2**, installed with `fprime-bootstrap`. Tool versions it installed: fprime-tools 4.4.0, fprime-gds 4.4.0, fprime-fpp 3.4.0.
- `DistanceTrigger` unit tests: 7 tests, all pass (`fprime-util check`).
- A deployment generated with `fprime-util new --deployment`, with `DistanceTrigger` added to its topology, built and run on the laptop. `START_SURVEY`, `STOP_SURVEY` and `TRIGGER_DISTANCE_PRM_SET` were sent through `fprime-gds`, and the `SurveyStarted`, `PositionLost` and `SurveyStopped` events and the `LastPositionAge` channel came back.
- The Python tools: 25 tests, all pass.

**Re-checked on 2026-12-06 after the course was written:** v4.4.2 is still the newest F Prime release tag. A fresh `fprime-bootstrap project --tag v4.4.2`, the copy in step 3 and `fprime-util check` gave the same result: 7 tests pass, with fprime-tools 4.4.0, fprime-gds 4.4.0 and fprime-fpp 3.4.0. The deployment was not rebuilt in that re-check.

**Not built or tested by anyone yet:**

- Anything on a Raspberry Pi. No Pi was available. The cross-compile steps in Build Session 4B are from the F Prime v4.4.2 cross-compilation tutorial and were not run.
- Anything against ArduPilot SITL or a real Pixhawk.
- The three components you write: `MavlinkPositionSource`, `CameraManager`, `LogWriter`. The lesson gives their design. No code for them exists.
- The generated deployment is not in this folder. You generate it (it is one command) and make the two small edits below.

Only hand-written files are in this repository. There is no build directory and no copy of F Prime.

## Reproduce the F Prime build

You need Linux, macOS or WSL, git, a C++ compiler, CMake and Python 3.10 or newer. This is the install path in the F Prime v4.4.2 documentation.

```bash
# 1. Outside the course repository, create the project.
pip install fprime-bootstrap
fprime-bootstrap project
#    Project repository name:       survey-payload
#    Project top-level namespace:   SurveyPayload

# 2. Activate its virtual environment. Do this in every new terminal.
cd survey-payload
. fprime-venv/bin/activate

# 3. Copy the starter source over the generated SurveyPayload folder.
cp -r /path/to/survey-drone-course/module-7-nasa-practice/code/fprime/SurveyPayload/. SurveyPayload/

# 4. Build and run the unit tests.
fprime-util generate --ut
cd SurveyPayload/Components/DistanceTrigger
fprime-util check
```

Done looks like:

```
[  PASSED  ] 7 tests.
100% tests passed, 0 tests failed out of 1
```

`fprime-bootstrap project` clones F Prime and installs its tools. It took a few minutes here. If you want the exact version used here, run `fprime-bootstrap project --tag v4.4.2`.

## Reproduce the deployment (Build Session 4A starts here)

```bash
cd survey-payload
fprime-util new --deployment
#    Deployment name:        PayloadDeployment
#    Deployment namespace:   PayloadDeployment
#    Communication driver:   1 (TcpClient)
#    Add to CMakeLists.txt:  yes
```

Then two edits.

In `PayloadDeployment/Top/instances.fpp`, under "Passive component instances":

```
  instance distanceTrigger: SurveyPayload.DistanceTrigger base id 0x10020000
```

In `PayloadDeployment/Top/topology.fpp`, add the instance to the list and connect the 1 Hz tick:

```
    instance distanceTrigger
```

```
    connections PayloadDeployment {
      rateGroup_1Hz.RateGroupMemberOut[6] -> distanceTrigger.schedIn
    }
```

Index 6 was the first free output of the 1 Hz rate group in the deployment v4.4.2 generated. Check yours: use the next number after the last one in the "1Hz rate group" block.

```bash
cd PayloadDeployment
fprime-util generate -f
fprime-util build
fprime-gds
```

The first full build compiled about 870 files here and took several minutes on 4 cores. `fprime-gds` starts the deployment and opens the ground system in a browser. In the Commanding tab send `PayloadDeployment.distanceTrigger.START_SURVEY`. In the Events tab you should see `SurveyStarted`, then `PositionLost` within a second or two, because nothing is feeding positions yet. That warning is the component working.

## The component

`fprime/SurveyPayload/Components/DistanceTrigger/`

| Piece | Name | What it does |
| --- | --- | --- |
| Input port | `positionIn` | One `PositionFix` (latitude, longitude, height) per position message |
| Input port | `schedIn` | A 1 Hz tick. Counts seconds since the last fix |
| Output port | `photoRequestOut` | One `PhotoRequest` each time the trigger distance has been covered |
| Command | `START_SURVEY`, `STOP_SURVEY` | Start and stop requesting photos |
| Parameter | `TRIGGER_DISTANCE` | Meters between photos. F Prime generates `TRIGGER_DISTANCE_PRM_SET` and `TRIGGER_DISTANCE_PRM_SAVE` for it. Those are the "set trigger distance" commands |
| Events | `SurveyStarted`, `SurveyStopped`, `PhotoRequested`, `PositionLost`, `PositionRegained`, `TriggerDistanceInvalid` | |
| Telemetry | `PhotoCount`, `LastPositionAge`, `DistanceSinceLastPhoto` | |

It does not take the photo. `PhotoRequested` means the trigger asked. The "photo taken" event belongs to the `CameraManager` you write, because only it knows whether the camera answered.

Differences from the Module 2 Python trigger that you will see when you compare logs:

- This one has no GPS fix-type check and no minimum time between photos.
- It decides position is lost after 3 seconds without a fix. The Python trigger rejects any single position older than 0.3 seconds.
- Distances use a flat-earth formula. Over a 6 hectare site the difference from the Python logger's formula is far below the 5 m in MR-6.

## Your part

Marked `TODO(learner)` in the source.

1. **Minimum height gate** (Lesson 4 build task). Add a `MIN_HEIGHT` parameter (F32, meters, default 0.0) and a `PhotoSkippedLow` event to `DistanceTrigger.fpp`. In `positionIn_handler`, when the survey is active and the fix is below `MIN_HEIGHT`, request no photo and send the event once per descent, not once per fix. Add `testMinHeightGate` to the tester.
   Done looks like: `fprime-util check` reports 8 tests passed, and your new test fails if you delete the height check.
2. **The trigger distance default.** Replace 11.5 with the number you worked out in Module 2 Lesson 4.
3. **`MavlinkPositionSource`, `LogWriter`** (Build Session 4A) and **`CameraManager`** (Build Session 4B). Uncomment their lines in `Components/CMakeLists.txt` as you add them.
4. **`tools/camera_helper.py`**: connect your Module 2 `PiCamera` class in place of the fake camera.

## The tools

Run the tests from `tools/`:

```bash
cd module-7-nasa-practice/code/tools
python3 -m unittest discover -s . -p "test_*.py"
```

| Script | Week | What it does |
| --- | --- | --- |
| `check_matrix.py` | 13 | Lists verification matrix rows with no method, no evidence or no result, and requirements with no row |
| `fault_draw.py` | 14 | Draws faults at random from your FMEA and prints one card per fault for the fault hunt |
| `compare_logs.py` | 16 | Compares the photo count, spacing and positions of two photo logs |
| `camera_helper.py` | 16 | Answers the F Prime `CameraManager`'s photo requests over UDP. Fake camera on the laptop |

`compare_logs.py` reads the `lat` and `lon` columns, which are among the columns the Module 2 logger's source marks as required (`time_utc`, `lat`, `lon`, `alt_m`, `filename`). That list was read from `module-2-sensing-payloads/code/payload_logger/payload_logger/csvlog.py` while Module 2 was still being written. Its README did not exist yet. If the columns changed, change `read_positions`.
