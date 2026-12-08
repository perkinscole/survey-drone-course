# Module 10, Lesson 3: Avoidance on the real autopilot

**Goal:** turn the rangefinder into a proximity sensor, set up ArduPilot's simple avoidance with props off, prove the sensing on a cart, and then, if you are legal to fly, let the autopilot stop the aircraft short of one soft panel in an open field.

**Serves:** MR-8 (the sensor is weighed in), MR-9, MR-10 and MR-11 (where and whether the test may be flown).

**You need:**

- The aircraft, a charged battery, smoke stopper, multimeter, your radio transmitter
- TFmini Plus, test lead T1, and for W10: four pre-crimped JST-GH leads (red, yellow, green, black), one 6 position JST-GH housing, soldering iron, heat shrink, labels
- A mount for the sensor (printed clip, or foam tape and two zip ties), kitchen scale
- Laptop with the ground station, USB cable, the telemetry radio
- The foam panel (about 1.2 m x 2.4 m), four garden canes, tape or cord, 8 m tape measure, six ground markers (flat cones or bright tape)
- A cart or wagon. A second person as observer is recommended
- Module 5's [test card template](../module-5-build-quality-test/templates/test-card.md), and for the flight your passed cards TC-05 and TC-07
- `code/avoid/`

> **Safety check.** Do the power check and the flight check in [SAFETY.md](../SAFETY.md). **Props off** for everything up to and including the cart approach. **Props on** for card M10-A only.

**Where this may be done.** The bench part is indoors. The cart approach and the flight are on your open test field: flat, no trees or wires within 30 m of the panel, not the marsh. MR-10 applies as on any flight day: walk the edge and look first, and leave if any animal reacts. This card has its own wind limit of **4 m/s**, because the panel is a sail.

**If you are not yet legal to fly** (design rule 4), do everything through the cart approach, write card M10-A, mark it "waiting on legal gate", and fly it with your Module 5 cards.

## 1. On the job (3 min)

A crew fits a forward rangefinder the evening before a job and enables avoidance in the parameter list. In the morning the aircraft flies straight into a net at walking pace. The sensor worked. Its orientation parameter was still at the value for a downward sensor, so the autopilot was watching the ground. Ten minutes with a sheet of cardboard and the proximity display, props off, would have shown an empty forward sector.

## 2. Concept (12 min)

ArduPilot keeps two ideas apart. A **rangefinder** is a sensor that returns one distance. A **proximity sensor** is the autopilot's picture of what is around the aircraft: the horizon divided into **8 sectors of 45 degrees**, with the nearest object in each. `PRX1_TYPE` 4 tells the autopilot to build that picture from its rangefinders.

![One narrow beam fills one 45 degree sector](diagrams/l3-concept-sectors.svg)

Your one sensor points forward, so it fills sector 0 and nothing else. Two consequences:

- The beam is 3.6 degrees wide. The sector is 45. A trunk 10 degrees off the nose is inside the sector and outside the beam. The autopilot believes that sector is clear.
- To the sides and behind, the aircraft is blind.

**Simple avoidance** uses the picture in two flight modes. In **Loiter** the autopilot knows its own speed from GPS. ArduPilot's developer page says it combines that speed, the distance to the object and its own maximum deceleration, and shortens the velocity the pilot asks for, so the aircraft stops `AVOID_MARGIN` meters short however hard the stick is pushed. The documentation also describes a version for AltHold that leans away from objects, but the source code for Copter 4.7.3 has that part switched off in standard builds. **This lesson uses Loiter only.**

| Parameter | Value here | Meaning |
| --- | --- | --- |
| `PRX1_TYPE` | 4 | Build the proximity picture from rangefinders |
| `AVOID_ENABLE` | 3 | Bit 0 fence, bit 1 proximity sensor. 3 is the default |
| `AVOID_BEHAVE` | 1 | Stop. (0 is slide along the obstacle) |
| `AVOID_MARGIN` | 2 | Meters to stop short. Range 1 to 10 |
| `AVOID_BACKUP_SPD` | 0 | Do not back away from an object that comes closer. Default 0.75 m/s |
| `RC7_OPTION` | 40 | A transmitter switch that turns proximity avoidance on and off |

Simple avoidance does nothing in Auto. Missions use the path planners (`OA_TYPE`), which you met in Build Session A. Your survey flies in Auto at 60 m, where a 6 m sensor sees only air.

ArduPilot's own page carries a warning: the feature can misbehave on a sensor glitch, and you should be able to **switch it off quickly in flight**. That is what the switch is for.

**Picture it.** Think of crossing a dark room with a flashlight whose beam is as thin as a pencil, held fixed straight ahead. The room around you is cut into 8 slices like a pizza, which are the 45 degree sectors, and the thin beam is the 3.6 degree rangefinder: it shows you one small spot in the front slice. If the spot lands far away you treat the whole front slice as clear, so a post 10 degrees to one side is missed, and you know nothing at all about the other seven slices. Simple avoidance in Loiter is the sensible way to walk with it: you know your own speed and how quickly you can stop, so you slow early and halt `AVOID_MARGIN` (2 m) short of whatever the spot lands on. Where the picture breaks: a flashlight never shows you a wall that is not there, while a rangefinder can glitch and report a false distance, which is why you fit the switch on `RC7_OPTION`.

## 3. Bench demo (20 min)

### Stage 1: from rangefinder to avoidance (10 min)

![The chain of parameters from sensor to stop](diagrams/l3-bench-proximity-chain.svg)

1. Props off. Sensor on T1 as in Lesson 1. Power check, battery on, connect the ground station.
2. Confirm `RNGFND1_ORIENT` is 0 and `RNGFND1_MAX` is 6. Set the six parameters in the concept table. Channel 7 is an example: use any free two position switch, and check your Module 4 channel table first. This course already uses channel 5 for flight modes and channel 8 for the companion enable.
3. Restart the autopilot. `PRX1_TYPE` needs it. Read all six back.

### Stage 2: see the sector fill (10 min)

![A board moved toward the sensor while the proximity display is watched](diagrams/l3-bench-board-test.svg)

1. In Mission Planner, on the Flight Data screen, press Ctrl-F and choose **Proximity**. A radar style window opens. In QGroundControl, watch `DISTANCE_SENSOR` in the MAVLink Inspector.
2. Hold a board 3 m in front of the sensor and walk it in to 0.5 m. **Predict first:** which sector shows a distance, and what happens to the display below 0.1 m and beyond 6 m.
3. Hold the board 1 m away but 30 degrees off to one side. Predict, then look.
4. Flip the channel 7 switch. Find the message the ground station shows for each position. Decide which position is ON and label the switch.

With props off and the aircraft disarmed, nothing moves. The bench shows sensing only. The stop is tested on the field.

## 4. Build task (35 min, plus the flight)

### Step 1: W10 and the mount (15 min)

![W10: GPS2 plug to the sensor cable, wire by wire](diagrams/l3-build-w10.svg)

1. Battery off. Add W10 to your schematic and wire list first: GPS2 pins 1, 2, 3 and 6 to the sensor.
2. Four pre-crimped leads into a 6 position housing, W10-P1: **red 1, yellow 2, green 3, black 6**. Positions 4 and 5 stay empty. Tug each.
3. Solder each lead to the sensor cable and sleeve each joint, staggered so no two joints sit side by side: red to red, **green to green** (autopilot receive to sensor transmit), yellow to white, black to black. Total length 30 cm or less.
4. Label **W10 GPS2** and **W10 LIDAR**. Check with the meter, unplugged at both ends: continuity on each of the four wires end to end, and no continuity between any two.
5. Mount the sensor at the front of the aircraft, lens level, pointing along the nose. Its beam must clear the propeller discs and the landing gear. With the battery on and props **off**, hold a card 0.5 m ahead and confirm the reading, then take the card away outdoors and confirm no reading comes back from the aircraft itself.
6. Weigh the sensor, mount and W10 together. Add the line to a new copy of the Module 5 weight and balance sheet and check the takeoff weight against MR-8 and the balance point against its limit.

### Step 2: rehearse in the model (5 min)

```
cd module-10-forest-autonomy/code
python3 -m avoid.stop_model --speed 1.0 --margin 2 --seen-from 6
python3 -m avoid.stop_model --speed 1.0 --fault orientation
python3 -m avoid.stop_model --speed 1.0 --fault units
```

The model is a few lines written for this course from the developer page's description. It is not ArduPilot's code. It gives you a number to write on the card before the test, and it shows what each setup fault would do. Run it again with the range your sensor really has on the foam panel, as soon as the cart approach tells you.

### Step 3: card M10-G, the cart approach, props off (15 min)

![Field layout for the cart approach and the stop test](diagrams/l3-build-field-layout.svg)

1. Stand the panel upright, long side vertical, tied to the four canes on its **far** side. Mark the ground at 1, 2, 4, 6 and 12 m in front of it, off to one side of the line.
2. Set `LOG_DISARMED` to 1. Put the aircraft on the cart at the 12 m mark, nose at the panel, sensor about 1 m above the ground or higher. Props off. Battery on.
3. **Predict** (part 5). Then roll the cart toward the panel at a slow walk. Stop with the sensor over the 2 m mark. Wait 5 seconds.
4. Measure from the sensor's front face to the panel with the tape. Write it down. Battery off.
5. Copy the log to the laptop, then:

```
python3 -m nav.export_log path/to/log.bin RFND cart.csv
python3 -m avoid.approach_log cart.csv --margin 2 --tape-stop YOUR_TAPE_READING
```

   If the export writes no RFND rows, export `PRX` in place of `RFND` and give that file to `approach_log.py`. It reads the forward sector from it.
6. The report gives the distance at which the panel was **first read**, outdoors, in today's light. Put that number into the model as `--seen-from` and re-run step 2. Set `LOG_DISARMED` back to 0.

### Step 4: card M10-A, the stop test, props on (about 20 min more, only with the legal gate met)

Write the card from the Module 5 template before you go to the field. Use these values.

| Card item | Value |
| --- | --- |
| Objective | With the pilot holding forward stick in Loiter, does the aircraft stop by itself 1.0 m or more from the panel, three times in three? |
| Preconditions | TC-05 and TC-07 passed. M10-G passed today on this panel. Rehearsed in the Python model with today's `--seen-from`. The stick moves and the abort practiced in your Module 4 SITL, in Loiter with `LOIT_SPEED_MS` 1.0 (leave `RNGFND1_TYPE` and `PRX1_TYPE` at 0 there: SITL has no lidar, so you are rehearsing your hands, not the sensor). Wind 4 m/s or less. Fence on |
| Changes from baseline | The Lesson 1 and Lesson 3 parameters. `LOIT_SPEED_MS` **1.0** for this card only (write down the old value) |
| Layout | Pilot 10 m behind the takeoff mark. Takeoff mark 12 m from the panel. Observer beside the pilot. Nobody ahead of the pilot |
| Steps | Take off in Loiter. Hover with the sensor about 1.5 m above the ground. Hold 20 s. Avoidance switch ON. Push the pitch stick forward gently and hold it. Wait for the stop. Hold 3 s more. Fly back to the 12 m mark. Repeat twice. Land, disarm, battery off |
| Expected | Stop distance from your model run: ______ m. Acceptable: 1.0 m to 3.5 m |
| **Abort** | **If the nose passes the 1 m marker and the aircraft is still moving forward: say "abort", pull the pitch stick back, fly back to the 12 m mark, land.** The same if the panel moves or falls, or anyone or any animal enters the field |
| Other knock-it-off | Any twitch or stop with nothing ahead: avoidance switch OFF, land. Everything in the TC-05 limits table |
| After | Restore `LOIT_SPEED_MS`. Pull the log, run `approach_log.py` on it |

Loiter at 1 m/s toward a foam panel is a slow, low energy test. It is still a 2 kg aircraft with propellers on. Do not stand at the panel, do not catch the aircraft, and do not fly the card if the cart approach failed.

### Definition of done

- All avoidance parameters read back correctly after a restart, and the proximity display shows **only sector 0** filling.
- W10 passes continuity on four wires and isolation between them. The new takeoff weight is **2000 g or less** and written down.
- `approach_log.py` on the cart approach prints **`RESULT: PASS`**, with the final reading within 0.15 m of your tape.
- M10-A: **three stops, each 1.0 m or more from the panel**, by the ground markers and by the log. Or the card is written and marked "waiting on legal gate".
- `LOG_DISARMED` is 0 and `LOIT_SPEED_MS` is back to its old value.

## 5. Predict and explain (10 min)

Before the cart approach, write down:

1. The distance at which the sensor will first read the foam panel outdoors today. Use your Lesson 1 outdoor rows.
2. The stop distance the model gives for 1.0 m/s with that range, and whether the real aircraft will stop closer or farther than the model. Say why.
3. The highest approach speed at which your measured range still leaves the 2 m margin. Use your Build Session A function.
4. What the aircraft would do if a person walked up behind it during the test. (Which sectors can it see?)

Measure, compare, then explain aloud what this setup does and does not protect the aircraft from. Use the tutor prompt in [tutor/lesson-3.md](tutor/lesson-3.md).

## 6. Industry note (5 min)

Flight test teams introduce a protective function in steps of rising risk, called a **build-up approach**: analysis, simulation, ground test with the function watching but unable to act, then flight at the gentlest condition, and only then harder ones. Each step has a go or no-go gate written before it starts. You did the same thing in one session: model, bench, cart, 1 m/s.

One way it could be better: the build-up usually stops when the function works. Few cards test what happens when it **should not** act. A protective function that stops the aircraft for a wisp of fog, tall grass or its own landing gear will be switched off by the pilot within a week, and then it protects nothing. A card that flies the same line with no panel there, and requires zero stops, is as valuable as the one you flew. Write it as M10-B and fly it next time.

**Configuration after this lesson.** The survey aircraft that passed Module 5 did not carry this sensor. Either set `PRX1_TYPE` and `RNGFND1_TYPE` back to 0 and unplug W10 before your next survey flight, or keep it fitted and repeat the weight and balance and TC-05. Write down which.

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): first-read distance on the panel, stop distances, and anything that stopped the aircraft when it should not have. One photo: the field layout from behind the pilot's position, panel, markers and aircraft in frame.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md). Add a row to `build-record/flight-log.csv` if you flew.

### Sources

- [ArduPilot: Simple object avoidance](https://ardupilot.org/copter/docs/common-simple-object-avoidance.html) (Loiter stop and slide, `AVOID_ENABLE`, `PRX1_TYPE` 4, `AVOID_MARGIN`, `AVOID_BEHAVE`, `AVOID_BACKUP_SPD`, `RCx_OPTION` 40, the warning to be able to switch avoidance off in flight)
- [ArduPilot: Proximity sensors](https://ardupilot.org/copter/docs/common-proximity-landingpage.html) (rangefinders against proximity sensors, the Mission Planner proximity viewer, the PRX log message)
- [ArduPilot: RangeFinders Setup Overview](https://ardupilot.org/copter/docs/common-rangefinder-setup.html) (`PRXx_TYPE` 4 for horizontal rangefinders, one forward rangefinder is enough, restart after a type change)
- [ArduPilot developer page: Copter object avoidance](https://ardupilot.org/dev/docs/code-overview-object-avoidance.html) (8 sectors of 45 degrees, how Loiter uses speed, distance and deceleration, how AltHold differs)
- [ArduPilot Copter 4.7.3: complete parameter list](https://ardupilot.org/copter/docs/parameters-Copter-stable-V4.7.3.html) (every parameter in this lesson, `LOIT_SPEED_MS`, `LOG_DISARMED`, `RC7_OPTION` 40)
- ArduPilot source at tag Copter-4.7.3: [AC_Avoid.cpp](https://github.com/ArduPilot/ardupilot/blob/Copter-4.7.3/libraries/AC_Avoidance/AC_Avoid.cpp), [AC_Avoidance_config.h](https://github.com/ArduPilot/ardupilot/blob/Copter-4.7.3/libraries/AC_Avoidance/AC_Avoidance_config.h), [AP_Proximity_RangeFinder.cpp](https://github.com/ArduPilot/ardupilot/blob/Copter-4.7.3/libraries/AP_Proximity/AP_Proximity_RangeFinder.cpp) (defaults, the AltHold part switched off, how a rangefinder's orientation maps to a sector)
- [ArduPilot: onboard log messages](https://ardupilot.org/copter/docs/logmessages.html) (RFND: `Dist`, `Stat`, `Orient`)
- [Pixhawk 6C feature list for the stable firmware](https://firmware.ardupilot.org/Copter/stable/Pixhawk6C/features.txt) (proximity, rangefinder and avoidance are in the build)
- [Holybro: Pixhawk 6C ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) (GPS2 pinout)
- [14 CFR 107.31](https://www.ecfr.gov/current/title-14/section-107.31) (visual line of sight)

Parameter names and defaults were read at their sources on 2026-12-07. No part of this lesson has run on a real aircraft. What is still open is in [TO-VERIFY.md](TO-VERIFY.md).
