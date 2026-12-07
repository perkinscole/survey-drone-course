# Module 2: Sensing and payloads

Weeks 3 to 4. Six sessions of 90 minutes.

**The gap this module closes:** the payload is the reason the aircraft flies. Choosing and integrating it is the core of field robotics.

## Outcome

You can choose and integrate sensors for a mission. Concretely, at the end you can:

- Say what each position sensor on the aircraft contributes and how wrong it can be, with your own measurements.
- Work out ground sample distance, footprint, exposure limit and trigger distance from the mission requirements, and confirm each on the bench.
- Read signal strength on a radio link and place antennas so they do not block each other.
- Wire a companion computer to an autopilot and prove the link works in both directions.
- Find a payload fault by measurement and logs.

## What gets built

**A payload that logs position-stamped survey data.** In this module the payload is the electronics and software on a temporary plate: Raspberry Pi 4, Camera Module 3 pointing down, the 5 V BEC, wire W3 to the Pixhawk 6C on TELEM2. The pod structure that holds them is made in Module 3.

The software is `code/payload_logger/`. Module 4 runs it against the simulator, Module 6 processes its CSV file, and Module 7 rebuilds it on F Prime. Its [README](code/payload_logger/README.md) documents every CSV column.

## State at the start

Module 1 finished the power distribution and the harness. W2 (payload power, with fuse F1 and the BEC) and W3 (TELEM2 to the Pi) are built, labeled and continuity checked, and both end at plug P-PI on the Pi header. The autopilot powers up on the bench with props off.

The full autopilot setup is Module 4. This module does only what the payload needs: ArduPilot Copter firmware loaded, a ground station connected over USB, and two parameters set on TELEM2.

## Session order

| Session | File | What you do |
| --- | --- | --- |
| 1 | [Lesson 1: Where am I](lesson-1-position-sensors.md) | Watch the accelerometer, gyroscope, barometer and GPS live. Measure GPS scatter over 10 minutes against MR-6 |
| 2 | [Lesson 2: Cameras](lesson-2-cameras.md) | Ground sample distance, motion blur, focus and exposure on the Camera Module 3. Thermal imaging as a decision |
| 3 | [Build Session A](build-session-a.md) | Mount the Pi and camera on the temporary plate, lock focus and exposure, scaled walking test |
| 4 | [Lesson 3: Radio](lesson-3-radio-telemetry.md) | Signal strength against distance and antenna direction. Wildlife tag tracking as a concept. Antenna placement |
| 5 | [Lesson 4: The logger](lesson-4-position-stamped-logging.md) | MAVLink to the Pi over W3, distance trigger, GPS time, systemd service |
| 6 | [Build Session B](build-session-b.md) | **Fault hunt** on the payload, then a walk test checked against MR-5 and MR-6 |

Each lesson has a tutor prompt in [tutor/](tutor/). Paste it into an AI assistant for the Predict and explain step.

## Mission requirements this module serves

| ID | How |
| --- | --- |
| MR-1, MR-2 | Lesson 2: the camera resolves a reed stand 2 m across with 3 cm or better per pixel from 60 m |
| MR-3 | Lessons 1 and 2: height comes from the barometer and GPS, and sets the pixel size on the ground |
| MR-5 | Lesson 4: the trigger distance gives 75% forward overlap |
| MR-6 | Lessons 1 and 4: every photo gets latitude, longitude, height and time, with 5 m or less of position error |
| MR-8 | Build Session A: the payload is weighed for the Module 3 weight budget |
| MR-11 | Lesson 3: the Remote ID module is placed where it can broadcast |

## You need

From PARTS.md: Raspberry Pi 4 Model B (2 GB), Camera Module 3 (standard lens) and its ribbon cable (W4), microSD card, the 5 V BEC already on W2, SiK radio pair, ExpressLRS receiver, Remote ID module.

From Module 1: the aircraft with W1 to W9 as built (W5 is retired), the multimeter, the smoke stopper, a charged battery, your drawings.

Also:

- Laptop with Mission Planner (Windows) or QGroundControl, and a USB cable for the Pixhawk 6C.
- A way to work on the Pi: Wi-Fi and SSH from the laptop is easiest. A monitor and keyboard also work.
- Tape measure (5 m or longer), a 300 mm ruler, masking tape.
- A flat scrap plate about 150 x 100 mm (3 mm plywood, acrylic or a printed plate), four M2.5 standoffs for the Pi, zip ties.
- For Build Session B: a 30 m tape or a measuring wheel, a place with a straight 100 m line you may walk, a weak USB charger and a long thin USB-C cable.

## Code in this module

| Folder | What | Tests |
| --- | --- | --- |
| [code/payload_logger/](code/payload_logger/README.md) | The logger package, the log checker, the fault planter, the systemd unit | `python -m pytest` in that folder. 36 pass, 4 learner exercises skipped |
| [code/sensor_bench/](code/sensor_bench/gps_scatter.py) | `gps_scatter.py` for Lesson 1 | `python -m pytest` in that folder. 3 pass |

Everything except the real camera and the real serial port runs on a laptop. See [code/README.md](code/README.md).

## Definition of done for the module

All of these, each with its evidence in `build-record/`:

1. **Sensor baseline.** A 10 minute GPS scatter record with 95% of samples inside 5 m (MR-6), and a barometer drift number.
2. **Camera math confirmed.** A photo of a ruler at 2.00 m where the measured pixel count is within 5% of your prediction.
3. **Camera locked.** Lens position, exposure time and gain written in `config.py`, with exposure at or under your one pixel blur limit. `LEARNER=1 python -m pytest tests/test_learner_exercises.py` passes.
4. **Antennas placed.** Positions and distances on the drawing. Turning the payload on changes the GPS satellite count by 2 or fewer and the SiK noise reading by 10 counts or fewer.
5. **Link proven both ways.** `tools/link_check.py` prints both PASS lines.
6. **Service runs unattended.** After a power cycle with no keyboard touched, a new `run_NNN` folder appears with photos and a CSV.
7. **Faults found.** Four hardware faults and two blind software faults found by measurement and logs, each written up in the fault table.
8. **Walk test passes.** `tools/check_log.py` on a real walk along a measured 100 m line reports PASS for MR-5 and MR-6, including the position error line.

## Other files

- [PHOTOS-NEEDED.md](PHOTOS-NEEDED.md): the photos to take for the build record and videos.
- [TO-VERIFY.md](TO-VERIFY.md): what was checked at its source on 2026-12-06, what was corrected, and what is still open, with the lesson step that covers each open item.
