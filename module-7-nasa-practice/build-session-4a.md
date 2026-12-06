# Module 7, Build Session 4A: A deployment against the simulator

**This is a simulator session.**

**Goal:** build an F Prime deployment that reads positions from a simulated survey flight, requests photos, and writes a photo log you can compare with the Python logger's log of the same flight.

**Mission requirements served:** MR-5 (spacing), MR-6 (position stamp on every photo).

**You need**

- Your `survey-payload` F Prime project with the Lesson 4 component passing 8 tests
- Laptop with ArduPilot SITL and your Module 4 survey mission
- The Module 2 payload logger, runnable on the laptop with its fake camera
- `code/tools/compare_logs.py`
- The MAVLink C headers: <https://github.com/mavlink/c_library_v2>

No aircraft and no battery. Everything runs on the laptop.

**Honest scope.** This is the largest session in the course. The starter code and the steps for creating the deployment were built and run by the author. The two components you write here were not: their designs below come from reading the F Prime v4.4.2 source and documentation. Expect to read compiler errors and the generated code. If position is not flowing by minute 45, use the fallback in Step 5 and carry the rest over. A carried-over session is a normal result this week.

## 1. On the job (3 min)

A payload team's new software passes every unit test and then logs nothing on its first flight, because the autopilot sent positions on a different port at a different rate than the bench rig did. Teams that fly software put the integrated program in front of a simulated vehicle that speaks the real protocol first. The first integration failure then costs an afternoon at a desk, not a field day.

## 2. Build task (70 min)

![One SITL flight, two loggers, one comparison](diagrams/sitl-two-loggers.svg)

### Step 1. Create the deployment and add the trigger (10 min)

Follow "Reproduce the deployment" in [code/README.md](code/README.md) exactly: `fprime-util new --deployment`, the one line in `instances.fpp`, the two edits in `topology.fpp`, then generate, build and `fprime-gds`.

Check before going on: in the ground system, `START_SURVEY` produces a `SurveyStarted` event, and `PositionLost` follows within a few seconds. Predict the number in the `PositionLost` message before you send the command. It is not 4.

### Step 2. Write MavlinkPositionSource (25 min)

A passive component that turns bytes from the autopilot into `PositionFix` port calls.

1. Create it with `fprime-util new --component` in `SurveyPayload/Components/`, kind passive, with events and telemetry. Uncomment its line in `Components/CMakeLists.txt`.
2. **Model.** It is a client of a byte stream driver. In FPP, `import Drv.ByteStreamDriverClient` gives it the four ports that interface defines in `lib/fprime/Drv/Interfaces/ByteStreamDriver.fpp`: `drvConnected`, `drvReceiveIn`, `drvReceiveReturnOut` and `drvSendOut`. Add:
   - `output port positionOut: PositionFix`
   - a telemetry channel `MessagesParsed: U32` and one `ParseErrors: U32`
   - an event `AutopilotHeartbeatSeen`, activity high, sent once
3. **Implement `drvReceiveIn_handler`.** For each byte in the buffer call `mavlink_parse_char` from the MAVLink C headers. When it completes a `GLOBAL_POSITION_INT` message, convert and send: latitude and longitude are integers in degrees times 10 million, relative altitude is in millimeters. **Then return the buffer** on `drvReceiveReturnOut`, every time, whatever the status. A buffer that is not returned is lost, and the driver stops receiving after a few messages.
4. **Unit test it** before wiring it. Use pymavlink on the laptop to print the bytes of one `GLOBAL_POSITION_INT` message with known values as a C array, paste it into the test, send it through `invoke_to_drvReceiveIn` in two pieces split mid-message, and assert one `positionOut` call with the right three numbers. Splitting the message is the test that matters: serial data never arrives one message per read.
5. **Wire it.** In `instances.fpp` add an instance of your component and a second driver instance, `mavDriver: Drv.TcpClient`. In `topology.fpp` connect them the way the generated file connects `comDriver` to `ComCcsds.comStub`: driver `$recv` to your `drvReceiveIn`, your `drvReceiveReturnOut` to the driver's `recvReturnIn`, and the driver's `allocate` and `deallocate` to the same buffer manager `comDriver` uses. Connect your `positionOut` to `distanceTrigger.positionIn`.
6. In `PayloadDeploymentTopology.cpp`, configure and start `mavDriver` the way `setupTopology` does for `comDriver`, with the SITL host and port.

### Step 3. Write LogWriter (10 min)

An **active** component, because file writes must not hold up the trigger.

1. Model: one `async input port photoIn: PhotoRequest`, an event `LogWriteFailed` (warning high), a channel `RowsWritten: U32`.
2. Implement: on each call append one CSV row and flush. Use the header `seq,time_utc,lat,lon,alt_m,filename`, which are the Module 2 logger's column names, with the file name left as the sequence number plus `.jpg`. Take the time from `this->getTime()`.
3. Connect `distanceTrigger.photoRequestOut` to it for today. In Session 4B the camera manager goes between them.

Active components need a queue size, stack size and priority in `instances.fpp`. Copy the shape of `cmdSeq`.

### Step 4. Fly it (15 min)

1. Start SITL with your survey mission. Read the SITL start-up text for its serial port numbers. ArduPilot's SITL serial mapping page gives TCP 5760 for SERIAL0, 5762 for SERIAL1 and 5763 for SERIAL2 (read by the Module 4 check on 2026-12-06). Each TCP port takes one client. A second program on a busy port gets no heartbeat. If you start SITL with `sim_vehicle.py`, MAVProxy already holds 5760 and passes it on to your ground station on UDP 14550.
2. Connect the ground station to the first port (through MAVProxy on UDP 14550 if you used `sim_vehicle.py`), the Module 2 Python logger to 5762, and set your `mavDriver` to 5763. A third program goes through a MAVProxy output (`output add 127.0.0.1:14551`), not onto a port that is in use. Neither the logger (system 1) nor your F Prime deployment may send heartbeats as MAVLink system 255: that is the ground station's ID, and it would hide a lost ground station link from the failsafe.
3. If no position messages arrive on a port, the autopilot is not streaming them there. Set that serial port's position stream rate to 10 Hz, using the same parameter or request your Module 2 logger uses for TELEM2.
4. Start the deployment with `fprime-gds`. Watch `MessagesParsed` climb and `LastPositionAge` stay at 0 or 1.
5. **Predict** the photo count for the mission: total length of the survey lines divided by your trigger distance, plus one per line start. Write it down.
6. When the aircraft reaches the first survey line, send `START_SURVEY` and start the Python logger. After the last line send `STOP_SURVEY` and stop the Python logger. Read the count in the `SurveyStopped` event.
7. Mid-flight, once: `TRIGGER_DISTANCE_PRM_SET` to twice your value, watch `DistanceSinceLastPhoto` run to the new limit, then set it back. That is the "set trigger distance" command working from the ground.

### Step 5. Compare (10 min)

```bash
python3 module-7-nasa-practice/code/tools/compare_logs.py python_log.csv fprime_log.csv --same-flight
```

Record: both photo counts, both mean spacings, the median and maximum nearest-photo offset. Then explain every difference larger than one trigger distance. The usual causes are in `code/README.md` under "Differences from the Module 2 Python trigger".

**Fallback if Step 2 or 3 is not finished:** the ground system's event log holds every `PhotoRequested` event with its sequence number and distance. Compare photo count and the distance values against the Python log's count and `dist_from_prev_m` column by hand. Position comparison waits for the next session.

**Definition of done**

- The deployment runs against SITL with `LastPositionAge` at 0 or 1 during the flight and `ParseErrors` at 0.
- One simulated survey is logged by both loggers. The two **photo counts differ by 2 or fewer**, and the **median nearest-photo offset is under one trigger distance**. If not, the cause is written down.
- `TRIGGER_DISTANCE_PRM_SET` was sent in flight and the spacing visibly changed.
- Your `MavlinkPositionSource` unit test with the split message passes.
- `compare_logs.py` output is saved to `build-record/verification/`.

## 3. Predict and explain (10 min)

Predictions: the number in the first `PositionLost` message, and the photo count for the mission. Compare both with what you saw.

Use [tutor/lesson-4.md](tutor/lesson-4.md) and explain: the path of one position from the simulator's socket to a CSV row, naming each port and which thread runs each step.

## 4. Industry note (5 min)

Flight projects run the integrated software against a simulated vehicle for long periods before hardware tests, and keep a second, independent implementation or a recorded data set to compare against when they replace a working system. F Prime's documentation describes integration tests driven through the ground system's test interface, so the same commands you clicked today can be scripted and their events asserted.

A small company replacing a working script with a rewrite usually flies the new one and looks at the photos.

**One improvement.** You have something most rewrites lack: the old system still runs. Running old and new side by side on the same input and comparing outputs automatically is cheap here and finds differences no unit test was written for. A team could keep that comparison as a permanent check: every change to either logger replays one recorded MAVLink log through both and fails if the photo lists diverge by more than a set distance.

## 5. Log entry (5 min)

- **BUILD_LOG.md:** one line. The integration problem that cost the most time, and the fix. Photo: a screenshot of the ground system showing `PhotoCount` and `LastPositionAge` during the simulated flight.
- **PROGRESS.md:** both photo counts, median offset in meters, and what carries over.

### Sources

Opened by the author as files in the F Prime v4.4.2 repository (<https://github.com/nasa/fprime>, tag `v4.4.2`):

- `Drv/Interfaces/ByteStreamDriver.fpp` (the byte stream driver and client interfaces)
- `docs/user-manual/gds/gds-cli.md` and `docs/user-manual/gds/gds-test-api-guide.md`
- The deployment generated by `fprime-util new --deployment`, which the author built and ran

Opened and read on 2026-12-06, see [TO-VERIFY.md](TO-VERIFY.md):

- MAVLink common message set, GLOBAL_POSITION_INT (message 33: `lat` and `lon` in degE7, `relative_alt` in mm): <https://mavlink.io/en/messages/common.html#GLOBAL_POSITION_INT>
- MAVLink C library, `mavlink_parse_char` in `mavlink_helpers.h`: <https://github.com/mavlink/c_library_v2>
- ArduPilot, Using SITL (TCP port 5760, and the `--serialN` options): <https://ardupilot.org/dev/docs/using-sitl-for-ardupilot-testing.html>
