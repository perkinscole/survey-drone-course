# Module 2, Lesson 2: Cameras and thermal imaging for detecting animals

**Goal:** work out what the Camera Module 3 can resolve from 60 m, prove the arithmetic with a ruler on the bench, and set the exposure limit for a moving aircraft.

**Serves:** MR-1 (detect reed stands 2 m across), MR-2 (3 cm per pixel or better), MR-3 (60 m survey height).

**You need:**

- The aircraft, props off, with the Pi on plug P-PI (W2 and W3 from Module 1) and a charged battery
- The Pi's microSD card with Raspberry Pi OS (64-bit) written by Raspberry Pi Imager, with your Wi-Fi and SSH turned on in Imager's settings
- Camera Module 3 and its ribbon cable (W4)
- This repository cloned on the Pi at `~/survey-drone-course` (`git clone`, or copy the folder over with `scp`)
- Tape measure, 300 mm ruler, masking tape, a wall
- Smoke stopper, multimeter
- `code/payload_logger/tools/still.py`

> **Safety check.** Do the power check in [SAFETY.md](../SAFETY.md) before connecting a battery. Props off.

The Pi takes its power from the battery through W2. Never plug a USB-C supply into the Pi while plug P-PI is on the header: the two supplies would feed each other.

## 1. On the job (3 min)

A payload engineer is asked, "Can we see a reed stand 2 m across from 60 m with a $25 camera?" The answer is four lines of arithmetic and one bench photo, and it has to be given before anyone buys parts or flies. Teams that skip the arithmetic find out in the field, with the season running out, that their pixels are the size of the thing they came to map.

## 2. Concept (12 min)

A camera is two triangles with the lens at the point where they meet. The small one is inside the camera, between the lens and the sensor. The big one is outside, between the lens and the ground.

![Similar triangles](diagrams/l2-concept-gsd.svg)

**Ground sample distance (GSD)** is the width of ground one pixel covers:

GSD = height x pixel width / focal length

For this camera at 60 m: 60 m x 1.4 micrometers / 4.74 mm = 1.77 cm. MR-2 asks for 3 cm or better, so there is margin.

**Footprint** is the ground one photo covers: GSD times the number of pixels on each side.

**Motion blur.** While the shutter is open the aircraft keeps moving. If it moves more than one GSD in that time, detail smears across pixels. So the survey speed sets a longest allowed **exposure time** (how long the sensor collects light for one photo).

**Exposure.** Brightness depends on exposure time, on **gain** (amplifying the sensor signal, which also amplifies noise) and on the lens opening, which is fixed on this camera. Left on automatic, the camera lengthens exposure time when light is poor, and the photos blur. You will lock the exposure time under your limit and use gain for dim days.

**Focus.** The Camera Module 3 has a motor that moves its lens. Autofocus can hunt over featureless marsh, so you will lock it. The software takes a **lens position** in dioptres, which is 1 divided by the focus distance in meters. Zero means infinity. Two meters is 0.5.

**Thermal cameras** sense heat that surfaces give off (long-wave infrared), not reflected sunlight. A warm animal on cold ground shows as a bright spot, day or night. The price is detail: affordable thermal sensors have 160 x 120 pixels, against 4608 x 2592 here. At 60 m a 160 pixel image about 65 m wide gives 65 / 160 = 0.4 m per pixel. A reed stand 2 m across would be 5 pixels across.

For the reed survey the target is a stand of plants with a shape, a color and a texture, not a warm body. That is a job for many small pixels in daylight. The build task has you write that decision down properly.

**Picture it.** Hold your thumb up at arm's length and look at a parked car across the street. Your eye is the lens, the width of your thumb is the pixel width (1.4 micrometers), the length of your arm is the focal length (4.74 mm), the distance to the car is the height (60 m), and the stretch of car hidden behind your thumb is the GSD. Walk back to twice the distance and the same thumb hides twice as much car, which is the height term in GSD = height x pixel width / focal length. A longer arm would hide less, which is why focal length is underneath. Where the picture breaks: your thumb is in front of your eye and the sensor is behind the lens, so the real image is upside down, and the picture says nothing about blur or focus.

## 3. Bench demo (20 min)

### Stage 1: connect the camera, W4 (8 min)

![W4 ribbon cable](diagrams/l2-bench-w4-ribbon.svg)

1. Battery disconnected. Touch a grounded metal object first: the camera is sensitive to static.
2. On the Pi, find the connector labeled CAMERA, between the micro HDMI sockets and the audio jack. Lift its flap gently until it stops.
3. Slide the ribbon in straight, metal contacts facing away from the flap. Press the flap down until it clicks.
4. The camera end is the same: contacts facing away from the flap, toward the camera board.
5. Add W4 to your Module 1 drawing: connector names at both ends, length in millimeters.
6. Power check, smoke stopper in line, connect the battery. When the Pi has started, connect to it over SSH and run:

```
sudo apt update && sudo apt install -y python3-picamera2
rpicam-hello --list-cameras
```

You should see one camera listed, with `imx708` in its name and a 4608x2592 mode. If none is listed, power off and reseat both ends.

### Stage 2: a ruler at 2.00 m (12 min)

![Ruler at 2 m](diagrams/l2-bench-gsd-target.svg)

1. Tape the ruler flat on a wall, level with the camera.
2. Stand the aircraft or the bare camera so the lens is 2.00 m from the wall by tape measure, square to it, with the ruler near the middle of the view.
3. **Predict:** how many pixels long will the 300 mm ruler be in the photo? Use the GSD formula with a height of 2.00 m. Write the number down.
4. Take the photo. Indoors nothing is moving, so a long exposure is fine:

```
cd ~/survey-drone-course/module-2-sensing-payloads/code/payload_logger
python3 tools/still.py -o ruler.jpg --lens-position 0.5 --exposure-us 20000 --gain 2.0
```

5. Copy `ruler.jpg` to the laptop. Open it in any viewer that shows the pixel position under the cursor. Note the horizontal position of the 0 mm and 300 mm marks and subtract.
6. Compare with your prediction. Within 5% is a pass. The lens moves slightly as it focuses close, which changes the focal length a little, so do not expect an exact match.

If it is more than 5% out, check the 2.00 m first, then whether the camera was square to the wall.

## 4. Build task (35 min)

### Step 1: the mission camera sheet (15 min)

Create `build-record/mission/camera-sheet.md`. Work each line by hand, with units, from the numbers in AIRCRAFT.md and MISSION.md.

| Line | Work out |
| --- | --- |
| 1 | GSD at 60 m, in cm |
| 2 | Footprint at 60 m: long side and short side, in m |
| 3 | How many pixels across is a reed stand 2 m wide (MR-1)? |
| 4 | The greatest height that still meets MR-2 (3 cm). Is it under the 120 m limit in MR-3? |
| 5 | GSD at the 50 m lower limit in MR-3 |
| 6 | Lens position, in dioptres, for a focus distance of 60 m |
| 7 | Longest exposure time for under one pixel of blur at 5 m/s and 60 m, in microseconds |

![Motion blur](diagrams/l2-build-motion-blur.svg)

Compare lines 1 and 2 with the "Numbers the lessons use" table in AIRCRAFT.md. If they disagree, find out which is wrong.

### Step 2: put line 7 in the code (5 min)

Open `code/payload_logger/payload_logger/config.py` and finish `max_exposure_us()`. Then, on the laptop:

```
cd module-2-sensing-payloads/code/payload_logger
LEARNER=1 python -m pytest tests/test_learner_exercises.py -k exposure_limit
```

### Step 3: the payload decision (15 min)

MISSION.md chose a visual camera. Your job is to show why in a form a reviewer can check. Copy this table into `build-record/mission/payload-trade.md` and fill in the last column from your camera sheet and the mission requirements.

| Question | Visual camera (Camera Module 3) | Thermal camera, 160 x 120 | Thermal camera, 640 x 512 | What this mission needs |
| --- | --- | --- | --- | --- |
| What it senses | Reflected sunlight | Heat given off by surfaces | Heat given off by surfaces | |
| Works in the dark | No | Yes | Yes | |
| Ground per pixel at 60 m | Line 1 of your sheet | About 40 cm | About 10 cm | |
| Pixels across a 2 m reed stand | Line 3 of your sheet | About 5 | About 20 | |
| Typical price | About $25 | About $160 to $370 with a carrier board | About $4,000 to $6,500 for the core alone | |
| Strongest when | The target has a shape, edges or texture | A warm animal is in the open on cool ground, at night or dawn | Same, with enough detail to tell animals apart | |
| Weakest when | Low light. Target the same color as its surroundings | Sun-warmed ground at midday. Target under water or dense branches | Same | |

Under the table, write three sentences:

1. Which sensor fits MR-1 and MR-2, and the one number that decides it.
2. A different research question about the same marsh for which thermal would be the right choice, and the time of day you would fly it.
3. What would have to change in MISSION.md (see its "If the mission changes" table) to carry it.

### Definition of done

- The ruler photo exists, and the measured pixel length is **within 5%** of your written prediction.
- `rpicam-hello --list-cameras` lists one camera.
- The camera sheet has all seven lines with units, and lines 1 and 2 agree with AIRCRAFT.md to the nearest rounding.
- The `exposure_limit` learner test passes.
- `payload-trade.md` has the table and the three sentences.

## 5. Predict and explain (10 min)

You already predicted the ruler length. Now one more. Before taking it, write down how many pixels of blur you expect in this photo:

- Tape a business card or a sheet of fine print to the wall at 2.00 m.
- Hold the camera at 2.00 m and slide it sideways at about 0.2 m/s (one meter in five seconds) while taking a photo with `--exposure-us 20000`.

Blur in pixels is speed x exposure time / GSD at 2 m. Work it out, take the photo, and look at the smear on a sharp edge. Then explain aloud why the same camera at the same exposure would be less blurred at 60 m and 5 m/s, and by how much. Use the tutor prompt in [tutor/lesson-2.md](tutor/lesson-2.md).

## 6. Industry note (5 min)

Imaging payloads are accepted against a **resolution target**: a printed chart with known line spacings, photographed at a known distance. ISO 12233 is the standard chart and method for still cameras. Survey operators also keep a camera calibration (focal length and lens distortion as measured, not as printed on the data sheet) for each camera body, because mapping software depends on it.

One way it could be better: the chart test is usually done on the bare camera, on a tripod, indoors. The camera then flies behind a window, on a vibrating airframe, moving at survey speed. Testing the installed system at mission conditions, as you will in Build Session A with the scaled walk, catches blur and vibration problems that a tripod test cannot.

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): predicted and measured ruler pixels, and anything that was off. One photo: the bench setup with the tape measure visible.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [Raspberry Pi: Camera hardware specifications](https://www.raspberrypi.com/documentation/accessories/camera.html) (Camera Module 3: IMX708, 4608 x 2592, 1.4 micrometer pixels, 4.74 mm, F1.8, focus from about 10 cm to infinity)
- [Raspberry Pi: Camera Module software and installation](https://www.raspberrypi.com/documentation/accessories/camera-software.html) (ribbon cable steps, static warning, `rpicam-hello`)
- [Raspberry Pi: The Picamera2 Library manual](https://pip.raspberrypi.com/documents/RP-008156-DS)
- [Picamera2 on GitHub](https://github.com/raspberrypi/picamera2) (install with `apt`, `capture_request`, `set_controls`)
- [libcamera control definitions](https://github.com/raspberrypi/libcamera/blob/main/src/libcamera/control_ids_core.yaml) (`LensPosition` in dioptres, `ExposureTime` in microseconds, `AnalogueGain`, `AeEnable`, `AfMode`)
- [Teledyne FLIR Lepton](https://www.flir.com/lepton) (160 x 120 thermal module)
- [A drone thermal survey study of forest wildlife in the journal Biodiversity and Conservation](https://link.springer.com/article/10.1007/s10531-022-02483-w) (animals stood out at night and early morning when the canopy was cool, and were hard to detect by midday)
- ISO 12233, Photography: electronic still picture imaging, resolution and spatial frequency responses (find the current edition at [iso.org](https://www.iso.org/))

The facts in this session were checked at their sources on 2026-12-06. What was confirmed and the few items still open are in [TO-VERIFY.md](TO-VERIFY.md). The thermal prices are among the open items.
