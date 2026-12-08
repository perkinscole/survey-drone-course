# Lesson 3: Tuning and failsafes: lost link, low battery and geofence

**Goal.** You know what tuning changes and when to leave it alone, and the aircraft has four failsafes configured, each one triggered in SITL with its behavior written down, and the radio failsafe proven on the real aircraft on the ground.

**Serves.** MR-3 (never above 120 m), MR-7 (land with 30% left), MR-9 (aircraft in sight and under control), MR-10 (leave on command). SAFETY.md flight check line 7.

**You need**

- Laptop with SITL from Lesson 2 and the ground station
- The aircraft, **props off**
- ExpressLRS transmitter
- One 4S pack, cell checker, smoke stopper, fire kit
- A stopwatch (your phone)
- `build-record/parameters/m4-l1-baseline.param`

> **Safety check.** Do the power check in [SAFETY.md](../SAFETY.md) before connecting a battery. Props off.

The motors will run at idle in the build task. Props off, aircraft held down or on its landing gear with nothing near the motors.

Parameter names here were checked against the Copter 4.7.3 parameter list on 2026-12-06. On a different version, find each name in your ground station's full parameter list first. See the [module README](README.md#a-warning-about-parameter-names).

## 1. On the job (3 min)

A mapping aircraft is on line six of a grid when the pilot's transmitter battery dies. What happens in the next five seconds was decided weeks earlier at a desk, by whoever set the failsafe parameters and whether they tested them. If it was set and tested, the aircraft climbs to its return height and comes home. If it was left at a default nobody read, the team finds out what the default was.

## 2. Concept (12 min)

**Tuning.** The controller from Lesson 1 uses a **PID** rule for each axis. It looks at the error between target and estimate and adds three terms: P pushes in proportion to the error now, I pushes harder the longer an error has lasted, and D resists fast change. The numbers that weight the three terms are the **gains**. Gains too low and the aircraft is slow and drifts. Too high and it overshoots and oscillates (shakes back and forth).

ArduPilot's defaults suit a frame of this size well enough for a first hover. Three things come before any gain change:

- **Hover throttle.** The autopilot needs to know what throttle holds the aircraft level, about 50% or less for this build. It learns this in flight (`MOT_HOVER_LEARN` set to 2) and stores it in `MOT_THST_HOVER`. It needs about 30 seconds of steady hover.
- **Vibration.** Shaking from props or loose parts corrupts the accelerometer. Check the vibration levels in the first flight log before trusting anything else.
- **AutoTune** is a flight mode that twitches the aircraft on each axis and sets the gains from the response. Use it only after a stable first hover in a height-holding mode, on a calm day, with space. AutoTune on an aircraft that already wobbles makes it worse, because it starts from gains that are already wrong.

You will not change gains in this module. You will set up hover learning and read the first log.

**Failsafes.** A failsafe is a rule: when this goes wrong, do that, without waiting for the pilot.

![Failsafes and fence](diagrams/l3-failsafe-layers.svg)

- **Radio failsafe.** The receiver reports that it has lost the transmitter. Action: RTL.
- **Ground station failsafe.** Heartbeat messages from the ground station's MAVLink system ID stop for a set time. Action: RTL.
- **Battery failsafe.** Two levels. Low: go home. Critical: land now. A third trigger counts charge used.
- **Geofence.** A cylinder around home: a ceiling and a radius. Crossing it triggers RTL.

RTL climbs to a set **return height** before flying home. Over the marsh that height is 60 m, the survey height, so a failsafe never brings the aircraft below the 50 m floor in MR-3 until it is over the landing point.

A failsafe you have not triggered is a guess. Trigger each one in SITL, then the radio one on the real aircraft with props off.

**Picture it.** Think of holding a car in its lane in a steady crosswind. P is steering in proportion to how far you are from the lane center right now, and D is easing the wheel back as the car swings quickly toward the center, so you do not shoot past it. I is the steady extra steering you build up because the wind keeps holding you a little to one side, and it grows until that offset is gone. Gains too high is sawing at the wheel and weaving, which is oscillation, and gains too low is a slow drift toward the shoulder. Where the picture breaks: a driver looks ahead and steers for the bend before reaching it, while a PID rule only reacts to the error now, its history and its rate of change.

## 3. Bench demo (20 min)

In SITL. Start from a fresh `sim_vehicle.py -v copter --console --map -w` for each stage. After each start, type these two lines at the MAVProxy prompt:

```
param set SIM_BATT_VOLTAGE 16.8
output add 127.0.0.1:14551
```

The first gives the simulated aircraft a full 4S pack. SITL's default is 12.6 V, which is under your 14.4 V low level, and ArduPilot will not arm with a battery failsafe active. The second gives `inject_failure.py` its own connection, because `fly_mission.py` holds port 5762 and a SITL port serves one client.

### Stage 1: battery failsafe

![Battery thresholds](diagrams/l3-battery-thresholds.svg)

1. At the MAVProxy prompt set the two-level battery failsafe:

   ```
   param set BATT_LOW_VOLT 14.4
   param set BATT_CRT_VOLT 14.0
   param set BATT_FS_LOW_ACT 2
   param set BATT_FS_CRT_ACT 1
   ```

   Action 2 is RTL and 1 is Land. 14.0 V is the land-now level in AIRCRAFT.md. 14.4 V is this module's starting value for the low level.
2. Start the 3 hectare mission with `fly_mission.py` as in Lesson 2.
3. Write down your prediction: after you drop the simulated voltage to 14.3 V, how many seconds until the mode changes, and to what? The wait is the `BATT_LOW_TIMER` parameter. Read its value with `param show BATT_LOW_TIMER` first.
4. When the aircraft is on line two, in another terminal run `python3 -m sitl_helpers.inject_failure low_battery --volts 14.3`. Record the message text, the delay and the mode.
5. Then run it again with `--volts 13.9`. Record what happens to an aircraft that is already in RTL.

### Stage 2: link loss and fence

![Failsafe test timeline](diagrams/l3-failsafe-test-timeline.svg)

One failure per run:

1. **Radio.** `param set FS_THR_ENABLE 1`. Fly the mission. Inject with `python3 -m sitl_helpers.inject_failure rc_loss`.
2. **Ground station.** `param set FS_GCS_ENABLE 1`. Fly the mission. ArduPilot counts every heartbeat that arrives from MAVLink system 255 as the ground station, on any port. MAVProxy, Mission Planner, QGroundControl, `fly_mission.py` and `inject_failure.py` all send as system 255. So once the aircraft is on line two, stop `fly_mission.py` with Ctrl-C (the mission keeps flying), close the ground station window, and only then type `set heartbeat 0` at the MAVProxy prompt. Time it against `FS_GCS_TIMEOUT` (5 seconds by default). Type `set heartbeat 1` afterwards. If nothing happens, something is still sending a system 255 heartbeat.
3. **Fence, height.** `param set FENCE_ENABLE 1`, `param set FENCE_TYPE 3` (ceiling plus circle), `param set FENCE_ALT_MAX 100`, `param set FENCE_RADIUS 500`, `param set FENCE_ACTION 1`. Generate a mission at 110 m with `survey_grid.py --height 110` and fly it. Record the height at which the fence acts.
4. **Fence, radius.** Set `FENCE_RADIUS 150` and fly the normal 3 hectare mission. Record where it turns back.

For each: message text, seconds from injection to action, new mode, where it ended up.

## 4. Build task (35 min)

Put the tested settings on the real aircraft and prove the one failsafe you can prove on the ground.

1. Do the power check. Props off. Connect the aircraft to the ground station.
2. Set the failsafe parameters. Confirm each name and its allowed values in the full parameter list as you go:

   | What | Parameter | Value | Why |
   | --- | --- | --- | --- |
   | Radio failsafe | `FS_THR_ENABLE` | 1 (RTL) | Lost transmitter: come home |
   | Ground station failsafe | `FS_GCS_ENABLE` | 1 (RTL) | Lost laptop link: come home |
   | Ground station timeout | `FS_GCS_TIMEOUT` | 5 (seconds, the default) | |
   | Ground station ID | `MAV_GCS_SYSID` | 255 (the default). `MAV_GCS_SYSID_HI` stays 0 | Only system 255 heartbeats count. See the note under this table |
   | Failsafe options | `FS_OPTIONS` | 0 | No "continue the mission" exceptions |
   | Battery low | `BATT_LOW_VOLT` | 14.4 | Starting value, refine in Module 5 |
   | Battery critical | `BATT_CRT_VOLT` | 14.0 | Land-now level, AIRCRAFT.md |
   | Charge remaining | `BATT_LOW_MAH` | 1500 | 30% of 5000 mAh, MR-7 |
   | Low action | `BATT_FS_LOW_ACT` | 2 (RTL) | |
   | Critical action | `BATT_FS_CRT_ACT` | 1 (Land) | |
   | Fence on | `FENCE_ENABLE` | 1 | |
   | Fence type | `FENCE_TYPE` | 3 | Ceiling and circle |
   | Fence ceiling | `FENCE_ALT_MAX` | 100 | 20 m under the 120 m limit in MR-3 |
   | Fence radius | `FENCE_RADIUS` | Site value | Furthest grid corner from home, plus 50 m |
   | Fence action | `FENCE_ACTION` | 1 (RTL or Land) | |
   | Fence options | `FENCE_OPTIONS` | 0 (the default) | Bit 0 must be clear. If it is set, the autopilot refuses your mode changes during a fence recovery, and the Loiter fallback on test card TC-10 would not work |
   | Hover learning | `MOT_HOVER_LEARN` | 2 | Learn and save |
   | Thrust scaling, top | `MOT_BAT_VOLT_MAX` | 16.8 | 4.2 V x 4 cells, ArduPilot's tuning setup page |
   | Thrust scaling, bottom | `MOT_BAT_VOLT_MIN` | 13.2 | 3.3 V x 4 cells |
   | Mission speed | `WP_SPD` | 5 (m/s) | Survey speed. The default is 10. Lesson 4 depends on this |

   **Which heartbeats count as the ground station.** ArduPilot does not look at who sent a heartbeat, only at its MAVLink system ID. The ID it accepts is `MAV_GCS_SYSID`, 255 by default (named `SYSID_MYGCS` before Copter 4.7). Mission Planner, QGroundControl and MAVProxy all send as 255 by default. From Lesson 4 on, the Pi runs MAVProxy as a router on TELEM2. Left at its default it would send a system 255 heartbeat from on board for the whole flight, the autopilot would never see the ground station go quiet, and this failsafe would never act. The service file in `code/deploy/` starts MAVProxy with `--source-system=250` to prevent that, and Lesson 4 has you test it. The failsafe also stays asleep until the autopilot has heard a ground station at least once, so connect the laptop before takeoff. The payload logger (system 1) and the detector (system 2) do not count.

3. Set the RTL return height to 60 m. On Copter 4.7 the parameter is `RTL_ALT_M`, in meters: set it to 60. Before 4.7 it was `RTL_ALT`, in centimeters: 6000. Read the unit beside the name in your parameter list before you type the number. A 60 typed into a centimeter field is a return at 0.6 m.
4. Set the fence radius for the tarp test field: pace out the field, pick the home point, and choose a radius that keeps the aircraft over the field.
5. **RC failsafe ground test.**

   ![RC failsafe ground test](diagrams/l3-rc-failsafe-ground-test.svg)

   Props off. Arm the aircraft outdoors or by a window: with the fence enabled, ArduPilot refuses to arm until the GPS has a position. With the motors idling, switch the transmitter off and start the stopwatch. Record the seconds until the failsafe message, the exact text, and what the motors and mode do. Switch the transmitter on again and confirm control returns.
6. The test in step 5 is your proof that the receiver tells the autopilot the link is lost. ArduPilot calls this the "no signal" method and prefers it. If the RC values froze at their last positions and no failsafe message came within `RC_FS_TIMEOUT` (1 second by default) plus a second or two, the receiver is hiding the loss. Do not fly. Find the receiver's failsafe setting in the ExpressLRS configuration and repeat step 5 until the message appears.
7. Save the parameters as `build-record/parameters/m4-l3-failsafes.param`. Diff it against the Lesson 1 baseline with `python3 -m fault_hunt.plant_fault --diff old new` and check that only the parameters in the table changed.
8. Write the SITL results and the ground test result into `build-record/test-cards/m4-failsafe-results.md`.

**Definition of done**

- Each of radio loss, ground station loss, battery low, battery critical, fence height and fence radius triggered in SITL, with message text, delay in seconds and resulting mode recorded.
- In SITL the fence acted **at or below 105 m**, and the aircraft never exceeded 120 m.
- On the real aircraft, props off: transmitter off produces a radio failsafe message within **3 seconds**, and control returns when the transmitter comes back.
- The parameter diff against the baseline shows only the intended changes.

## 5. Predict and explain (10 min)

Before the ground test in step 5, write down: how many seconds until the message, and what the motors will do. The aircraft is armed, on the ground, at zero throttle. Will it try to "return to launch"? Then run the test.

Explain aloud why the fence ceiling is 100 m and not 120 m, and what the aircraft does if the radio and the battery fail in the same minute. Use [tutor/lesson-3.md](tutor/lesson-3.md).

## 6. Industry note (5 min)

Aerospace teams list the ways a system can fail before they build it, in a failure modes and effects analysis (FMEA, described in SAE ARP4761 for civil aircraft), and then test that each planned response works. For small uncrewed aircraft the same thinking appears in the operational risk assessment a regulator may ask for. The usual shortfall in small teams is that failsafes are configured once, tested once, and never tested again after a firmware update renames or re-scopes a parameter.

One improvement: make the SITL failsafe runs from this lesson a script that runs after every firmware or parameter change and compares the result with the recorded behavior. `inject_failure.py` is most of that script already.

## 7. Log entry (5 min)

One line in [BUILD_LOG.md](../BUILD_LOG.md): which failsafe surprised you and why. One photo: the ground station screen showing the radio failsafe message, with the transmitter visibly off beside it. Fill in the [PROGRESS.md](../PROGRESS.md) row with the measured seconds.

### Sources

- [ArduPilot: Radio failsafe](https://ardupilot.org/copter/docs/radio-failsafe.html)
- [ArduPilot: GCS failsafe](https://ardupilot.org/copter/docs/gcs-failsafe.html)
- [ArduPilot: Battery failsafe](https://ardupilot.org/copter/docs/failsafe-battery.html)
- [ArduPilot: Fences](https://ardupilot.org/copter/docs/common-geofencing-landing-page.html) and [Cylindrical fence](https://ardupilot.org/copter/docs/common-ac2_simple_geofence.html)
- [ArduPilot: Using simulation parameters to control the simulation](https://ardupilot.org/dev/docs/SITL_simulation_parameters.html)
- [ArduPilot source: heartbeat handling and the ground station ID](https://github.com/ArduPilot/ardupilot/blob/Copter-4.7.3/libraries/GCS_MAVLink/GCS.cpp) (`GCS::sysid_is_gcs`)
- [ArduPilot: Parameter name changes](https://ardupilot.org/copter/docs/common-param-name-changes.html) (`RTL_ALT` to `RTL_ALT_M`, `SYSID_MYGCS` to `MAV_GCS_SYSID`, `WPNAV_SPEED` to `WP_SPD`)
- [ArduPilot: Setting the aircraft up for tuning](https://ardupilot.org/copter/docs/setting-up-for-tuning.html) (`MOT_BAT_VOLT_MAX`, `MOT_BAT_VOLT_MIN`)
- [ArduPilot: AutoTune](https://ardupilot.org/copter/docs/autotune.html)
- [ArduPilot: Initial tuning flight](https://ardupilot.org/copter/docs/initial-tuning-flight.html)
- [ArduPilot: Copter 4.7.3 complete parameter list](https://ardupilot.org/copter/docs/parameters-Copter-stable-V4.7.3.html)
- [FAA: 14 CFR 107.51, operating limitations](https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-107/subpart-B/section-107.51) (400 feet above ground)

The ardupilot.org pages above were opened and read on 2026-12-06, together with the Copter 4.7.3 source on GitHub. What was confirmed and corrected is in [TO-VERIFY.md](TO-VERIFY.md).
