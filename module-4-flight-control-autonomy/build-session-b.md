# Build Session B: Fault hunt, then first flights if legal

**Goal.** Find a configuration fault you did not choose, using pre-arm messages, a parameter diff and the logs. Then, only if the legal gate is met, fly the first hover and a short mission over the tarp.

**Serves.** MR-11 (legal), MR-9 (control), MR-3 (height). Design rules 3, 4 and 7.

**You need**

- The aircraft, **props off** for the fault hunt
- Laptop, ground station, the module's `code/` folder
- `build-record/parameters/m4-l3-failsafes.param` (your latest good parameter file)
- ExpressLRS transmitter, the Pi powered through W2
- One 4S pack for the bench. For flight: both packs charged, the four props with their clip-on retainers, and the spare props
- For flight only: certificate, photo identification, registration, written site permission, Remote ID module charged, the wind meter, the tarp and stakes, test cards M4-A and M4-B, a second person as visual observer if you can get one

> **Safety check.** Do the power check in [SAFETY.md](../SAFETY.md) before connecting a battery. Props off.

For the flight part: Do the power check and the flight check in [SAFETY.md](../SAFETY.md). **Props on**, fitted at the field, after the fault hunt is closed out and the parameter diff reads zero.

## 1. On the job (3 min)

An aircraft comes back from a firmware update and "flies fine" in a hover. On its next mission the radio drops and it does not come home, because the update reset the radio failsafe to disabled. Nothing in a hover shows that fault. The technician who diffs the parameter file against the released one before flight finds it in a minute.

## 2. Build task (70 min)

### Part 1: fault hunt (40 min). Props off

You are working alone, so a script picks the fault.

1. Save the aircraft's current parameters to `good.param`. Diff it against `m4-l3-failsafes.param`:

   ```
   cd module-4-flight-control-autonomy/code
   python3 -m fault_hunt.plant_fault --diff m4-l3-failsafes.param good.param
   ```

   It must report 0 differences that you cannot explain. Fix that first.
2. Plant a fault:

   ```
   python3 -m fault_hunt.plant_fault good.param --out fault.param
   ```

   The script changes one parameter and hides the answer in `fault.param.answer`. Do not open either file. The possible faults are a reversed RC channel, a wrong frame type, a wrong compass orientation, a disabled failsafe, a disabled fence, a wrong baud rate on TELEM2 and a swapped flight mode.
3. Confirm props are off. Load `fault.param` into the aircraft with the ground station and reboot it.
4. Hunt, in this order, writing down each observation before moving on:
   1. **Pre-arm messages.** Try to arm outdoors or by a window. Copy every message.
   2. **Radio screen.** Move each stick and switch. Does each bar move the right way? Does each switch position show the mode on your tape label?
   3. **Heading.** Point the aircraft's nose at a landmark you can find on the map. Does the ground station's heading agree?
   4. **Motor test** at 5 to 10 percent, props off. Order and direction against the Lesson 1 drawing.
   5. **Companion link.** Start the payload logger or `detector.companion` on the Pi. Does it get a heartbeat?
   6. **RC failsafe ground test** from Lesson 3.
5. Write down your diagnosis: which parameter, and which observation proves it. Commit to it in writing.
6. Only now, save the aircraft's parameters to `suspect.param` and run the diff against `good.param`. Then reveal: `python3 -m fault_hunt.plant_fault --reveal fault.param.answer`.
7. Repeat steps 2 to 6 for a second fault if time allows. Some faults show in no pre-arm message at all. Note which.
8. **Close out. This step is not optional.** Load `good.param`, reboot, save the parameters again and diff against `good.param`. It must read **0 differences**. Delete `fault.param`. Write the close-out line in the build record with the time.

### Part 2: first flights (30 min). Only if the gate is met

**Gate.** All four must be true today: FAA remote pilot certificate held, aircraft registered and marked, Remote ID module serial number on the registration and broadcasting, written permission for this field. If any one is missing, stop here. Write "waiting on legal gate" and the planned date on cards M4-A and M4-B and put them with the Module 5 test cards. Module 5 owns the order: M4-A is flown with TC-05, which is the same first hover, and M4-B waits until TC-10 has passed. Use the 30 minutes to re-run both cards in SITL and tighten their expected numbers. You have completed this session.

The field is open ground away from wildlife. It is not the survey site.

9. Check airspace in an FAA-approved app and note the result in `build-record/flight-log.csv`. Measure the wind. For a first hover the card limit is 4 m/s.
10. Lay out the tarp and stake it. Pick the home point at least 20 m from the tarp. Rebuild the tarp mission for the real coordinates with `survey_grid.py` and fly it in SITL at that location before you fit props.
11. Run the parameter diff one more time. 0 differences.
12. Fit props. Check each one against the Lesson 1 drawing: direction and tightness. Do the flight check aloud.
13. **Card M4-A, first hover.** Mode switch in Stabilize or Loiter as the card says. Arm, lift to 1 to 2 m, hold 30 seconds, land, disarm. Follow the abort criteria without debate. Battery out. Read the learned hover throttle and download the log.
14. Look at the log before flying again: hover throttle, vibration levels, any messages. If hover throttle is above 50% or the aircraft oscillated, stop for today and take the log to Module 5.
15. **Card M4-B, tarp mission**, only if M4-A passed cleanly. Companion enabled, channel 8 on, `--min-height 10`. Thumb near the mode switch for the whole flight. Fly the card.
16. Battery out, props off. Fill in both cards and the flight log row before leaving the field.

**Definition of done**

- At least one planted fault found, with your written diagnosis made **before** the diff, and the observation that proved it.
- After close-out the parameter diff against `good.param` reads **0 differences**.
- Either: M4-A flown, 30 seconds at 1 to 2 m, hover throttle recorded and **50% or less**, and M4-B flown with one pause at **15 m plus or minus 2 m**. Or: both cards marked "waiting on legal gate" with a planned date and filed with the Module 5 cards.

## 3. Predict and explain (10 min)

Before step 6, you wrote your diagnosis. Was it right? Which observation would have found each of the other possible faults, and which faults produce no pre-arm message?

If you flew: before M4-A you wrote the expected hover throttle on the card from the Module 3 thrust stand numbers. Compare it with the learned value and explain the difference aloud. Use the tutor prompt in [tutor/lesson-4.md](tutor/lesson-4.md), section "Build Session B".

## 4. Industry note (5 min)

Maintenance organizations require an independent check after any work that touches flight controls: a second qualified person confirms the controls move the right way before the aircraft is released. In US civil maintenance the idea appears in 14 CFR 43.13 (work must return the aircraft to its original or properly altered condition) and in operators' duplicate inspection procedures. Software configuration often gets no such check, although a reversed channel in a parameter file is the same fault as crossed cables.

One improvement: treat a parameter load like control rigging. After any load, a fixed "controls free and correct" script runs the radio screen check, the motor test and the parameter diff, and a second person, or a second tool, signs it. Your close-out in step 8 is the one-person version.

## 5. Log entry (5 min)

One line in [BUILD_LOG.md](../BUILD_LOG.md): the planted fault, how long it took to find and what found it. One photo: the diff output showing the single changed parameter. If you flew, add the hover photo. Fill in the [PROGRESS.md](../PROGRESS.md) row with minutes to find the fault, and either the hover throttle or "waiting on legal gate".

### Sources

- [ArduPilot: Pre-arm safety checks](https://ardupilot.org/copter/docs/common-prearm-safety-checks.html)
- [ArduPilot: Mission Planner configuration and tuning](https://ardupilot.org/planner/docs/mission-planner-configuration-and-tuning.html) (save, load and compare parameter files)
- [ArduPilot: Initial tuning flight](https://ardupilot.org/copter/docs/initial-tuning-flight.html)
- [FAA: Remote ID](https://www.faa.gov/uas/getting_started/remote_id)
- [FAA: Recreational flyers and community-based organizations](https://www.faa.gov/uas/recreational_flyers) (why the recreational exception does not apply, see the module README)
- [14 CFR 43.13, Performance rules (general)](https://www.ecfr.gov/current/title-14/chapter-I/subchapter-C/part-43/section-43.13)

The ArduPilot and FAA pages were read on 2026-12-06, and the text of 14 CFR 43.13 through the eCFR API. See [TO-VERIFY.md](TO-VERIFY.md) for what was confirmed and what is still open.
