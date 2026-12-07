# Module 2, Build Session A: camera and Pi on the temporary plate

**Goal:** mount the payload electronics on a temporary plate under the aircraft, prove the Pi's power supply holds up, lock focus and exposure, and test for motion blur with a scaled walk.

**Serves:** MR-1 and MR-2 (sharp enough to see a 2 m reed stand at 3 cm per pixel or better), MR-8 (payload weight for the 2.0 kg budget).

**You need:**

- The aircraft, props off, charged battery, smoke stopper, multimeter
- Pi 4 with Camera Module 3 connected (W4, from Lesson 2), the BEC on W2, plug P-PI
- Flat scrap plate about 150 x 100 mm, four M2.5 standoffs with screws, zip ties, double-sided foam tape
- Kitchen scale, tape measure, masking tape, a ruler or a printed page of fine text
- Outdoors: something with fine detail at least 50 m away (a tree line, a brick wall), and a wall, fence or hedge you can walk along at 12 m distance
- Your camera sheet from Lesson 2
- `code/payload_logger/tools/still.py`

> **Safety check.** Do the power check in [SAFETY.md](../SAFETY.md) before connecting a battery. Props off.

## 1. On the job (3 min)

A camera that is sharp on the bench is not yet a camera that is sharp on the aircraft. Integration technicians see the same three surprises over and over: the supply voltage sags when the payload works hardest, the focus was set for the room and not for the ground, and a landing leg is in the corner of every picture. Each takes ten minutes to find on the ground and a wasted flight to find in the air.

## 2. Build task (70 min)

### Step 1: mount the parts (12 min)

![Temporary plate layout](diagrams/bsa-temporary-plate.svg)

1. Battery disconnected.
2. Fix the Pi to the plate on four standoffs. Nothing metal may touch the underside of the Pi.
3. Fix the camera with foam tape so the lens points straight out of the plate's lower face and the **long side of the camera board runs across the aircraft**, left to right. The short side of the image then lies along the flight direction, which is what `ALONG_TRACK_PX` in `config.py` assumes.
4. Fix the BEC to the plate. It must be fully covered in heat shrink from Module 1.
5. Route W4 in a gentle curve with no sharp fold.
6. Weigh the loaded plate. Write the weight in grams in `build-record/parts/payload-weight.md`.
7. Tie the plate under the frame with zip ties so the camera looks down past the landing gear, lens clear. This is temporary. Module 3 replaces the plate with the pod.
8. Add the plate, the camera direction and W4's route to your drawing.

### Step 2: payload power under load (12 min)

![W2 and meter points](diagrams/bsa-w2-payload-power.svg)

1. Check plug P-PI against the diagram: one 1 x 6 plug on header pins 4 to 14, the outer row. Red on pin 4. Then prove the count with the meter, battery off, meter on continuity. The black W2 wire at the plug must beep to the metal shell of the Pi's USB sockets, which is ground. The red wire must **not** beep to the shell, and must beep to the bare header pin next to it at the end of the row (pin 2, the other 5 V pin). If any of the three results is wrong, the plug is on the wrong pins. Do not connect the battery.
2. Smoke stopper in line. Connect the battery. If the stopper shows no fault, as in the Module 1 first power-up, disconnect, remove the stopper and reconnect.
3. **Predict** (write it down): the voltage between Pi pin 2 and pin 9 with the Pi idle, and how much it will drop while the camera takes a photo every 2 seconds.
4. Measure both. For the loaded reading, on the Pi run:

```
cd ~/survey-drone-course/module-2-sensing-payloads/code/payload_logger
python3 tools/still.py -o /tmp/load.jpg --exposure-us 2000 --count 30 --interval 2
```

5. Afterwards run `vcgencmd get_throttled`. The answer you want is `throttled=0x0`. Any other value means the Pi has seen low voltage or has slowed itself down since it started.

Raspberry Pi specifies a 5.1 V, 3 A supply for the Pi 4, and its low-voltage warning trips at about 4.63 V. The BEC is a 5 V, 3.2 A part, so your margin is the wiring. Write idle volts, loaded volts and the `get_throttled` answer in `build-record/test-cards/payload-power.md`.

### Step 3: lock the focus (14 min)

At 60 m the lens position should be 1 / 60, which is 0.017 dioptres. That is very nearly infinity (0). But the number is only as good as the lens calibration in your particular camera, so test it.

1. Outdoors, aim the camera at the detail 50 m or more away. Hold the aircraft on its side, steady, or rest it on a table.
2. **Predict** which lens position will be sharpest.
3. Take the sweep. Use an exposure short enough that your hands do not blur it:

```
python3 tools/still.py -o /tmp/focus.jpg --exposure-us 1000 --lens-position 0.0 0.1 0.2 0.3 0.5
```

4. Copy the five photos to the laptop. Zoom each to 100% on the same far detail and compare.
5. Write the sharpest setting in the build record, and save the five crops next to it as evidence.

### Step 4: lock the exposure (12 min)

Your limit from the camera sheet (line 7) is the **longest** time allowed. Daylight usually needs much less.

1. Aim the camera at ground like the survey site: grass, leaf litter, bare soil, in open daylight.
2. Take a series at gain 1.0: 250, 500, 1000, 2000 microseconds and your limit.
3. On the laptop, pick the longest exposure in which bright areas still show detail and are not solid white. That keeps noise low without losing highlights.
4. If even the limit is too dark (heavy overcast, late afternoon), stay at the limit and raise the gain: 2.0, then 4.0. Never go past the limit.
5. Write down the exposure, the gain and the sky conditions. Light changes. You will repeat this step on survey day in Module 6.

### Step 5: the scaled walk (15 min)

![Scaled walking test](diagrams/bsa-scaled-walk.svg)

Image motion depends on speed divided by distance. Walking at 1 m/s past a wall 12 m away gives the same motion in the image as flying at 5 m/s at 60 m.

1. Mark a 12 m line parallel to a wall or fence, 12 m from it. Tape a ruler or a page of fine print to the wall.
2. Hold the aircraft on its side, camera facing the wall. Practice walking the line in 12 seconds.
3. Run a series with your locked settings and walk:

```
python3 tools/still.py -o /tmp/walk.jpg --exposure-us YOUR_VALUE --gain YOUR_GAIN --lens-position YOUR_LP --count 8 --interval 2
```

4. **Predict** the blur, in pixels, if you repeat the walk with four times your blur limit (about 14000 microseconds, with gain turned down or on a duller scene). One pixel on the wall is 3.5 mm.
5. Do that second walk.
6. On the laptop compare a sharp edge in the two sets, and against a photo taken standing still.
7. `still.py` prints how long each capture took. Write down the longest. Lesson 4 needs it.

### Step 6: check the view and save the settings (5 min)

1. Look at the four corners of a photo taken with the plate on the aircraft. No landing leg, wire, plate edge or zip tie tail may show.
2. Put your three locked values into `EXPOSURE_US`, `ANALOGUE_GAIN` and `LENS_POSITION` in `code/payload_logger/payload_logger/config.py`.
3. Run:

```
LEARNER=1 python -m pytest tests/test_learner_exercises.py -k "exposure_limit or locked_camera"
```

### Definition of done

- Voltage between Pi pin 2 and pin 9 is **4.80 V or more while the camera is capturing**, and `vcgencmd get_throttled` returns `0x0`.
- The lens position is chosen from a five photo sweep, with the crops saved.
- The locked exposure time is **at or under your one pixel blur limit**, and both learner tests named above pass.
- In the scaled walk at your locked settings, fine print is as readable as in the standing photo. In the walk at four times the limit, it is visibly smeared.
- Longest capture time is written down and is **under 2.0 seconds**.
- Nothing intrudes into the corners of the image.
- The loaded plate's weight is in the build record.

## 3. Predict and explain (10 min)

You made four predictions: supply voltage idle and loaded, sharpest lens position, and blur at four times the limit. Put predicted and measured side by side in the build record.

Then explain aloud, to the tutor, why the scaled walk is a fair stand-in for the flight and what it does not test. Use the Lesson 2 tutor prompt, [tutor/lesson-2.md](tutor/lesson-2.md), and tell the tutor you are reporting Build Session A.

## 4. Industry note (5 min)

Payload installation is closed out with an **acceptance test card**: numbered steps, the expected value for each, the measured value, who did it and when. The idea is the same as first article inspection in manufacturing (the aerospace standard for that is SAE AS9102): the first unit built is measured against every requirement on the drawing before any more are made or used.

One way it could be better: a card with only "pass" ticked tells the next engineer nothing about margin. Recording the number (4.93 V, not "OK") and the conditions (overcast, 2 pm) costs seconds, and lets someone see next winter that the supply has lost a tenth of a volt.

## 5. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): loaded supply voltage, the locked lens position, exposure and gain, and what the blurred walk looked like. One photo: the plate from below, camera and Pi visible.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [Raspberry Pi: power supply requirements and warnings](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html) (5.1 V supply, 3.0 A recommended for the Pi 4, 600 mA typical bare board, Camera Module about 250 mA, low-voltage detection below about 4.63 V)
- [Raspberry Pi: GPIO and the 40 pin header](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html) (pin 2 and pin 4 are 5 V and can power the Pi, 3.3 V logic on GPIO pins)
- [Raspberry Pi: Camera hardware specifications](https://www.raspberrypi.com/documentation/accessories/camera.html)
- [libcamera control definitions](https://github.com/raspberrypi/libcamera/blob/main/src/libcamera/control_ids_core.yaml) (`LensPosition`: 0 is infinity, 0.5 is 2 m)
- [Pololu D36V28F5 5 V step-down regulator](https://www.pololu.com/product/3782) (the BEC in PARTS.md)
- SAE AS9102, Aerospace First Article Inspection Requirement (sold by [SAE](https://www.sae.org/))

The facts in this session were checked at their sources on 2026-12-06. What was confirmed and the few items still open are in [TO-VERIFY.md](TO-VERIFY.md). The `get_throttled` bits are confirmed.
