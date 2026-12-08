# Module 10, Lesson 1: Why forests are hard, and what a small lidar can see

**Goal:** know what makes flight among trees difficult, wire a low cost lidar rangefinder to the autopilot on the bench, and measure what it sees and misses on bark, leaves and a thin stick.

**Serves:** MR-9 (aircraft in sight, which is why this module stays out of the trees), MR-8 (the sensor's weight goes in the budget).

**You need:**

- The aircraft, props off, a charged battery, the smoke stopper
- Benewake TFmini Plus (UART version) with its cable, and the datasheet from its box
- Test lead T1 from Module 1 (JST-GH 6 position plug to six screw terminals), a small screwdriver
- Multimeter, tape measure of 8 m or longer, masking tape, a marker
- Laptop with Mission Planner or QGroundControl, USB cable
- Targets: a piece of bark or a log at least 150 mm wide, a leafy branch, a straight stick about 10 mm thick, a white wall or large white card
- A clear 7 m line indoors (a hallway) for the first pass
- `code/lidar_bench/range_error.py`

> **Safety check.** Do the power check in [SAFETY.md](../SAFETY.md) before connecting a battery. Props off.

## 1. On the job (3 min)

A forestry team wants stem counts from under the canopy. The first aircraft they try holds position well in the clearing and drifts into a trunk 30 m inside the trees: its GPS position had wandered by several meters and nothing on board could see a trunk. The team that succeeds starts by measuring, on a bench, what each sensor reports from bark, from leaves and from a twig, before anything flies.

## 2. Concept (12 min)

Over the marsh your aircraft relies on two things: a clear view of the sky, and empty air. Under trees it has neither.

![Six things that go wrong under a canopy](diagrams/l1-concept-forest-problems.svg)

**GPS degrades.** Leaves and wood weaken satellite signals, and trunks reflect them, so the receiver hears a signal that took a longer path. That is **multipath**. The position gets worse and jumps. Studies of receivers under canopy report errors that grow with how closed the canopy is.

**Clutter.** In open air, a path is a straight line. In a forest, every meter has to be checked.

**Thin branches.** A sensor sees a branch only if enough of its beam lands on it. A 10 mm twig can stop a propeller and still be invisible.

**Light.** Cameras see dark shade and bright sun patches in one frame, and the pattern moves with the wind.

**Wind.** Gusts come through gaps, and the aircraft's own downwash bounces off the ground and trunks.

**Radio shadow.** Wet wood and leaves absorb radio. The link budget you built in Module 9 loses margin with every trunk between the two antennas.

Sensors that deal with this:

| Sensor | Gives | Weak point |
| --- | --- | --- |
| **Lidar rangefinder**: times a pulse of light to one spot | One distance along one narrow beam | Sees only where it points |
| **Scanning lidar**: a rangefinder that spins | Distances all around, in one plane | Heavier, costs more, sees one height |
| **Depth camera** or **stereo camera**: two views, compared | A distance for every pixel | Needs light and texture, and a companion computer |
| **Optical flow**: a downward camera that measures how the ground slides past | Speed over the ground | Needs height from a rangefinder and a textured, lit surface |
| **Visual inertial odometry (VIO)**: camera motion fused with the IMU | Position relative to the start | Drifts slowly, fails in poor light |

Today's sensor is the first kind: the Benewake TFmini Plus. Light out, light back, one number. ArduPilot's page gives it 12 m of range indoors, 7 m outdoors and 11 g. Its beam is 3.6 degrees wide, so at 5 m the spot is about 0.3 m across.

Why this matters for the reed survey: it does not, at 60 m over a marsh. It matters for what you would build next, and Build Session B asks you to design that.

**Picture it.** Think of shining a flashlight with a narrow beam at a wall in a dark shed. The flashlight is the TFmini Plus and the lit spot is its beam, which spreads with distance: 3.6 degrees makes a spot about 0.3 m across at 5 m. Hold a pencil in the beam near the wall and it blocks only a sliver of the spot, so nearly all the light that comes back comes from the wall, and a sensor that reports one distance per pulse reports the wall, which is what happens to a 10 mm twig. Hold the pencil close to the flashlight, where the spot is small, and it blocks a much larger share and is seen. Where the picture breaks: your eyes form an image and would notice the pencil's shadow at once, while the lidar times one returning pulse and gives one number with no image at all.

## 3. Bench demo (20 min)

### Stage 1: find the pins before any power (8 min)

![TFmini Plus to the GPS2 port through test lead T1](diagrams/l1-bench-wiring-lidar.svg)

The Pixhawk 6C has one serial port left: **GPS2**, which ArduPilot calls SERIAL4. TELEM1 has the SiK radio (W7), TELEM2 the Pi (W3), TELEM3 the receiver (W8), GPS1 the GPS (W6).

Holybro's port table for GPS2: pin 1 VCC 5 V, pin 2 TX (out), pin 3 RX (in), pin 4 SCL, pin 5 SDA, pin 6 GND. Signals are 3.3 V. Pin 1 is the red wire on a Holybro cable.

The sensor's four wires, as listed in the PX4 project's documentation: **red** 5 V, **black** ground, **green** the sensor's TX (data out), **white** the sensor's RX (data in). It wants 5 V, within half a volt, and draws up to 140 mA. It has **no protection against reversed or excess voltage**.

1. Battery disconnected. Read the wire colors and the supply voltage on the datasheet that came in the box. If they differ from the paragraph above, **the datasheet wins**. Write what you read in your notebook.
2. Plug T1 into GPS2. Nothing on the terminals yet.
3. Power check. Battery on through the smoke stopper.
4. Meter on DC volts. Black probe on T1 terminal 6, red on terminal 1. Expect 4.9 V to 5.3 V. Then red on terminal 2: expect about 3.3 V (an idle TX line). If terminal 1 does not read near 5 V, stop: you have the wrong port or T1 is reversed.
5. Battery off.

### Stage 2: connect and set four parameters (8 min)

1. Battery off. Screw the sensor's wires into T1: red to terminal 1, **green to terminal 3**, white to terminal 2, black to terminal 6. Terminals 4 and 5 stay empty. Green goes to 3 because the sensor's data out must reach the autopilot's data in.
2. Power check, battery on through the smoke stopper. Connect the ground station over USB.
3. Set and write:

| Parameter | Value | Meaning |
| --- | --- | --- |
| `SERIAL4_PROTOCOL` | 9 | GPS2 port speaks to a rangefinder |
| `SERIAL4_BAUD` | 115 | 115200 bits a second |
| `RNGFND1_TYPE` | 20 | Benewake TFmini, serial |
| `RNGFND1_MIN` | 0.1 | Meters. Closest distance it reads reliably |
| `RNGFND1_MAX` | 6 | Meters. ArduPilot's outdoor value for this sensor |
| `RNGFND1_ORIENT` | 0 | Forward. The sensor will look ahead, not down |

On Copter 4.7 the two distances are in **meters**. Older guides and firmware use `RNGFND1_MIN_CM` and `RNGFND1_MAX_CM`, in centimeters.

4. Restart the autopilot. Read all six back.

### Stage 3: watch the number (4 min)

![Sensor, tape and target on a bench](diagrams/l1-build-range-test.svg)

1. In Mission Planner open the **Status** tab and find the rangefinder distance (ArduPilot's page says to look for `rangefinder1`). In QGroundControl use the MAVLink Inspector and the `DISTANCE_SENSOR` message.
2. Point the sensor at the wall. Move your hand through the beam at 1 m. Then hold the 10 mm stick in the beam at 1 m. **Write down what you expect before each one.**

## 4. Build task (35 min)

You are making the sensor's data sheet for your own use: reading against tape, on the surfaces a forest is made of.

### Step 1: lay out the range (5 min)

1. Tape the sensor to the bench edge or a box, lens level, pointing down the hallway. Mark the floor under the **front face** of the sensor: that is zero.
2. Lay the tape measure from zero along the beam. Mark 0.5 m, 1 m, 2 m, 4 m and 6 m with masking tape.

### Step 2: four surfaces, five distances, five readings (22 min)

For each surface, at each mark, hold the target square to the beam at lens height, wait 2 seconds, and write down the reading. Take it away and put it back for each of the five readings.

| Surface | How to hold it |
| --- | --- |
| White wall or card | Flat, filling the beam |
| Bark | The log or bark piece, rough side to the sensor |
| Leaves | The leafy branch, thickest part in the beam |
| Thin stick | Upright, centered by eye in the beam, nothing within 2 m behind it but the far wall |

Type the readings into `my_readings.csv`:

```
surface,tape_m,lidar_m
bark,1.00,1.02
thin stick,2.00,
```

Leave `lidar_m` empty when the status showed no reading. If the sensor reported the wall behind the target, type what it reported: that is a wrong answer and should count as one.

**Predict first** (part 5), then run:

```
cd module-10-forest-autonomy/code
python3 -m lidar_bench.range_error my_readings.csv
```

Try `lidar_bench/sample_readings.csv` first to see the output. Those numbers are made up.

### Step 3: outdoors, once (5 min)

Carry the aircraft and the white card outside in daylight. Read the card at 2 m, 4 m and 6 m. Sunlight contains the same infrared the sensor uses, so expect a shorter range. Add the rows with the surface name `white card outdoors`.

### Step 4: record it (3 min)

Save the CSV and the script output in `build-record/test-cards/m10-lidar-range/`. Weigh the sensor with its cable and write the weight on your weight and balance sheet as a planned addition. Battery off.

### Definition of done

- All six parameters read back correctly **after** a restart.
- The CSV has **100 rows or more**: four surfaces, five distances, five readings each, plus the outdoor rows.
- You have written, in meters, the **usable range of each surface** from the script, and the **mean error on bark at 2 m**.
- You have written the largest distance at which the 10 mm stick was read at all. It may be zero.

## 5. Predict and explain (10 min)

Before running the script, write down:

1. The mean error on bark at 2 m, in centimeters, with its sign.
2. The usable range on leaves compared with bark: longer, the same or shorter, and by roughly how much.
3. The farthest mark at which the stick is read correctly 4 times in 5.
4. The diameter of the beam's spot at 4 m, from the 3.6 degree beam width. Then say what fraction of that spot a 10 mm stick covers.

Measure, compare, then explain aloud what this sensor would and would not protect an aircraft from among trees. Use the tutor prompt in [tutor/lesson-1.md](tutor/lesson-1.md).

## 6. Industry note (5 min)

Teams that fit obstacle sensors do not rely on the maker's range figure. That figure is measured on a standard target, usually one that reflects 90% of the light. Dark bark reflects far less. The PX4 documentation for this sensor family gives 12 m at 90% reflectivity and 4 m at 10% for the TFmini Plus. A team characterizes each sensor on the real surfaces of its mission and keeps the table with the aircraft's records, as you did for the GPS in Module 2.

One way it could be better: such tables usually record the mean error and stop. For avoidance, the number that matters is the **miss rate**: how often the sensor returned nothing, or returned the thing behind. A sensor that is accurate to 2 cm when it answers and silent one time in five is a different sensor. Your table has a "missed" column. Keep it.

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): the usable range on bark and on the stick, and what surprised you. One photo: the sensor on T1 with the tape measure and the bark target in frame.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [ArduPilot: Benewake TFmini and TFmini Plus lidar](https://ardupilot.org/copter/docs/common-benewake-tfmini-lidar.html) (range, weight, serial parameters, `RNGFND1_TYPE` 20, `RNGFND1_MAX` 6 outdoors, where to read the distance)
- [ArduPilot: Rangefinders](https://ardupilot.org/copter/docs/common-rangefinder-landingpage.html) and [RangeFinders Setup Overview](https://ardupilot.org/copter/docs/common-rangefinder-setup.html) (`RNGFND1_ORIENT`, the warning about `RNGFNDx_MAX`, restart after a type change)
- [ArduPilot Copter 4.7.3: complete parameter list](https://ardupilot.org/copter/docs/parameters-Copter-stable-V4.7.3.html) (`SERIAL4_PROTOCOL` 9, `SERIAL4_BAUD` 115, `RNGFND1_TYPE`, `RNGFND1_MIN` and `RNGFND1_MAX` in meters, `RNGFND1_ORIENT` 0 forward and 25 down)
- [ArduPilot: Pixhawk 6C](https://ardupilot.org/copter/docs/common-holybro-pixhawk6C.html) (SERIAL4 is UART8, GPS2)
- [Holybro: Pixhawk 6C ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) (GPS2 pinout and voltages)
- [PX4 documentation: Benewake TFmini LiDAR](https://github.com/PX4/PX4-Autopilot/blob/main/docs/en/sensor/tfmini.md) (TFmini Plus wire colors, 5 V supply, current, beam width, accuracy, range at 90% and 10% reflectivity, no reverse polarity protection)
- [ArduPilot: Optical flow sensors](https://ardupilot.org/copter/docs/common-optical-flow-sensors-landingpage.html), [Intel RealSense depth camera](https://ardupilot.org/copter/docs/common-realsense-depth-camera.html), [Intel RealSense T265](https://ardupilot.org/copter/docs/common-vio-tracking-camera.html) (what each sensor type gives and needs)
- [The effects of nearby trees on the positional accuracy of GNSS receivers in a forest environment](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10016660/) and [Static positioning under tree canopy using low-cost GNSS receivers](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10056071/) (GPS under canopy. Read as search summaries only)
- [14 CFR 107.31, visual line of sight](https://www.ecfr.gov/current/title-14/section-107.31)

Parameter names and port facts were read at their sources on 2026-12-07. What was confirmed, and what was read only as a search summary, is in [TO-VERIFY.md](TO-VERIFY.md).
