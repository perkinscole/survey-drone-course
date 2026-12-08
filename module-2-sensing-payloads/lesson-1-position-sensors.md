# Module 2, Lesson 1: How an aircraft knows where it is

**Goal:** see what each position sensor reports, measure how far the GPS wanders at a fixed point, and set up the autopilot port the payload will use.

**Serves:** MR-6 (every photo stamped with position, 5 m or less of error), MR-3 (survey height 60 m).

**You need:**

- The aircraft from Module 1, props off, with the M10 GPS on its mast (W6)
- Laptop with Mission Planner or QGroundControl, and a USB cable for the Pixhawk 6C
- A spot outdoors with open sky where the aircraft can sit still for 15 minutes
- Tape measure, masking tape, notebook
- `code/sensor_bench/gps_scatter.py`

> **Safety check.** Do the power check in [SAFETY.md](../SAFETY.md) before connecting a battery. Props off.

No battery is needed today. USB from the laptop runs the autopilot and the GPS. Leave the battery disconnected.

## 1. On the job (3 min)

A survey crew comes back with 180 photos and a map that will not line up with last year's. The camera worked. The position stamps were 9 m off because the GPS sat next to a noisy cable and nobody had measured what "normal" looked like for that aircraft. A team that keeps a baseline for each sensor finds this in a minute. A team without one argues about it for a week.

## 2. Concept (12 min)

No single sensor tells the aircraft where it is. Four imperfect ones do it together.

![Four sensors feed one estimate](diagrams/l1-concept-position-sensors.svg)

**Accelerometer.** Measures push along three axes, including the steady push of gravity. Sitting level, it reads about 1 g on one axis. That tells the aircraft which way is down.

**Gyroscope.** Measures how fast the aircraft is turning about each axis. Still on the bench, it reads close to zero. Together the accelerometer and gyroscope are called the IMU (inertial measurement unit). They are fast, hundreds of readings a second, but adding up their readings to get position goes wrong within seconds. Small errors pile up. This is **drift**.

**Barometer.** Measures air pressure. Pressure falls as you climb, by about 12 pascals for each meter near sea level, so pressure gives height. It is smooth from second to second, but the weather moves it over minutes.

**GPS.** A radio receiver that works out its position from satellite signals. It does not drift, but each fix lands a little away from the last one. This is **scatter**. The receiver reports a **fix type** (3 means a full 3D position), a satellite count, and **HDOP** (horizontal dilution of precision), a number that says how well the satellites are spread across the sky. Lower is better. Under 1.5 is good.

**The estimator.** The autopilot runs a filter (ArduPilot's is called EKF3) that blends all of them. It leans on the IMU from moment to moment and uses the GPS and barometer to pull the slow drift back. Its output is the position your photos will be stamped with.

Two words to keep apart:

- **Scatter**, or precision: how tightly repeated readings cluster.
- **Accuracy**: how far the middle of the cluster is from the truth.

Today you measure scatter. Build Session B checks accuracy against a line you measure yourself.

Why it matters for the reed survey: MR-6 allows 5 m of position error. A stand is 2 m or more across. If stamps are good to a few meters, a stand found in a photo can be found again on foot from the bank, and next year's map can be laid over this year's.

**Picture it.** Think of walking across a dark field by counting your steps, with a lighthouse you can glimpse through fog once a second. Counting steps is the IMU: fast and smooth, but each small error adds to the last, so after a minute you are well off line, and that is drift. Each glimpse of the lighthouse is a GPS fix: it never gets worse with time, but the fog shifts it a little each time, and that is scatter. You are the estimator, walking on step counts between glimpses and using the glimpses to pull your count back. Where the picture breaks: you weigh the two by feel, while EKF3 weighs each sensor by a number for its expected error, and real GPS error also wanders slowly, which is the accuracy question and not the scatter you measure today.

## 3. Bench demo (20 min)

### Stage 1: connect over USB (5 min)

![Autopilot on USB power](diagrams/l1-bench-usb-setup.svg)

1. Confirm the battery is disconnected and props are off.
2. Plug the USB cable into the Pixhawk 6C and the laptop. The autopilot starts up.
3. In the ground station, pick the autopilot's port and connect. In Mission Planner use the port list at the top right, then **Connect**.
4. Open the list of live values. In Mission Planner it is the **Status** tab under the artificial horizon on the Flight Data screen. In QGroundControl use the MAVLink Inspector.

If the autopilot does not run ArduPilot Copter yet, do build task step 1 first.

### Stage 2: move it by hand (10 min)

![Axes of the aircraft](diagrams/l1-bench-axes.svg)

Find the accelerometer values (Mission Planner names them `ax`, `ay`, `az`) and the gyroscope values (`gx`, `gy`, `gz`). For each step, **write your prediction first**, then do it.

| Step | Predict | Then watch |
| --- | --- | --- |
| Aircraft level on the bench | Which accelerometer axis shows about 1 g (about 1000 in thousandths of g)? What do the gyros show? | |
| Stand it on its nose, hold still | Which axis shows 1 g now? What sign? | |
| Roll it slowly to the right and stop | Which gyro value moves? What does it read after you stop? | |
| Spin it flat on the bench, half a turn in 2 seconds | Which gyro value moves? Does any accelerometer value change? | |

The last row is the one to think about. A gyro reads only while turning. An accelerometer cannot tell a flat spin from sitting still.

### Stage 3: lift it (5 min)

1. Find the barometer pressure (`press_abs`, in hectopascals: 1 hPa is 100 pascals) and the altitude value.
2. Put the aircraft on the floor. Write down both.
3. Lift it onto the bench. Measure the lift with the tape. Write down both again.
4. Open and close the room door sharply, or blow gently across the autopilot. Watch the altitude.

At 12 pascals a meter, a 0.75 m lift is about 9 pascals, or 0.09 hPa. You will see that the reading is noisy at that scale. Moving air shifts it as much as the lift does.

## 4. Build task (35 min)

Two things go into the build record today: the autopilot port settings for the payload, and a GPS and barometer baseline for this aircraft.

### Step 1: firmware and the TELEM2 port (10 min)

1. Holybro ships the Pixhawk 6C with PX4 firmware, so unless you have already loaded ArduPilot Copter, load the current stable release now (Copter 4.7.3 on 2026-12-06). In Mission Planner: **Setup**, **Install Firmware**, pick the quadcopter icon, and follow the prompts until it says the upload is done. Frame setup and calibration are Module 4. Do not do them now.
2. Connect, and open the full parameter list.
3. Set these two parameters, then write them to the autopilot:

| Parameter | Value | Meaning |
| --- | --- | --- |
| `SERIAL2_PROTOCOL` | 2 | TELEM2 speaks MAVLink 2. This is the default, so confirm it |
| `SERIAL2_BAUD` | 921 | 921600 bits a second. The parameter holds the rate in thousands |

On the Pixhawk 6C, ArduPilot's SERIAL2 is the TELEM2 connector. That is where W3 plugs in.

4. Restart the autopilot (unplug USB, wait 5 seconds, plug in). Connect again and read both parameters back.
5. Write both values, the firmware version shown by the ground station, and today's date in `build-record/parameters/autopilot-parameters.md`.

### Step 2: ten minutes of GPS at a fixed point (20 min)

![Scatter around the mean](diagrams/l1-build-scatter.svg)

1. Carry the aircraft and laptop outside, to open sky, at least 5 m from walls, cars and metal fences. Put the aircraft on a box or the ground. Mark the spot with tape.
2. Connect. Wait for a 3D fix. Write down the satellite count and HDOP.
3. **Predict** (see part 5) before you start the clock.
4. Record for 10 minutes without touching the aircraft. Use one of these:
   - Mission Planner saves a telemetry log (a `.tlog` file) for every connection. Note the time you start.
   - Or write down latitude and longitude every 30 seconds in a CSV file with a header line `lat,lon`. Twenty rows.
5. At the start and the end, write down the barometer altitude. The aircraft has not moved, so any change is barometer drift.
6. Run the script:

```
cd module-2-sensing-payloads/code/sensor_bench
python gps_scatter.py path/to/your.tlog
```

or `python gps_scatter.py notes.csv`. It prints the mean position, the distance 95% of samples are inside, and the largest.

To check the script by hand at about 42 degrees north: 0.00001 degrees of latitude is 1.11 m, and 0.00001 degrees of longitude is 0.82 m.

### Step 3: record it (5 min)

In `build-record/test-cards/sensor-baseline.md` write: date, place, sky view, satellites and HDOP at start and end, the three scatter numbers, and the barometer drift in meters over 10 minutes.

### Definition of done

- `SERIAL2_PROTOCOL` reads 2 and `SERIAL2_BAUD` reads 921 **after** a restart.
- The GPS scatter record exists, and **95% of samples are within 5 m of the mean** (MR-6). If not, move to a more open spot and repeat. If it still fails, stop and find out why before Lesson 4.
- The barometer drift over 10 minutes is written down as a number in meters.

## 5. Predict and explain (10 min)

Before the 10 minute recording, write down:

1. The distance from the mean that 95% of GPS samples will fall inside, in meters.
2. How much the barometer altitude will change over 10 minutes, in meters.
3. Whether the autopilot's fused position (`GLOBAL_POSITION_INT`) will scatter more or less than the raw GPS (`GPS_RAW_INT`). If you recorded a `.tlog`, test it: run the script again with `--message GLOBAL_POSITION_INT`.

Measure, compare, then explain aloud how the aircraft knows where it is, as if to the river group that will use the map. Use the tutor prompt in [tutor/lesson-1.md](tutor/lesson-1.md).

## 6. Industry note (5 min)

Aerospace shops keep a **calibration record** for every measuring device and sensor: serial number, date, what it was compared against, the reading found and the reading left. The general requirements are in ISO/IEC 17025, the standard for testing and calibration laboratories. A sensor with no record is treated as unknown, however new it is.

One way it could be better: many records hold only "pass" and a date. The raw data that produced the pass is thrown away, so nobody can see a sensor slowly getting worse. You kept the log file and the script that reduced it. Keep doing that. Next month, a second 10 minute record laid next to this one tells you more than two ticks in a box.

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): what you measured, what surprised you. One photo: the aircraft at its taped outdoor spot with the laptop showing the fix.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [ArduPilot: Extended Kalman Filter overview](https://ardupilot.org/copter/docs/common-apm-navigation-extended-kalman-filter-overview.html) (EKF3 is the default estimator and what it fuses)
- [ArduPilot: Communicating with Raspberry Pi via MAVLink](https://ardupilot.org/dev/docs/raspberry-pi-via-mavlink.html) (`SERIAL2_PROTOCOL` = 2, `SERIAL2_BAUD` = 921)
- [ArduPilot Copter 4.7.3: complete parameter list](https://ardupilot.org/copter/docs/parameters-Copter-stable-V4.7.3.html) (`SERIAL2_PROTOCOL`, `SERIAL2_BAUD` values)
- [ArduPilot: Pixhawk 6C](https://ardupilot.org/copter/docs/common-holybro-pixhawk6C.html) (SERIAL2 is TELEM2)
- [ArduPilot: Loading firmware](https://ardupilot.org/copter/docs/common-loading-firmware-onto-pixhawk.html)
- [Mission Planner: Flight Data screen](https://ardupilot.org/planner/docs/mission-planner-flight-data.html) (Status tab)
- [MAVLink common messages](https://mavlink.io/en/messages/common.html) (`GLOBAL_POSITION_INT`, `GPS_RAW_INT`, `RAW_IMU`, `SCALED_PRESSURE`)
- [GPS.gov: GPS accuracy](https://www.gps.gov/systems/gps/performance/accuracy/)
- [ISO/IEC 17025, General requirements for the competence of testing and calibration laboratories](https://www.iso.org/standard/66912.html)

The facts in this session were checked at their sources on 2026-12-06. What was confirmed and the few items still open are in [TO-VERIFY.md](TO-VERIFY.md).
