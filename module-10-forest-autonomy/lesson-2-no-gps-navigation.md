# Module 10, Lesson 2: Knowing where you are without GPS

**Goal:** measure how fast position drifts on your own autopilot's inertial sensors alone, then fuse a velocity sensor in code and measure how much it helps.

**Serves:** MR-6 (position stamp within 5 m). Under a canopy the GPS that MR-6 leans on is the first thing to go.

**You need:**

- The aircraft, props off, on a level surface where nobody will bump it for 3 minutes
- Laptop with Mission Planner or QGroundControl, USB cable
- Python 3 with numpy, pytest and pymavlink
- A ruler and a coin about 2 mm thick
- `code/nav/` and `code/learner_exercises.py`

> **Safety check.** Do the power check in [SAFETY.md](../SAFETY.md) before connecting a battery. Props off.

No battery is needed today. USB runs the autopilot. Leave the battery disconnected.

## 1. On the job (3 min)

An inspection aircraft flies into a concrete culvert and its GPS drops out. The pilot has 40 m of tunnel to cover. With the inertial sensors alone, the position estimate is useless before the aircraft is a third of the way in. With a small downward flow sensor added, the same aircraft comes out the far end within a meter of where it thinks it is. The team chose that sensor from a drift calculation done at a desk.

## 2. Concept (12 min)

**Dead reckoning** is working out where you are from where you started and how you have moved since. On an aircraft the "how you moved" comes from the IMU, and it goes wrong fast.

![Prediction from the IMU, corrections from other sources](diagrams/l2-concept-sources.svg)

**Why it drifts.** An accelerometer reading is added up once to get speed and again to get position. A small constant error, a **bias**, of b gives a position error of 1/2 x b x t squared. Double the time, four times the error. A bias of 0.05 m/s/s is 2.5 m after 10 seconds and 22.5 m after 30.

Most of that bias is not the sensor. It is **gravity leaking in**. If the aircraft's idea of "level" is off by 1 degree, 9.81 x sin(1 degree) = 0.17 m/s/s of gravity is read as sideways acceleration. ArduPilot's documentation says it directly: low cost IMUs on their own are not sufficient for estimating position.

**What stops the drift** is a second source that measures speed or position directly:

- **GPS** gives position. It is the default.
- **Optical flow.** A downward camera measures how fast the ground pattern slides across its pixels. Times the height from a rangefinder, that is speed over the ground. Speed is added up only once, so the error grows in step with time, not with time squared.
- **Visual odometry.** A camera tracks many points from frame to frame and works out its own motion. Fused with the IMU it is called VIO.
- **SLAM** (simultaneous localization and mapping). The aircraft builds a map of what it has seen and finds itself in that map. When it sees a place again, it can cancel the drift collected since. Odometry forgets. SLAM remembers.

**The estimator.** ArduPilot's EKF3 predicts with the IMU hundreds of times a second and corrects with whichever sources it is told to use. They are parameters:

| Parameter | Your aircraft | With optical flow |
| --- | --- | --- |
| `EK3_SRC1_POSXY` | 3 (GPS) | 0 (none) |
| `EK3_SRC1_VELXY` | 3 (GPS) | 5 (optical flow) |
| `EK3_SRC1_POSZ` | 1 (barometer) | 1 |
| `EK3_SRC1_YAW` | 1 (compass) | 1 |

Why this matters for the reed survey: every photo stamp comes out of this estimator. Today you see what it would be worth without GPS.

**Picture it.** Think of an air hockey table that is 1 degree off level, with the puck let go from rest. Gravity pulls the puck down the slope at 9.81 x sin(1 degree) = 0.17 m/s/s, so it creeps and then runs: 0.34 m after 2 seconds and 1.36 m after 4, which is 1/2 x b x t squared, with double the time giving four times the distance. An IMU that believes it is level when it is tilted 1 degree feels that same 0.17 m/s/s and takes it for a real sideways push, so its computed position slides away as the puck does, and b is the slope. Optical flow is like glancing down at the table surface to see how fast the puck is really crossing it. Where the picture breaks: the puck really moves and the aircraft does not, only its estimate does, and in flight the tilt error keeps changing, so the bias is not the one fixed number the table gives you.

## 3. Bench demo (20 min)

### Stage 1: drift in the sample log (10 min)

![Drift with and without a velocity sensor](diagrams/l2-bench-drift-curves.svg)

The sample log is **synthetic**: `make_sample_log.py` wrote it. It imitates someone carrying the aircraft level around a 20 m by 10 m rectangle for a minute, after 3 seconds standing still. The IMU in it has a bias of 0.05 and 0.03 m/s/s on its two axes.

1. **Predict:** the position error after 10 s and after 30 s, using 1/2 x b x t squared with b = 0.058 (the two axes combined). Write both.
2. Run:

```
cd module-10-forest-autonomy/code
python3 -m nav.drift_demo
```

3. Read the three rows. "As logged" is the raw integration. "Bias removed" subtracts the average reading from the first 2 seconds, when the aircraft stood still. "IMU + velocity sensor" adds a simulated flow sensor: 10 readings a second, 0.10 m/s of noise.
4. Compare the first row with your prediction at 10 s and at 30 s. They will not match exactly at 30 s. The walker has turned by then. Say why turning changes the answer.

### Stage 2: read your estimator's sources (10 min)

![Aircraft still on the bench, logging](diagrams/l2-build-still-log.svg)

1. Battery disconnected, props off. Connect over USB.
2. Read these and write them down. **Do not change them.**

| Parameter | Expected on your aircraft |
| --- | --- |
| `EK3_SRC1_POSXY` | 3 |
| `EK3_SRC1_VELXY` | 3 |
| `EK3_SRC1_POSZ` | 1 |
| `EK3_SRC1_VELZ` | 3 |
| `EK3_SRC1_YAW` | 1 |
| `FLOW_TYPE` | 0 (no flow sensor) |
| `VISO_TYPE` | 0 (no visual odometry) |

3. Find the EKF status display in your ground station (Mission Planner shows an **EKF** label on the Flight Data screen). Indoors with no GPS fix, note what it reports for horizontal position.

This is as far as non-GPS navigation goes on your hardware: the aircraft has no flow sensor and no downward rangefinder, and the course does not buy them. The settings in the concept table are from ArduPilot's optical flow setup page. Its calibration is done in flight at 10 m or more, with a GPS as the reference.

## 4. Build task (35 min)

### Step 1: log your own IMU, standing still (12 min)

1. Set `LOG_DISARMED` to 1 and write it. Restart the autopilot. It now logs while disarmed.
2. Put the aircraft on the level surface. Start a timer. Hands off for **90 seconds**. Do not lean on the table.
3. At 90 seconds, slide the coin under one landing leg, gently. Leave it another 30 seconds.
4. Copy the newest onboard log (a `.BIN` file) to the laptop. Mission Planner's Flight Data screen has a **DataFlash Logs** tab with a download over MAVLink. Or power down, take the SD card out of the Pixhawk and copy the newest file from its `APM/LOGS` folder.
5. Set `LOG_DISARMED` back to 0 and write it. Read it back.
6. Measure the distance between the landing legs across the coin's axis with the ruler. The tilt you added is the coin's thickness divided by that distance, as a ratio. Write it down.

### Step 2: export and measure (8 min)

```
python3 -m nav.export_log path/to/your.bin IMU my_imu.csv
python3 -m nav.drift_demo --still my_imu.csv
```

The aircraft did not move, so every meter the estimate moves is drift. The script prints the bias it found in the first 2 seconds, and the drift at 5, 10, 20, 30, 60, 90, 100 and 120 seconds, raw and with that bias removed.

**Predict first** (part 5). Then:

1. Take the printed `AccX` bias. Work out the tilt it implies: tilt in degrees is about 57 x bias / 9.81.
2. Compare the raw drift at 10 s with 1/2 x b x 100, using the combined bias of the two axes.
3. Look at the "bias removed" row at 60 s. That is with the coin still out. The remaining drift is noise and slow change in the sensor.
4. Compare the "bias removed" row at 90 s and at 100 s. The coin went in at 90.

### Step 3: fuse a velocity sensor and measure the gain (12 min)

1. Open `nav/dead_reckoning.py` and read `fuse_velocity`. Between measurements the speed estimate follows the accelerometer. At each measurement it is pulled toward the measured speed by `gain`.
2. Run the sample with three gains at two noise levels, six runs, and fill in a table of error at 30 s:

```
python3 -m nav.drift_demo --gain 0.05
python3 -m nav.drift_demo --gain 0.2
python3 -m nav.drift_demo --gain 0.8
python3 -m nav.drift_demo --gain 0.05 --flow-noise 0.5
python3 -m nav.drift_demo --gain 0.2 --flow-noise 0.5
python3 -m nav.drift_demo --gain 0.8 --flow-noise 0.5
```

3. Finish `seconds_until_drift` in `learner_exercises.py` and run:

```
LEARNER=1 python3 -m pytest tests/test_learner_exercises.py -k drift -v
python3 -m pytest tests/test_nav.py -q
```

4. Use your function: with the bias from **your own** log, how many seconds until the estimate is 5 m out, the limit in MR-6?

### Step 4: record it (3 min)

Save `my_imu.csv`, both script outputs and your table in `build-record/test-cards/m10-imu-drift/`.

### Definition of done

- `LOG_DISARMED` reads 0 again.
- Your own still log gives a **drift in meters at 10 s and at 30 s**, raw and with bias removed, written down.
- The sample table is reproduced, and the velocity sensor row at 30 s is **at least 5 times smaller** than the "bias removed" row.
- `seconds_until_drift` passes its test, and you have the number of seconds for your own aircraft against MR-6.

## 5. Predict and explain (10 min)

Before step 2, write down:

1. The raw drift of your own aircraft after 10 s standing still, in meters. (Think about how level the table is.)
2. The drift after 10 s with the first 2 seconds' bias removed.
3. Whether the estimate moves when the coin goes in, which way, and how many meters it adds in the next 10 seconds. Use your tilt ratio: extra acceleration is about 9.81 x that ratio.

Before step 3: which will change the 30 s position error more, the gain (0.05 to 0.8) or the sensor's noise (0.1 to 0.5 m/s)? Write one word and why.

Measure, compare, then explain aloud why a velocity sensor helps so much more than a better accelerometer would. Use the tutor prompt in [tutor/lesson-2.md](tutor/lesson-2.md).

## 6. Industry note (5 min)

Navigation teams write an **error budget**: a table with one row per error source (accelerometer bias, tilt, gyro bias, sensor noise, timing), the size of each, and how it grows with time. The budget says which sensor to buy before anyone buys one, and it is checked against a test like the one you just ran. NASA's Systems Engineering Handbook describes budgets of this kind under technical performance measures.

One way it could be better: budgets are usually written once, from data sheet numbers, and filed. The data sheet describes a typical unit at room temperature. A budget that is re-run from the aircraft's own still log, each season, catches the unit that has aged or the mount that has come loose. You have the script and the log. The repeat costs three minutes.

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): your drift at 10 s and 30 s, and the seconds to 5 m. One photo: the aircraft on the level surface with the coin under one leg and the ruler beside it.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [ArduPilot: Non-GPS navigation](https://ardupilot.org/copter/docs/common-non-gps-navigation-landing-page.html) (the options, and the note that low cost IMUs alone are not sufficient for estimating position)
- [ArduPilot: EKF source selection and switching](https://ardupilot.org/copter/docs/common-ekf-sources.html) (`EK3_SRC1_POSXY`, `EK3_SRC1_VELXY`, `EK3_SRC1_POSZ`, `EK3_SRC1_VELZ`, `EK3_SRC1_YAW`)
- [ArduPilot: Optical flow sensor testing and setup](https://ardupilot.org/copter/docs/common-optical-flow-sensor-setup.html) (the source values for optical flow, the rangefinder check, calibration in flight at 10 m or more)
- [ArduPilot: Optical flow sensors](https://ardupilot.org/copter/docs/common-optical-flow-sensors-landingpage.html)
- [ArduPilot: Intel RealSense T265](https://ardupilot.org/copter/docs/common-vio-tracking-camera.html) (a tracking camera used as a substitute for GPS)
- [ArduPilot Copter 4.7.3: complete parameter list](https://ardupilot.org/copter/docs/parameters-Copter-stable-V4.7.3.html) (`FLOW_TYPE`, `VISO_TYPE`, `LOG_DISARMED`, the `EK3_SRC1` values)
- [ArduPilot: onboard log messages](https://ardupilot.org/copter/docs/logmessages.html) (the IMU message: `TimeUS`, `GyrX` to `GyrZ` in rad/s, `AccX` to `AccZ` in m/s/s)
- [NASA Systems Engineering Handbook](https://www.nasa.gov/reference/systems-engineering-handbook/)

Parameter names were read at their sources on 2026-12-07. What was confirmed and what is still open is in [TO-VERIFY.md](TO-VERIFY.md).
