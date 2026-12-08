# Lesson 4: Onboard autonomy: a companion computer that detects something and changes the flight plan

**Goal.** The Pi finds the brown tarp in a downward photo, asks the autopilot to pause, takes a burst of extra photos at the same height, logs the event and resumes the mission. Your transmitter overrides it at any moment.

**Serves.** MR-1 (detect objects 2 m across), MR-3 (never descend), MR-6 (position-stamped event), MR-10 (wildlife limits come first). Design rule 3 and design rule 10.

**You need**

- Laptop with SITL and the module's `code/` folder, `numpy` and `Pillow` installed
- The aircraft, **props off**, with the Pi powered through W2
- ExpressLRS transmitter
- One 4S pack, cell checker, smoke stopper, fire kit
- The 2 m x 2 m brown tarp and a way to photograph it from above (a ladder, a window, or a pole)

> **Safety check.** Do the power check in [SAFETY.md](../SAFETY.md) before connecting a battery. Props off.

**Scope.** This is civil survey autonomy. The aircraft pauses over a fixed object and takes photos. It does not track or follow anything, and nothing here is to be adapted to follow animals or people.

## 1. On the job (3 min)

A survey team reviews its photos that evening and finds one frame with what might be a small reed stand, half hidden at the edge of the image. Going back costs a day and a second flight over the marsh. An aircraft that noticed the candidate in flight and took five more frames on the spot would have settled it. The same feature, built carelessly, is an aircraft that descends toward wildlife because some pixels were brown.

## 2. Concept (12 min)

A **companion computer** is a second computer on the aircraft that talks to the autopilot. Yours is the Pi, on W3. The autopilot flies. The companion may only ask.

Three parts, kept separate so each can be wrong without the others failing:

![Who may command what](diagrams/l4-monitor-architecture.svg)

**The detector** looks at one photo and answers one question: is there a brown, compact shape of about 4 square meters? It marks brown pixels by color limits, groups them into blobs, and converts each blob's size from pixels to meters using the **ground sample distance** (the ground width one pixel covers, about 1.8 cm at 60 m). Size is the useful test, and it depends on the logged height being right.

It will be wrong sometimes. Anything brown, compact and tarp-sized passes: bare soil, a leaf pile, a mud bank. A tarp in shadow fails. You cannot tune this away. So the response must be cheap when the detector is wrong.

**The state machine** decides what to do with a detection. It asks for **Brake** mode, in which ArduPilot stops and holds position and height and ignores the sticks. It waits until the aircraft has stopped, requests a burst of photos, then asks for **Auto**, which resumes the mission where it left off. It never commands a height, a waypoint or a landing. A pause costs about 15 seconds of battery. A descent could cost a wildlife disturbance (MR-10) or the aircraft.

**The safety monitor** sits between the state machine and the autopilot. It knows nothing about images. It passes exactly two commands, Brake from Auto and Auto from its own Brake, and only when the aircraft is armed, above the height floor, enabled by the pilot, and under a per-flight command limit. If the clever part has a bug, the simple part bounds the damage.

**The pilot always wins**, three ways. Moving the mode switch puts the autopilot in a mode the program did not ask for, and the program stands down for the rest of the flight. The enable switch on channel 8 turns it off. And the autopilot's own failsafes from Lesson 3 act regardless of the Pi.

At the survey site you enable the pause and burst only after your own MR-10 check finds no active nest within 200 m. The target is a reed stand, which does not react to a hovering aircraft. Design rule 5.

**Picture it.** Think of a locked door with a letter slot between two rooms. The detector and the state machine are in one room and can only push cards through the slot to the autopilot, which is in the other room and does all the flying. The slot is the safety monitor: it is cut so that only two cards fit, Brake and Auto, and a flap shuts it unless the aircraft is armed, above the height floor, enabled on channel 8 and under the command limit. The pilot stands in the autopilot's room with a hand on the controls, so nothing coming through the slot can outrank the mode switch. Where the picture breaks: a slot checks only the shape of a card, while the monitor also checks order, passing Auto only after its own Brake, and once the pilot changes mode the program stands down for the rest of the flight.

## 3. Bench demo (20 min)

### Stage 1: the detector on image files

![Detector pipeline](diagrams/l4-detector-pipeline.svg)

1. In `code/`, make the synthetic test images and look at them:

   ```
   python3 -m detector.make_synthetic_images
   python3 -m detector.tarp_detector detector/samples/*.jpg --height 60
   ```

2. Before you read the output, sort the nine file names into "candidate" and "no candidate" on paper. Then compare.
3. One image, `hard_brown_mound_tarp_sized.jpg`, is a brown mound that is not a tarp. The detector reports it. Read `detect()` in [code/detector/tarp_detector.py](code/detector/tarp_detector.py) and say which test it passes and why no threshold change fixes it.
4. Run `pos_grass.jpg` again with `--height 120`. Explain the result.

### Stage 2: the state machine, then the whole loop in SITL

![State machine](diagrams/l4-state-machine.svg)

1. Read [code/detector/state_machine.py](code/detector/state_machine.py). Run `python3 -m pytest -q detector/test_state_machine.py`. Find the test that proves a pilot mode change during a burst ends the program's authority.
2. Start a fresh SITL. At the MAVProxy prompt type `rc 8 2000` to set the enable switch on, then `param set WP_SPD 5`. The second line matters. The mission sets 5 m/s with a speed command, but Copter forgets that command when it leaves Auto. After Brake and back to Auto it flies at the `WP_SPD` parameter, which is 10 m/s by default (read in the Copter 4.7.3 source). At 10 m/s the photos no longer overlap by 75%. With `WP_SPD` at 5 the speed is the same before and after a pause.
3. Start the companion with a pretend tarp halfway up the first survey line. For the supplied 3 hectare SITL mission that is:

   ```
   python3 -m detector.companion --connect tcp:127.0.0.1:5763 \
       --sim-tarp -35.361014 149.165230 --events events.csv
   ```

4. Fly the mission with `fly_mission.py` on port 5762 and watch the console: Auto, then Brake, five burst photos, Auto again. Port 5763 serves one program, so the payload logger cannot be on it during this run.
5. Write down the height shown in every `events.csv` row during the pause, and the ground speed on the console before and after it.

## 4. Build task (35 min)

1. **Override in SITL.** Fly again. While the mode shows Brake, type `mode loiter` at the MAVProxy prompt. The companion must log STAND DOWN and send nothing more. Check `events.csv`: no `command` row after the stand down. Type `mode auto` yourself to finish the mission.
2. **Enable switch in SITL.** Fly again with `rc 8 1000` set before takeoff. There must be no `command` rows at all.
3. **Low test height.** The tarp test flights will be at 15 m, below the 50 m floor. Run the companion with `--min-height 10` against `missions/sitl_tarp_test_15m.waypoints` and confirm it pauses. Write on test card M4-B that `--min-height` is lowered for the tarp field only and goes back to 50 for the marsh.
4. **Real tarp photos.** Lay the tarp out and photograph it from above with the Pi camera, in sun and in shade, plus the same ground without the tarp. Measure the camera height with a tape. This is on the ground, so no flight gate applies.
5. **Tune the thresholds.** This is the `TODO(learner)` in `tarp_detector.py`. Use `--stats` with `--box` to read the tarp's hue, saturation and brightness, set the limits, and run the detector on every photo with `--height` set to your measured camera height. Record hits, misses and false candidates, and what caused each.
6. **Burst on the bench.** Your Module 2 logger owns the camera, so the companion asks it for a burst by writing `burst_request.json` into the photo folder. On the laptop, start the logger with `--source synthetic --camera fake --out /tmp/burst-test`, create `/tmp/burst-test/burst_request.json` containing `{"count": 5, "event_id": 0}` while it runs, and read `photos.csv`. Done: 5 rows have `burst_event` set to 0 and the request file is gone. The "Bursts" section of the [payload logger README](../module-2-sensing-payloads/code/payload_logger/README.md) explains the hand-off.
7. **Share the serial link.** Only one program can open `/dev/serial0`, and the logger already has it. Install the MAVLink router in [code/deploy/mavlink-share.service](code/deploy/mavlink-share.service) on the Pi, following the steps at the top of that file. It gives the logger the link on UDP port 14551 and the companion the link on UDP port 14552. Check with `systemctl status mavlink-share payload-logger` that both are running, and that the logger still writes rows when you carry the aircraft outside.

   **Then prove the router has not switched off your ground station failsafe.** MAVProxy sends its own ground station heartbeat. With its default system ID of 255 the autopilot would count the Pi as the ground station and `FS_GCS_ENABLE` would never act (Lesson 3 explains why). The service file sets `--source-system=250` to stop that. Run `systemctl cat mavlink-share` and see that option in the `ExecStart` line. Then test it, props off, outdoors or by a window (with the fence enabled, arming needs a GPS position), laptop connected over the telemetry radio, Pi and router running, mode switch in Stabilize, throttle at the bottom:

   1. Control run. Arm and start the stopwatch. Touch nothing. The motors stop by themselves after the idle time in `DISARM_DELAY` (10 seconds by default). Write the time down.
   2. Test run. Put the mouse on the ground station's Disconnect button. Arm, start the stopwatch, and click Disconnect as the motors start. Write down when the motors stop.

   Pass: the test run stops clearly sooner than the control run, about `FS_GCS_TIMEOUT` (5 seconds) after the click, because ArduPilot disarms a landed aircraft when the ground station failsafe acts. Fail: both runs take the same time. Then the autopilot is still hearing a ground station, and it is the Pi. Do not fly with the router until this passes. Reconnect and look for the ground station failsafe entry in the downloaded log to confirm. This test was written from ArduPilot's documentation and source and has not been run.
8. **On the Pi, props off.** Copy `code/` to the Pi. Assign no function to channel 8 on the autopilot (`RC8_OPTION` at 0). Power the aircraft. Run `python3 -m detector.companion --connect udpin:127.0.0.1:14552 --photo-dir ~/survey-data --events events.csv`. Flip the channel 8 switch and the mode switch, and watch the program report each change. Do not arm.
9. Save `events.csv` from the SITL runs in `build-record/test-cards/`.

**Definition of done**

- In SITL at 60 m, the companion pauses within one photo interval of the pretend tarp, takes 5 burst photos, and the mission then completes. Every logged height during the pause is **60 m plus or minus 2 m**.
- The only commands in `events.csv` are `set mode BRAKE` and `set mode AUTO`.
- A mode change from the MAVProxy prompt during the pause produces STAND DOWN and **zero** commands afterwards.
- With channel 8 low, **zero** commands in the whole flight.
- On real tarp photos: found in at least **18 of 20**, with the false candidates on 20 empty photos counted and each one explained.
- On the bench, props off: the Pi reports the channel 8 switch and every mode switch position correctly.

## 5. Predict and explain (10 min)

Before build task step 1, write down exactly what the aircraft will do after you type `mode loiter` during the pause, and what it would do in a real flight if your throttle stick were at the bottom at that moment. Then run it in SITL with `rc 3 1000` set and watch the height. This is why the hold mode is Brake and not Loiter, and why your thumb goes to mid-stick before you take over.

Explain aloud the three independent ways you stop the companion. Use [tutor/lesson-4.md](tutor/lesson-4.md).

## 6. Industry note (5 min)

Certifying software that learns or makes complex decisions is hard, because you cannot test every input. One published answer is **run-time assurance**: let the complex function run, but place a simple, fully testable monitor between it and the controls, with a trusted fallback. ASTM F3269 describes this architecture for aircraft systems. Your `SafetyMonitor` class is a small example: about 60 lines that bound what a detector of any complexity may command. A common weakness is a monitor that shares code or inputs with the thing it monitors, so one fault takes out both.

One improvement: run the monitor on separate hardware, or inside the autopilot itself, so a hung Pi cannot take the monitor with it. A first step here would be an autopilot-side timeout that leaves Brake if the Pi goes silent.

## 7. Log entry (5 min)

One line in [BUILD_LOG.md](../BUILD_LOG.md): the worst false candidate in your real photos and what it was. One photo: the tarp from above with the detector's result beside it. Fill in the [PROGRESS.md](../PROGRESS.md) row with hits out of 20 and false candidates out of 20.

### Sources

- [ArduPilot: Copter flight modes](https://ardupilot.org/copter/docs/flight-modes.html) (Brake, Loiter, Auto)
- [ArduPilot: Auto mode](https://ardupilot.org/copter/docs/auto-mode.html) and the `MIS_RESTART` parameter in the [Copter 4.7.3 parameter list](https://ardupilot.org/copter/docs/parameters-Copter-stable-V4.7.3.html) (0 resumes the mission on re-entering Auto)
- [ArduPilot: Brake mode](https://ardupilot.org/copter/docs/brake-mode.html) (stops, ignores the sticks, needs a position estimate)
- [ArduPilot: GCS failsafe](https://ardupilot.org/copter/docs/gcs-failsafe.html) and the `MAV_GCS_SYSID`, `FS_GCS_TIMEOUT`, `DISARM_DELAY` and `WP_SPD` entries in the parameter list
- [ArduPilot source, Copter 4.7.3: Auto mode](https://github.com/ArduPilot/ardupilot/blob/Copter-4.7.3/ArduCopter/mode_auto.cpp) (speed override cleared on entering Auto) and [mode change by command](https://github.com/ArduPilot/ardupilot/blob/Copter-4.7.3/libraries/GCS_MAVLink/GCS_Common.cpp) (`MAV_CMD_DO_SET_MODE`)
- [ArduPilot: Auxiliary functions](https://ardupilot.org/copter/docs/common-auxiliary-functions.html) (RC channel options)
- [ArduPilot: Communicating with Raspberry Pi via MAVLink](https://ardupilot.org/dev/docs/raspberry-pi-via-mavlink.html)
- [ArduPilot: Using SITL](https://ardupilot.org/dev/docs/using-sitl-for-ardupilot-testing.html)
- [MAVLink common message set](https://mavlink.io/en/messages/common.html) (MAV_CMD_DO_SET_MODE, RC_CHANNELS, GLOBAL_POSITION_INT)
- [ASTM F3269-21, Standard Practice for Methods to Safely Bound Behavior of Aircraft Systems Containing Complex Functions Using Run-Time Assurance](https://store.astm.org/f3269-21.html)

The ardupilot.org, mavlink.io and GitHub pages were opened and read on 2026-12-06. The ASTM store page was not reachable. See [TO-VERIFY.md](TO-VERIFY.md). The source confirms that ArduPilot accepts a mode request from a companion computer and that Brake holds position and height. The behavior of Brake followed by Auto was still tested only against this module's fake autopilot, not against a running ArduPilot. Your SITL run in the bench demo is the real test.
