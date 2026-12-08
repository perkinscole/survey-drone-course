# Module 7, Lesson 4: Flight software on F Prime

**Goal:** build and test one component of the payload logger on NASA's F Prime framework, and add a mission rule to it with a unit test that proves the rule.

**Mission requirements served:** MR-5 (photo spacing gives the overlap), MR-6 (every photo has a position), MR-3 (no survey photos below the height floor).

**You need**

- Laptop running Linux, macOS, or Windows with WSL, with git, a C++ compiler, CMake and Python 3.10 or newer
- About 5 GB of free disk space and a network connection
- `code/README.md` in this module and the `code/fprime/` folder
- Your trigger distance from Module 2 Lesson 4

**Before the session.** Run steps 1 to 3 of "Reproduce the F Prime build" in [code/README.md](code/README.md) the day before. `fprime-bootstrap project` downloads F Prime and its tools, which takes a few minutes and should not eat your bench time.

No aircraft and no battery in this lesson. The laptop is the bench.

## 1. On the job (3 min)

A payload script works for a season. Then a second person needs to change the trigger distance in the field, a third wants to know from the ground whether photos are being taken, and a fourth asks how anyone knows the trigger logic is right. Each request is a week of ad hoc code: a config file, a status socket, a test rig. A flight software framework is those three things already built, with one way of doing each, so the team's effort goes into the mission logic.

## 2. Concept (12 min)

**F Prime** is an open-source flight software framework from NASA's Jet Propulsion Laboratory. You describe software as **components** joined by **ports**, and the framework generates the plumbing.

- A **component** is a unit with a defined interface, such as the distance trigger. **Passive** components have no thread and run when called. **Active** components have their own thread and a message queue.
- A **port** is a typed connection point. An output port of one component is wired to an input port of another. Components never call each other directly, which is what lets you test one alone.
- A **command** is an instruction from the ground with typed arguments: `START_SURVEY`.
- An **event** is a timestamped report that something happened, with a severity: `PositionLost`.
- A **telemetry channel** is a value sampled over time: `PhotoCount`.
- A **parameter** is a stored setting you can change from the ground and save: `TRIGGER_DISTANCE`.

You write these in **FPP** (F Prime Prime), a small modeling language. From the model the build generates a C++ base class with a handler for you to fill in for each input port and command, and a function to call for each event and channel. It also generates a **unit test harness** that can drive every input and records every output. A **topology** file lists the component instances and wires their ports. A **deployment** is a topology built into one program.

The **ground data system**, `fprime-gds`, reads a dictionary generated from the same model. It sends commands and displays events and channels in a browser, with no ground code written by you.

![The payload logger as F Prime components and ports](diagrams/fprime-topology.svg)

The Python logger from Module 2 becomes four components. The starter code gives you one, `DistanceTrigger`, complete and tested. You write the other three in the build sessions.

**Why F Prime and not cFS.** NASA's other open framework is the core Flight System (cFS) from Goddard Space Flight Center, written in C, in which applications exchange messages over a software bus. Both are flight proven. AIRCRAFT.md chose F Prime: its documentation lists the Raspberry Pi as a supported platform with a cross-compilation tutorial, its typed ports map directly onto the logger's parts, and it generates the test harness.

**Picture it.** Think of a home stereo made of separate boxes: a turntable, an amplifier and speakers. Each box is a component, each socket on the back is a port, and the plug shapes are the port types, so a speaker plug does not fit a phono socket. The boxes touch each other only through cables, which is why you can put one box alone on a bench, feed its inputs and meter its outputs, as the generated unit test harness does, and the drawing of which cable goes to which socket is the topology. On the amplifier, the buttons on the remote are commands, the level meter is a telemetry channel, the overload light that flashes once is an event, and the volume knob that stays where you left it is a parameter. Where the picture breaks: a stereo cable carries a continuous signal that is always there, while a port carries separate typed calls, and an active component puts them in a queue and handles them on its own thread, which no stereo box does.

## 3. Bench demo (20 min)

Build the starter component, run its tests, then break it on purpose.

### Stage 1: from model to passing tests (10 min)

![What fprime-util does with the model](diagrams/demo-stage-1-build-flow.svg)

1. In your `survey-payload` project, activate the environment: `. fprime-venv/bin/activate`.
2. Open `SurveyPayload/Components/DistanceTrigger/DistanceTrigger.fpp`. Find the two input ports, the output port, the two commands, the parameter, the six events and the three channels. Nothing in this file says how any of them behave.
3. Open `DistanceTrigger.cpp`. Find `positionIn_handler`. Find where it calls `photoRequestOut_out`, `log_ACTIVITY_LO_PhotoRequested` and `tlmWrite_PhotoCount`. You did not write those three functions and neither did the starter code. The build generates them from the model.
4. Build and test:

```bash
cd survey-payload
fprime-util generate --ut
cd SurveyPayload/Components/DistanceTrigger
fprime-util check
```

5. Expected last lines: `[  PASSED  ] 7 tests.` and `100% tests passed`.
6. Look in `survey-payload/build-fprime-automatic-native-ut/SurveyPayload/Components/DistanceTrigger/` for `DistanceTriggerComponentAc.hpp`. That is the generated base class. Read its declaration of `positionIn_handler`. Never edit it.

### Stage 2: break it and watch the harness catch it (10 min)

![The unit test harness around the component](diagrams/demo-stage-2-unit-test.svg)

1. Open `test/ut/DistanceTriggerTester.cpp` and read `testPositionLostAndRegained`. It sends one fix, then ticks the 1 Hz port and checks when `PositionLost` appears.
2. In `DistanceTrigger.hpp` change `POSITION_TIMEOUT_S` from 3 to 5.
3. **Predict in writing:** will `fprime-util check` now pass or fail? If it fails, which test? If it passes, why?
4. Run `fprime-util check`.
5. Read `testPositionLostAndRegained` again and explain the result to yourself. The test reads the constant from the component. What does that say about what the test protects, and what it does not?
6. Now change the comparison in `schedIn_handler` from `>` to `>=`. Predict, then run.
7. Restore both edits. Run `fprime-util check` and confirm 7 tests pass before going on.

Step 6 fails and step 2 does not. A test that takes its expected value from the code under test checks the logic around the number, not the number. Whether 3 seconds is the right timeout is a requirement, and belongs in your verification matrix.

## 4. Build task (35 min)

Add a mission rule to the trigger: **no photo requests below a minimum height.** Photos taken while climbing out or descending are at the wrong scale for the map, and MR-3 puts a 50 m floor over the marsh. The default must be 0.0 m so that a walk test on the ground still takes photos. This matches the `min_height_m` option of the Module 2 Python trigger.

1. **Set your trigger distance** (2 min). In `DistanceTrigger.fpp` replace the default of `TRIGGER_DISTANCE` with your Module 2 number. Change `DEFAULT_TRIGGER_DISTANCE_M` in `DistanceTrigger.hpp` to match.
2. **Model** (5 min). In `DistanceTrigger.fpp`, at the `TODO(learner)`:
   - add `param MIN_HEIGHT: F32 default 0.0`
   - add an event `PhotoSkippedLow` with one F32 argument, the height, severity `warning low`, with a format string. Copy the shape of `TriggerDistanceInvalid`.
3. **Write the test first** (10 min). In `test/ut/`, add `testMinHeightGate` to the tester class and a `TEST` for it in `DistanceTriggerTestMain.cpp`. It should:
   - set `TRIGGER_DISTANCE` to 10 and `MIN_HEIGHT` to 50 with `paramSet_...`, then call `this->component.loadParameters()`
   - start the survey
   - send two fixes more than 10 m apart at 20 m and 30 m height, and assert no photo requests and exactly one `PhotoSkippedLow`
   - send a fix at 60 m and assert one photo request
   The harness generates `paramSet_MIN_HEIGHT` and `ASSERT_EVENTS_PhotoSkippedLow_SIZE` as soon as the model has the parameter and the event.
4. Run `fprime-util check`. **It must fail**, on your new test. If it passes, the test is not testing the rule.
5. **Implement** (10 min). In `positionIn_handler`, at the `TODO(learner)`: read the parameter with `paramGet_MIN_HEIGHT`, and if the fix is below it, return without requesting a photo. Send `PhotoSkippedLow` once when the aircraft goes below the floor, not on every fix. That needs one new member variable.
6. Run `fprime-util check` until 8 tests pass.
7. **Prove the test** (3 min). Comment out your height check. Run again. Your test must fail and the other 7 must pass. Restore it.
8. Copy the changed files back into `module-7-nasa-practice/code/fprime/` in the course repository and commit them with your build record.

**Definition of done**

- `fprime-util check` prints **`[  PASSED  ] 8 tests.`**
- With the height check commented out it prints 7 passed and 1 failed, and the failure is `testMinHeightGate`.
- The trigger distance default in the model is your Module 2 number, and `testInvalidParameterFallsBack` still passes.
- The test output is saved to `build-record/verification/fprime-ut-YYYY-MM-DD.txt`.

## 5. Predict and explain (10 min)

Two predictions were written in the bench demo: the result of changing the timeout constant, and of changing `>` to `>=`. One more now: **with your trigger distance, how many photo requests does a straight 100 m line produce**, counting the one at the first fix? Work it out, then change `testPhotosAlongTransect` to use your distance and your count, and run it.

Then paste [tutor/lesson-4.md](tutor/lesson-4.md) into an AI assistant and explain aloud: what the build generated and what you wrote, and why the trigger reports `PhotoRequested` and not "photo taken".

## 6. Industry note (5 min)

NASA's own account says F Prime flew on the Ingenuity Mars Helicopter, and before that on the ISS-RapidScat instrument on the International Space Station from 2014 and on the ASTERIA CubeSat in 2017. On missions like these the software is modeled first, the component interfaces are reviewed, every component has unit tests traced to its requirements, and the integrated deployment is tested against simulated hardware before it goes near the vehicle. F Prime's own documentation says unit tests should cover the component's requirements and that a record of which test covers which requirement should be kept.

A small drone company usually ships a Python or shell script on a companion computer, tested by flying it. That is a reasonable starting point: the script took you a week and the framework has cost you a week before taking a single photo.

**One improvement.** The cost of the framework is mostly up-front and mostly learning, so the question for a small team is where it starts to pay. A fair rule: when a second person must operate or change the payload, or when a failure in it could cost a flight day. A team does not have to convert all at once. The pattern you use in Build Session 4B, where F Prime owns commands, telemetry and logic while the camera stays behind a small Python helper, lets a team move one piece at a time and keep the parts that work. The second idea is the one from Lesson 1 again: name each unit test after the requirement it verifies, and the test log becomes matrix evidence with no extra writing.

## 7. Log entry (5 min)

- **BUILD_LOG.md:** one line. What failed to build or pass first, and the fix. Photo: a screenshot of the `8 tests` output.
- **PROGRESS.md:** tests passing, your trigger distance, and the photo count for 100 m.

### Sources

Opened by the author as files in the F Prime v4.4.2 repository (`docs/` folder of <https://github.com/nasa/fprime>, tag `v4.4.2`), and exercised by building the starter code:

- Installing F Prime: <https://fprime.jpl.nasa.gov/latest/docs/getting-started/installing-fprime/>
- Commands, events, channels and parameters: `docs/user-manual/overview/04-cmd-evt-chn-prm.md`
- Unit testing in F Prime: `docs/user-manual/overview/unit-testing.md`
- Supported platforms: `docs/user-manual/framework/supported-platforms.md`

Opened and read on 2026-12-06, see [TO-VERIFY.md](TO-VERIFY.md):

- NASA, "Meet the Open-Source Software Powering NASA's Ingenuity Mars Helicopter", the source for the three missions: <https://www.nasa.gov/solar-system/meet-the-open-source-software-powering-nasas-ingenuity-mars-helicopter/>
- core Flight System, README and application developer's guide: <https://github.com/nasa/cFS>

Not opened, the host could not be reached:

- F Prime projects page: <https://fprime.jpl.nasa.gov/overview/projects>
