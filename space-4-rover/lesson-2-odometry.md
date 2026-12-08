# Space 4, Lesson 2: Sensing, and knowing where you are

**Goal:** give the rover its senses (wheel encoders, a distance sensor, a gyro), turn encoder ticks into a position in code, and measure how far that position drifts from the truth around a 4 m square.

**Serves:** the Space 4 mission. On every sol the only position you will have is the one the rover works out for itself. Today you find out how much to trust it.

**You need:**

- The rover from Lesson 1, wheels turning the right way, on its block
- Two encoder discs, two photo interrupters with cables, two 4 pin terminal blocks
- The ultrasonic sensor, the IMU board, the INA219, both STEMMA QT cables, foam tape
- Tape measure, masking tape, a marker, a hard flat wall or box
- `rover_config.json` from Lesson 1
- Laptop and Pi with this module's [code/](code/README.md)

> **Safety check.** Wheels off the ground for the first power-up after any wiring change. Motor pack switch off before you move a wire. Nothing on the bench above 24 V DC: the highest voltage here is about 5.6 V.

**Wiring rule for today. Read it twice.** The photo interrupters need 5 V to run, from Pi pin 2. Their output wire is **open collector**: it can only connect the line to ground, and something else must pull the line up. The Pi pulls it up to 3.3 V inside itself. **Never add a resistor from an encoder output to 5 V. A Pi input pin that sees 5 V can be destroyed.** The ultrasonic sensor is powered from 3.3 V (pin 17) for the same reason: its echo pin then never rises above 3.3 V.

## 1. On the job (3 min)

The Opportunity rover was once commanded to drive 90 m across a stretch of soft sand. Its wheels turned and its encoders counted. A NASA rover driver tells what happened: the encoders read "as if the wheels are turning, turning, but actually could just be digging deeper into the same spot", and for about 50 m of that 90 m drive the rover was digging itself in. The place was named Purgatory. Wheel counts said the rover was moving. It was not. Every position a rover reports is an estimate, and the engineer's job is to know its error.

## 2. Concept (12 min)

An **encoder** is a sensor that counts wheel rotation. Yours is a slotted disc on the motor shaft and a **photo interrupter**: a light and a detector facing each other across a gap. Each slot that passes is one **tick**.

**Ticks to distance:**

**distance = ticks / N x π x D**

- **ticks** is what you counted. Double the ticks, double the distance.
- **N** is ticks per full turn of the wheel: the number of slots. Twice the slots gives half the distance per tick.
- **π x D** is the wheel's circumference: how far the rover rolls in one turn. **D** is the wheel diameter in meters. A wheel 5% bigger than you think makes every distance 5% short.

Sanity check: 20 slots and a 0.063 m wheel give 0.198 m per turn and **about 1 cm per tick**. One meter is 101 ticks.

**Dead reckoning** is working out where you are from where you started and how you have moved, with no outside fix. The code does it in small steps. Each step takes the distance each side rolled, dL and dR:

- distance moved: d = (dL + dR) / 2
- heading change: (dR - dL) / W, where **W** is the track width

then moves the position d along the current heading.

![Dead reckoning](diagrams/l2-concept-dead-reckoning.svg)

**Drift** is the gap between the believed position and the true one. It has three sources here:

1. **Scale.** D or N is wrong. The error is a fixed percentage of distance.
2. **Slip.** A wheel turns without moving the rover. The encoder cannot know.
3. **Heading.** The worst one. A heading wrong by 5 degrees puts you 9 cm off after 1 m and 87 cm off after 10 m. On a skid-steer rover the wheels scrub sideways in a turn, so it turns less than the encoders imply. The ratio is the **turn scrub**.

A **gyro** measures turn rate directly, in degrees per second. Adding up rate x time gives heading without trusting the wheels. Its weakness is **bias**: it reads a small rate when still, so heading creeps with time.

The **distance sensor** sends a burst of sound and times the echo: range = speed of sound x time / 2.

These encoders cannot tell forward from backward. The software assumes each wheel turns the way it was commanded.

**Picture it.** Cross a dark room by counting your steps. The count is the ticks, your stride length is π x D / N, and the turns you make by feel are the heading. If your stride is shorter than you think you stop short by a fixed share of the distance. If your first turn is a little off you miss the far door by more the farther you walk. Where the picture breaks: your hand finds the wall and corrects you, while the rover's count is never corrected by anything until someone sends it a fix.

## 3. Bench demo (20 min)

![Sensor wiring](diagrams/l2-bench-sensor-wiring.svg)

Motor pack OFF, Pi shut down (`sudo shutdown now`, then unplug) while you wire. Add every wire to `wiring.md`.

### Stage 1: encoders (10 min)

1. Snap a disc onto the inner end of the shaft of the left front motor (M1) and the right front motor (M3). **Count the slots** on one disc and write the number down.
2. Fix each interrupter with foam tape so the disc's rim runs through the middle of the 5 mm gap without touching.
3. Clamp each interrupter's four wires in a terminal block on the breadboard. Colors are from Adafruit's page for this part. Check them against the part's own label or datasheet before you trust them:

| Wire | Color | From | To |
| --- | --- | --- | --- |
| E1, E5 | brown | each interrupter, VCC | Pi pin 2 (5V) |
| E2, E6 | pink | each interrupter, L | Pi pin 2 (5V) |
| E3, E7 | blue | each interrupter, ground | Pi pin 6 (GND) |
| E4 | black | left interrupter, output | Pi pin 18 (GPIO24) |
| E8 | black | right interrupter, output | Pi pin 22 (GPIO25) |

4. Power the Pi. Run `tools/checkout.py encoders` and turn the left front wheel **exactly one turn** by hand. The left count should rise by your slot count, and the right by zero. Repeat for the right. The red light on each interrupter shows it switching.
5. Type the slot count into `rover_config.json` as `ticks_per_rev`.

### Stage 2: distance sensor, gyro, power monitor (10 min)

| Wire | Color | From | To |
| --- | --- | --- | --- |
| S1 | red | sensor VCC | Pi pin 17 (3V3) |
| S2 | white | sensor Trig | Pi pin 12 (GPIO18) |
| S3 | gray | sensor Echo | Pi pin 7 (GPIO4) |
| S4 | black | sensor GND | Pi pin 14 (GND) |
| Q1 to Q4 | red, blue, yellow, black | IMU, by the QT cable | Pi pins 1 (3V3), 3 (SDA), 5 (SCL), 9 (GND) |

Read the four names printed on the sensor before you connect it. Fix the IMU flat on the deck near the middle, and join the INA219 to it with the short QT cable.

1. Sensor facing a wall at 0.30 m, 0.60 m and 1.00 m by tape measure. `checkout.py sonar` at each. Write down what it reads.
2. Point it at a cushion, then at the wall at 45 degrees. Write down what changes.
3. `checkout.py imu` with the rover still. The gyro figure is its **bias** in degrees per second. Then tilt the rover nose-up by hand and watch `tilt`. The same line shows the motor pack voltage with the switch on.

## 4. Build task (35 min)

### Step 1: the odometry code and its tests (8 min)

On the laptop:

```
cd space-4-rover/code
python3 -m pytest -q tests/test_odometry_sim.py
```

Read `roverlab/odometry.py`. It is 90 lines. `step_pose` is the whole of dead reckoning. Then write `ticks_for_distance` in `learner_exercises.py` and run `LEARNER=1 python3 -m pytest tests/test_learner_exercises.py -k lesson_2`.

Now see drift before you meet it:

```
python3 tools/square.py
python3 tools/square.py --no-gyro
python3 tools/square.py --no-gyro --believed-scrub 1.0
```

In the third run the rover reports that it is home, and the simulated truth is about 2 m away. The simulator's numbers are placeholders. Yours come next.

### Step 2: calibrate distance (8 min)

1. Tape a start line and a mark 2.00 m ahead. Rover's front edge on the start line.
2. On the Pi, make a file `two_m.seq` containing `SEQ 1`, `DRIVE 2.0`, `END`, and run `tools/run_sequence.py two_m.seq --rover`.
3. Measure how far the front edge really went. If it went 2.10 m, the wheel is effectively 5% larger than your ruler said: multiply `wheel_diameter_m` by 2.10 / 2.00. Repeat until the error is under 2 cm.

### Step 3: calibrate turning (7 min)

1. Set `"use_gyro": false` in `rover_config.json`. Tape an arrow on the deck and a matching line on the floor.
2. Run a sequence with `TURN 360`. Measure the angle the rover really turned, with a protractor or by eye against the tape to the nearest 10 degrees.
3. `turn_scrub` = real angle / 360 x the old `turn_scrub` value. Save it and repeat once.
4. Set `"use_gyro": true` and run `TURN 360` again. Write down the real angle.

### Step 4: the square (12 min)

![The square](diagrams/l2-build-square.svg)

Tape a cross on the floor. Rover's center over it, pointing along a taped line. Run each of these and **measure from the cross to the rover's center** after each:

| Run | Settings | Rover reports (x, y) | Closing error by tape (m) | Percent of 4 m |
| --- | --- | --- | --- | --- |
| 1 | `use_gyro` false, `turn_scrub` 1.0 | | | |
| 2 | `use_gyro` false, your `turn_scrub` | | | |
| 3 | `use_gyro` true | | | |

```
~/rover-venv/bin/python tools/square.py --rover
```

Leave the configuration on the best of the three.

### Definition of done

- One hand turn of each front wheel gives exactly your slot count on that side and zero on the other.
- Sonar readings at 0.30, 0.60 and 1.00 m are written beside the tape distances.
- A commanded 2.0 m drive lands **within 2 cm** of 2.00 m by tape.
- The table has **three closing errors in meters**, and the best is under **0.40 m** (10% of the 4 m driven). If it is not, the table has a written reason and the turn calibration was repeated.
- `build-record/rover/odometry.md` holds the slot count, the calibrated wheel diameter, the turn scrub, the gyro bias and the table.
- 55 tests pass, and the Lesson 2 learner test passes.

## 5. Predict and explain (10 min)

**The prediction.** Before Step 4, write the closing error you expect for each of the three runs, in meters, and which run will be worst. Base it on what Step 3 showed: if a commanded 360 turned out to be 220 degrees, each 90 degree corner of run 1 will be about 55 degrees.

After measuring:

1. Run 1 and run 2 used the same sensors. What changed, and why did the rover's own report not change?
2. Your gyro bias from Stage 2, in degrees per second, times the seconds a square takes: how many degrees is that? Is it a large part of your run 3 error?
3. The rover reported a position near (0, 0) every time. What does that tell you about using the report alone to judge the navigation?

Then explain "distance = ticks / N x π x D" aloud, and say what each kind of drift does to the square. Use the tutor prompt in [tutor/lesson-2.md](tutor/lesson-2.md).

## 6. Industry note (5 min)

Mars rovers do not trust wheel counts either. After Opportunity dug in, the teams came to rely on **visual odometry**: the rover takes a picture, drives, takes another, tracks the same rocks in both, and works out how far it really moved. A NASA rover driver describes it exactly that way, and says that on earlier rovers the image processing was slow enough to cost driving time, so Perseverance was given a second computer just for it. The paper on Curiosity's traction control notes a side benefit of reduced slip in some sandy terrain.

One way it could be better: a check that does not depend on the terrain having features to track. Your rover has a cheap version of an independent check already. The gyro and the encoders measure turning in two unrelated ways, and when they disagree by a lot, something is wrong. Lesson 4 turns that disagreement into a fault monitor.

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): slot count, calibrated wheel diameter, turn scrub, and the three closing errors. One photo: the rover at the end of run 3 with the tape measure laid from the cross to its center.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [NASA JPL podcast: How to Drive a Mars Rover](https://www.nasa.gov/podcasts/on-a-mission/how-to-drive-a-mars-rover-s4e8/) (Opportunity at Purgatory, encoders reading while the wheels dug in, visual odometry, the second computer on Perseverance)
- [Maimone and others, Traction Control Design and Integration Onboard the Mars Science Laboratory Curiosity Rover, NASA NTRS 20210007638](https://ntrs.nasa.gov/citations/20210007638) (abstract: reduced slip in some sandy terrain)
- [Adafruit: TT Motor Encoder, pack of 2](https://www.adafruit.com/product/3782) (snaps on the end opposite the wheel, speed but not direction)
- [Adafruit: T-Slot Photo Interrupter with 1 Meter Cable](https://www.adafruit.com/product/3985) (supply of at least 5 V, open collector output, wire colors, 5 mm gap, red indicator)
- [Adafruit: Ultrasonic Distance Sensor, 3V or 5V, HC-SR04 compatible](https://www.adafruit.com/product/4007) (3 V operation with the logic level matching, 2 cm to 450 cm, about 15 degrees each side)
- [Adafruit: LSM6DSOX 6 DoF Accelerometer and Gyroscope](https://www.adafruit.com/product/4438) and [INA219 High Side DC Current Sensor](https://www.adafruit.com/product/904)
- [gpiozero source: DistanceSensor and pin data](https://github.com/gpiozero/gpiozero) (a 3.3 V tolerant sensor needs no voltage divider, header pin numbers)

The drift numbers in part 2 are arithmetic, checked in code.
