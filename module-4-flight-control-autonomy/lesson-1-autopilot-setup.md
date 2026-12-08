# Lesson 1: Setting up and calibrating an open-source autopilot

**Goal.** ArduPilot Copter is installed on the Pixhawk 6C, knows what kind of aircraft it is in, reads its sensors, radio and battery correctly, and refuses to arm when something is wrong.

**Serves.** MR-11 (Remote ID broadcasting), MR-7 (battery reading you can trust), MR-9 (pilot control at all times). It is the base for MR-3 and MR-4 in the next lessons.

**You need**

- The aircraft, **props off**, on the bench with room to turn it by hand
- Pixhawk USB cable, laptop with Mission Planner or QGroundControl
- ExpressLRS transmitter, charged and already bound to the receiver (Module 1)
- One 4S pack, cell checker, multimeter, smoke stopper, fire kit
- Masking tape
- Remote ID module, charged, and a phone with a Remote ID receiver app

> **Safety check.** Do the power check in [SAFETY.md](../SAFETY.md) before connecting a battery. Props off.

Props stay off for this whole lesson. Motors will spin.

Read the parameter warning in the [module README](README.md#a-warning-about-parameter-names) first. The parameter names below were checked against the Copter 4.7.3 parameter list on 2026-12-06. If your firmware is a different version, find each name in your ground station's full parameter list before you set it.

## 1. On the job (3 min)

A field team gets a new airframe from the shop the night before a survey window. The autopilot was configured from a file meant for a different frame. On the first arming one motor spins the wrong way, the aircraft flips on the ground and breaks two props and a GPS mast. The survey window closes before the spares arrive. The cause was never the hardware. It was a configuration nobody checked against the aircraft in front of them.

## 2. Concept (12 min)

An **autopilot** is a small computer that keeps the aircraft where it has been told to be. It runs one loop several hundred times a second:

1. **Sensors** report what the aircraft is doing. A gyro measures how fast it is rotating. An accelerometer measures acceleration, which at rest is gravity, so it shows which way is down. A compass (magnetometer) measures the earth's magnetic field for heading. A barometer measures air pressure for height. The GPS gives position.
2. The **estimator** blends those readings into one best guess of attitude (the aircraft's tilt and heading), position and speed. No single sensor is trusted alone.
3. The **controller** compares that estimate with the **target** and works out a correction.
4. The **mixer** turns the correction into four motor commands. It needs to know where each motor is and which way it spins. That is what **frame class** (quadcopter) and **frame type** (X layout) tell it.

![Autopilot control loop](diagrams/l1-control-loop.svg)

The target comes from the **flight mode**. In Stabilize, your sticks set the tilt and the throttle directly. In Loiter, the autopilot holds position and your sticks nudge it. In Auto, it follows a stored mission. RTL (return to launch) flies home and lands.

Calibration is how you make box 1 honest:

- **Accelerometer calibration** teaches the autopilot what level is, by holding the aircraft still in six positions.
- **Compass calibration** measures the magnetic disturbance from the aircraft's own steel and current, by turning the aircraft through every direction.
- **Radio calibration** records the range of each transmitter stick.
- **ESC calibration** makes all four speed controllers agree on what "zero" and "full" mean. Your ESCs take a pulse width signal (PWM, a pulse between about 1 and 2 thousandths of a second long), and each one must learn the autopilot's range. Digital ESC protocols do not need this step.
- The **battery monitor** turns a small analog voltage from the PM02 into pack volts using a multiplier. The multiplier has a tolerance, so you check it against the multimeter.

**Pre-arm checks** are the autopilot's own inspection. Arming means allowing the motors to run. Before it arms, ArduPilot checks sensors, calibration, radio, battery and position, and prints a message for each failure. Treat each message as a finding to fix. Do not switch the checks off.

**Picture it.** Balance a broom upright on your open palm. Your eyes on the broom head are the sensors, your sense of which way it is falling is the estimator, the choice of how far to move is the controller, and your arm muscles turning that one choice into several pulls are the mixer. Upright is the target. Close one eye or look away and the broom falls, which is why calibration and pre-arm checks come before arming: a loop fed bad readings corrects in the wrong place. Where the picture breaks: you correct a few times a second with one sense, while the autopilot runs its loop several hundred times a second on five sensors, and in Loiter or Auto its target moves.

## 3. Bench demo (20 min)

### Stage 1: firmware and frame, on USB power only

No battery for this stage. USB powers the Pixhawk but not the motors.

1. Connect the Pixhawk to the laptop by USB. In Mission Planner use Setup, Install Firmware. In QGroundControl use Vehicle Setup, Firmware. Choose ArduPilot, Copter, the current stable release, board Pixhawk6C. Do this whatever firmware the board arrived with. A new board may carry a different autopilot firmware, and nothing below works until ArduPilot Copter is on it.
2. Write down the version it reports. On 2026-12-06 the stable release was Copter 4.7.3. Parameter names depend on it.
3. Set the frame. In the full parameter list set `FRAME_CLASS` to 1 (Quad) and `FRAME_TYPE` to 1 (X). Reboot.
4. Tilt the aircraft by hand and watch the artificial horizon on the ground station. Nose down should show nose down. Roll right should show roll right. If it does not, the Pixhawk is not mounted with its arrow forward, and you fix the mounting, not the software.
5. Compare your motors with this drawing. Which motor is on which Pixhawk output, and which way does each prop turn?

![QUAD X motor order](diagrams/l1-quad-x-motor-order.svg)

The drawing matches the QUAD X diagram on ArduPilot's "Connect ESCs and Motors" page and the Copter 4.7.3 motor table (checked 2026-12-06, see Sources).

### Stage 2: the radio link on TELEM3

The ExpressLRS receiver speaks CRSF, a two-way serial protocol. It is wired to TELEM3 by W8, not to the RC input pins.

![W8 wiring](diagrams/l1-w8-crsf-wiring.svg)

1. Look at W8 on the aircraft and on your Module 1 drawing. Confirm TX and RX cross over.
2. On the Pixhawk 6C, TELEM3 is SERIAL5 (ArduPilot's Pixhawk 6C page and the board definition in the source agree). Set `SERIAL5_PROTOCOL` to 23 (RCIN, RC input). Leave `SERIAL5_OPTIONS` at 0. In `RC_OPTIONS` tick bit 13, "Use 420kbaud for ELRS protocol" (it adds 8192 to the value). Set `RSSI_TYPE` to 3 (ReceiverProtocol) so the link quality from the receiver is shown. You do not set a baud rate: the firmware sets it for RC protocols.
3. Turn the transmitter on first. Then power the aircraft off and on again, so the receiver starts with the transmitter already sending. ArduPilot's page warns that after a reboot commanded from the ground station the autopilot loses the CRSF receiver until the receiver is power cycled. Open the radio calibration screen. Move each stick. Four bars should move.
4. Predict before you look: which bar moves when you push the right stick forward?

If no bars move, the usual causes are TX and RX not crossed, the receiver powered before the transmitter, or the wrong SERIAL number. Do not try other ports at random. The port map is: TELEM1 SERIAL1, TELEM2 SERIAL2, GPS1 SERIAL3, TELEM3 SERIAL5.

## 4. Build task (35 min)

Work through this in order. Later steps depend on earlier ones.

1. **Accelerometer.** Run the accelerometer calibration. Hold the aircraft still in each of the six positions it asks for. Stillness matters more than exact angles.
2. **Compass.** Take the aircraft away from the bench vise, steel shelving and the laptop. Run the onboard compass calibration and turn the aircraft so that each of its six sides points at the ground in turn, with a full turn in each, until it completes. It needs to be disarmed. ArduPilot asks for a 3D GPS fix during this calibration, so do it outdoors. Reboot the autopilot afterwards: it will not arm until you do.
3. **Radio.** Run radio calibration. Move every stick and switch to its limits. Check roll, pitch, throttle and yaw each move the right bar in the right direction. If one is backwards, reverse it in the transmitter, not in the autopilot, and note it on the build record.
4. **Flight modes.** Put the mode switch on channel 5 (`FLTMODE_CH`). A three-position switch sends about 1000, 1500 and 2000 microseconds, which land on `FLTMODE1` (1230 or less), `FLTMODE4` (1491 to 1620) and `FLTMODE6` (1750 or more). Read the channel 5 value on the radio screen for each position to confirm. Set them to Stabilize, Loiter and Auto. Put RTL on a second switch by setting that channel's `RCx_OPTION` to 4 (RTL). Leave channel 8 with no function assigned: Lesson 4 uses it as the companion's enable switch. Flip each switch and read the mode on the ground station. Label the transmitter with tape.
5. **Battery monitor.** Do the power check. Connect the pack through the smoke stopper for the first power-up. Set `BATT_MONITOR` to 4 (analog voltage and current). With the PM02 on the POWER1 port, ArduPilot's Pixhawk 6C page and Holybro's analog power module page both give `BATT_VOLT_PIN` 8, `BATT_CURR_PIN` 4, `BATT_VOLT_MULT` 18.182 and `BATT_AMP_PERVLT` 36.364. Set `BATT_CAPACITY` to 5000 (mAh). Reboot.

   ![Battery monitor check](diagrams/l1-battery-monitor-check.svg)

   Measure the pack with the multimeter across the two outer pins of the balance lead. Read the ground station's voltage at the same moment. If they differ by more than 0.1 V, correct the multiplier: new multiplier = old multiplier x multimeter volts / autopilot volts. Reboot and measure again.
6. **ESCs.** Read the label on one ESC and write it in the log. Holybro lists the kit's ESCs as BLHeli S 20 A. They take a PWM signal on main outputs 1 to 4 (W9), so leave `MOT_PWM_TYPE` at 0 (Normal). Props off. Use the semi-automatic method on the ArduPilot ESC calibration page: set `ESC_CALIBRATION` to 3, disconnect the battery and the USB cable so the autopilot powers down, connect the battery, and press the safety switch on the GPS mast until it shows solid red. The ESCs play a tone, two beeps, then one beep per cell and a long beep. Disconnect the battery and power up again normally. Remove the smoke stopper for this step if it limits the ESC start-up, and say so in the log.
7. **Motor test.** Press the safety switch until its light is solid: while it flashes, the outputs are blocked and nothing spins. Use the ground station's motor test at 5 to 10 percent. Put a tape flag on each motor bell. Check order and direction against the Stage 1 drawing. A motor turning the wrong way is fixed by swapping any two of its three motor wires, with the battery out.
8. **Arming checks.** Leave every check enabled. On Copter 4.7 and later that is `ARMING_SKIPCHK` at 0 (it lists checks to skip). On earlier releases it is `ARMING_CHECK` at 1 (it listed checks to run, so the meaning is inverted). Try to arm indoors and read the messages. Write them down. A GPS or position message indoors is expected.
9. **Companion port.** Confirm `SERIAL2_PROTOCOL` is 2 (MAVLink 2) and `SERIAL2_BAUD` matches what the Module 2 logger uses on W3 (921 means 921,600 baud).
10. **Remote ID.** The module is stand-alone. It has its own GPS and battery and no wire to the autopilot. Mount it on the top plate with a clear view of the sky, away from the GPS mast. Enter its serial number on the aircraft's registration in FAADroneZone. Switch it on outdoors, wait for its GPS, and confirm on the phone app that it is broadcasting your serial number and a position. Screenshot it.
11. **Save the baseline.** Save the full parameter list to `build-record/parameters/m4-l1-baseline.param`. This file is your configuration control from here on.

**Definition of done**

- Ground station pack voltage within **0.1 V** of the multimeter.
- Motor test: motors respond in the order and direction on the drawing, all four, props off.
- Each position of the mode switch shows the mode on your tape label.
- An arming attempt outdoors with a GPS fix gives no pre-arm failure, or every remaining message is written down with its cause.
- The phone app shows the Remote ID module's serial number, and it matches the registration.
- Baseline parameter file saved.

## 5. Predict and explain (10 min)

Before step 5, read the four cell voltages with the cell checker and write down what the multimeter will read across the pack and what the ground station will read before any correction. Before step 7, write which motor will spin first in the motor test and which way.

Then measure, and explain aloud how a tilt of the airframe turns into four different motor speeds. Use the tutor prompt in [tutor/lesson-1.md](tutor/lesson-1.md).

## 6. Industry note (5 min)

Aircraft builders treat configuration as a controlled item, the same as a drawing. A parameter set has a name, a revision and an owner, changes are reviewed, and the loaded set is compared with the released one before flight. This is configuration management, described for aerospace in SAE EIA-649. Small teams often keep parameters only on the aircraft, which means the only record of a change is someone's memory.

One improvement: keep the parameter file in version control beside the code, and make "diff the aircraft against the released file" a line in the preflight check. You do the first half in step 11. Build Session B uses the second half to find a planted fault.

## 7. Log entry (5 min)

One line in [BUILD_LOG.md](../BUILD_LOG.md): what broke during setup and what fixed it. One photo: the ground station voltage beside the multimeter display. Fill in the row in [PROGRESS.md](../PROGRESS.md) with the voltage difference you measured.

### Sources

- [ArduPilot: Pixhawk 6C and 6C Mini](https://ardupilot.org/copter/docs/common-holybro-pixhawk6C.html) (serial port map, battery monitor values, RC input limits)
- [ArduPilot source: Pixhawk6C board definition](https://github.com/ArduPilot/ardupilot/blob/Copter-4.7.3/libraries/AP_HAL_ChibiOS/hwdef/Pixhawk6C/hwdef.dat) (serial order, USART2 is TELEM3)
- [Holybro: Pixhawk 6C ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) (TELEM3 pin order) and [analog power module setup](https://docs.holybro.com/power-module-and-pdb/power-module/analog-power-module-setup) (PM02 values)
- [Holybro: X500 V2 kit](https://docs.holybro.com/drone-development-kit/px4-development-kit-x500v2) (motors and ESCs in the kit)
- [ArduPilot: Crossfire and ELRS RC systems](https://ardupilot.org/copter/docs/common-tbs-rc.html)
- [ArduPilot: Frame class and type](https://ardupilot.org/copter/docs/frame-type-configuration.html) and [Connect ESCs and motors](https://ardupilot.org/copter/docs/connect-escs-and-motors.html)
- [ArduPilot: Parameter name changes](https://ardupilot.org/copter/docs/common-param-name-changes.html)
- [ExpressLRS: ArduPilot setup](https://www.expresslrs.org/quick-start/ardupilot-setup) (not opened: the site is outside what the checking machine could reach)
- [ArduPilot: Accelerometer calibration](https://ardupilot.org/copter/docs/common-accelerometer-calibration.html)
- [ArduPilot: Compass calibration](https://ardupilot.org/copter/docs/common-compass-calibration-in-mission-planner.html)
- [ArduPilot: ESC calibration](https://ardupilot.org/copter/docs/esc-calibration.html)
- [ArduPilot: Flight modes](https://ardupilot.org/copter/docs/flight-modes.html)
- [ArduPilot: Pre-arm safety checks](https://ardupilot.org/copter/docs/common-prearm-safety-checks.html)
- [ArduPilot: Copter 4.7.3 complete parameter list](https://ardupilot.org/copter/docs/parameters-Copter-stable-V4.7.3.html). The page at [parameters.html](https://ardupilot.org/copter/docs/parameters.html) is the development list, and its names can be newer than your firmware
- [ArduPilot: Communicating with Raspberry Pi via MAVLink](https://ardupilot.org/dev/docs/raspberry-pi-via-mavlink.html)
- [FAA: Remote ID](https://www.faa.gov/uas/getting_started/remote_id)

The ardupilot.org, github.com, docs.holybro.com and faa.gov pages above were opened and read on 2026-12-06. What was confirmed and what was corrected is in [TO-VERIFY.md](TO-VERIFY.md).
