# Module 7, Build Session 4B: On the Pi, with the camera, against the Python logger

**Goal:** run the F Prime payload on the aircraft's Raspberry Pi with the real camera, command it from the laptop, and compare a walk test with the Python logger's.

**Mission requirements served:** MR-5, MR-6, and MR-12 (the photo log feeds the map).

**You need**

- Your F Prime project from Session 4A, working against SITL
- The aircraft, **props off**, one battery, the smoke stopper
- The Pi on the same Wi-Fi network as the laptop, with SSH access
- `code/tools/camera_helper.py` and your Module 2 `PiCamera` class
- A 50 m tape and two stakes, outdoors on open ground away from wildlife
- For cross-compiling: clang, lld and the 64-bit ARM sysroot named in the F Prime cross-compilation tutorial

> **Safety check.** Do the power check in [SAFETY.md](../SAFETY.md) before connecting a battery. Props off.

Nothing flies. The aircraft is carried along a tape. The Remote ID module is not needed for a carried aircraft with no propellers.

**Honest scope.** Nothing in this session was run by the author. No Raspberry Pi was available. The cross-compile commands are copied from the F Prime v4.4.2 tutorial, and the camera manager is a design, not tested code. The laptop half of the camera path, `camera_helper.py`, is tested.

## 1. On the job (3 min)

A payload works on the developer's laptop for a month and fails on the aircraft in ways the laptop never showed: the serial device has a different name, the camera takes 400 ms where the fake took none, the clock is wrong because there is no network in the field, and the SD card is slower than the laptop's disk. None of these is a software bug. The target computer is part of the system, and software has not been tested until it has run there.

## 2. Build task (70 min)

![The F Prime deployment on the Pi in the aircraft](diagrams/pi-deployment.svg)

No wires change in this session. W2, W3 and W4 are used as built and as drawn in Module 1.

### Step 1. Write CameraManager, on the laptop first (20 min)

An **active** component that sits between the trigger and the log writer.

1. Model:
   - `async input port photoRequestIn: PhotoRequest`
   - `output port photoTakenOut: PhotoRequest`, sent only after the camera confirms
   - events `PhotoTaken` (activity low, with sequence and file name) and `PhotoFailed` (warning high, with sequence and reason)
   - telemetry `PhotosTaken: U32` and `PhotosFailed: U32`
2. Implement: on each request send the datagram `PHOTO <sequence>` to 127.0.0.1 port 50123 and wait up to 2 seconds for the reply. `OK` gives `PhotoTaken` and the output port call. `ERR` or a timeout gives `PhotoFailed`. A plain POSIX UDP socket is enough.
3. Rewire: `distanceTrigger.photoRequestOut` to `cameraManager.photoRequestIn`, and `cameraManager.photoTakenOut` to `logWriter.photoIn`. The log now holds only photos that exist.
4. Test on the laptop: run `python3 camera_helper.py --out /tmp/photos` in one terminal and the deployment against SITL in another. `PhotoTaken` events should follow `PhotoRequested` events one for one.
5. Stop the helper mid-flight. **Predict first:** which event appears, how long after the next request, and what happens to `RowsWritten`?

"Photo taken" now means what it says. The trigger's `PhotoRequested` and the camera manager's `PhotoTaken` are two different facts, and the gap between their counts is a telemetry value worth watching.

### Step 2. Build for the Pi (15 min)

The F Prime tutorial's route is cross-compiling on the laptop with the `aarch64-clang-linux` toolchain.

1. Install clang and lld, and download the sysroot, as the tutorial's "Cross-Compilation Setup" and "Obtaining a Sysroot" sections describe. Set `AARCH64_SYSROOT`.
2. The tutorial notes that the sysroot's C library must be no newer than the one on the Pi, or the program will not start. If it reports a missing `GLIBC` version on the Pi, that is the cause.
3. Swap the autopilot driver for the Pi: in `instances.fpp` make `mavDriver` a `Drv.PosixUartDriver`, and in the topology C++ open it on the Pi's serial device at the baud rate your Module 2 logger uses on TELEM2. Its `open` function is declared in `lib/fprime/Drv/PosixUartDriver/PosixUartDriver.hpp`. Keep the TCP version in a branch so SITL still works.
4. Build:

```bash
cd PayloadDeployment
fprime-util generate aarch64-clang-linux
fprime-util build aarch64-clang-linux
```

5. Copy the program to the Pi. The tutorial gives the path pattern `build-artifacts/aarch64-clang-linux/<deployment>/bin/<deployment>`:

```bash
scp ../build-artifacts/aarch64-clang-linux/PayloadDeployment/bin/PayloadDeployment <user>@<pi-address>:
```

**If cross-compiling fights you for more than 15 minutes:** build natively on the Pi. Install the same project there with `fprime-bootstrap` and run `fprime-util generate` and `build`. It is slow on a 2 GB Pi and was not tried by the author. Build with one job (`fprime-util build -j 1`) to stay inside the memory.

### Step 3. Run on the aircraft, on the bench (15 min)

1. On the Pi, connect your Module 2 `PiCamera` in `camera_helper.py` (the `TODO(learner)`).
2. **Stop the Python logger service.** Only one program can read the serial port. Check with the service command from Module 2. If you installed the MAVLink router in Module 4 Lesson 4, it is the program holding `/dev/serial0`: stop it too with `sudo systemctl stop mavlink-share`.
3. Power check. Props off. Battery on, through the smoke stopper if anything was unplugged since last time.
4. On the laptop, start the ground system without a local program, using the dictionary from the Pi build:

```bash
fprime-gds -n --dictionary ../build-artifacts/aarch64-clang-linux/PayloadDeployment/dict/PayloadDeploymentTopologyDictionary.json
```

5. On the Pi over SSH: start `camera_helper.py`, then the deployment, pointing it at the laptop: `./PayloadDeployment -a <laptop-address> -p 50000`. The deployment you generated uses the TcpClient driver, so the Pi connects out to the laptop. If your laptop's firewall blocks port 50000, open it.
6. In the ground system: `LastPositionAge` should sit at 0 or 1 with the aircraft near a window or outdoors. Send `START_SURVEY`. One `PhotoTaken` should appear at once. Check the JPEG exists on the Pi.
7. Record the time from `PhotoRequested` to `PhotoTaken` in the event log for five photos. That is your real camera latency. At 5 m/s, each 0.1 s is half a meter of position error against MR-6.

### Step 4. Walk test, both loggers (15 min)

1. Outdoors, lay the 50 m tape straight. Stakes at 0 m and 50 m.
2. **Predict** the photo count for 50 m at your trigger distance, counting the first one.
3. Pass 1, F Prime: `START_SURVEY` at the 0 m stake, carry the aircraft at a steady walk along the tape, camera down, `STOP_SURVEY` at 50 m. Copy the CSV off the Pi.
4. Battery stays on. Stop the deployment, start the Python logger (and `mavlink-share` first, if the logger reads the link through the router). Pass 2: the same walk, same direction, same pace.
5. Battery off. Copy the Python CSV off the Pi.
6. Compare:

```bash
python3 module-7-nasa-practice/code/tools/compare_logs.py python_walk.csv fprime_walk.csv
```

These are two walks, not one, so compare counts and spacing only. Then look at three photos from each pass to confirm the tape is in them and they are sharp.

7. Restart the Python logger service, and the `mavlink-share` router if you use it, if that is what flies the next survey. Your F Prime deployment must not send heartbeats as MAVLink system 255, the ground station's ID: that would hide a lost ground station link from the failsafe. Decide that deliberately and write it down: which logger is the flight configuration.

### Close the matrix (5 min)

Add or update the verification matrix rows this evidence supports: your software requirement, the MR-5 spacing row and the MR-6 logging row. Each gets the method, the file path and the limitation ("walk test at 1.5 m/s, not flight at 5 m/s").

**Definition of done**

- The deployment runs on the Pi, the laptop ground system shows its telemetry, and `START_SURVEY` from the laptop produces a real photo.
- Camera latency measured: **five values in milliseconds** from the event log.
- A 50 m walk logged by each logger. **Photo counts within 1 of each other and within 1 of your prediction.** Mean spacing of each within 1 m of the trigger distance plus the distance walked in one position interval.
- With the helper stopped, `PhotoFailed` appeared and no row was written for that sequence number.
- The matrix has the new rows, and the flight configuration (which logger flies) is written in the build record.

## 3. Predict and explain (10 min)

Predictions: what happens when the camera helper stops, and the photo count over 50 m. Compare.

Use [tutor/lesson-4.md](tutor/lesson-4.md) and explain: one difference between the two loggers' outputs, traced to its cause in the code, and whether it matters for MR-5 or MR-6.

## 4. Industry note (5 min)

Flight projects qualify software on the flight computer or an identical unit, measure timing there, and control the configuration: exactly which build is on the vehicle is recorded and cannot change without a record. F Prime's own list of supported platforms requires a reference project, continuous testing and documented build steps for each platform, and it counts the Raspberry Pi among them.

A small operator's companion computer often runs whatever was last copied to it.

**One improvement.** Record the software configuration the way you record wiring. One line in the build record per flight day: the commit of the payload code, the F Prime version, and the parameter values in use. F Prime ships a version component that can report these as telemetry, so the ground log can carry them with no one remembering to write them down. For the Python logger the same idea is a line printed at start-up and saved with the photos.

## 5. Log entry (5 min)

- **BUILD_LOG.md:** one line. What worked on the laptop and failed on the Pi, and the fix. Photo: the aircraft at the 0 m stake with the tape running out ahead of it.
- **PROGRESS.md:** both walk-test photo counts, camera latency in milliseconds, and which logger is the flight configuration.

### Sources

Opened by the author as files in the F Prime v4.4.2 repository (<https://github.com/nasa/fprime>, tag `v4.4.2`, re-read on 2026-12-06), not run:

- Cross-compilation tutorial: `docs/tutorials/cross-compilation.md`. Read it in the repository, or in your project at `lib/fprime/docs/tutorials/cross-compilation.md`. Its web address, <https://fprime.jpl.nasa.gov/latest/docs/tutorials/cross-compilation/>, is inferred from the install page's address and was not opened
- Supported platforms: `docs/user-manual/framework/supported-platforms.md`
- `Drv/PosixUartDriver/` and `Svc/Version/`
- Sysroot named by the tutorial: <https://github.com/fprime-community/fprime-rpi-5-sysroot/releases>
- Raspberry Pi reference project named by the platforms page: <https://github.com/fprime-community/fprime-workshop-led-blinker>

See [TO-VERIFY.md](TO-VERIFY.md) for everything in this session that was not run.
