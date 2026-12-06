# Module 7, Build Session 2B: Fault hunt

**This is the module's fault hunt.**

**Goal:** have failures from your FMEA planted at random, in SITL and on the bench aircraft, and confirm each one is detected the way the table claims.

**Mission requirements served:** MR-6 (position stamp), MR-9 (pilot can take over), MR-10 (stop and leave), and every FMEA row drawn.

**You need**

- `build-record/verification/fmea.csv` and `code/tools/fault_draw.py`
- Laptop with SITL and the ground station
- The aircraft with **props off**, one battery, the smoke stopper, the transmitter
- A helper for 70 minutes if you can get one. They need no skills beyond following a card. A plan for working alone is given below
- Stopwatch, multimeter, masking tape and a pen for tagging

> **Safety check.** Do the power check in [SAFETY.md](../SAFETY.md) before connecting a battery. Props off.

Three rules for this session, on top of SAFETY.md:

1. **Props stay off, and the aircraft stays disarmed on the bench.**
2. **Every fault on the real aircraft is planted and removed with the battery disconnected.** First power-up after each one goes through the smoke stopper.
3. **Nothing is cut, shorted or forced.** A planted fault is an unplugged connector, a removed fuse, a switched-off radio, a stopped program or a changed setting. Every one gets a strip of masking tape on the airframe with the card number, removed when the fault is.

## 1. On the job (3 min)

A team's failure table says "payload power loss: detected by telemetry." During a pre-season drill a technician pulls the payload fuse without telling the pilot. The pilot flies a complete simulated survey and lands satisfied. The telemetry in question was only shown on a screen nobody had open. The table had been reviewed twice. It took a planted fault to show that "detected" meant "detectable".

## 2. Build task (70 min)

### Step 1. Draw the cards (5 min)

```bash
python3 module-7-nasa-practice/code/tools/fault_draw.py build-record/verification/fmea.csv --count 4 --where sitl > sitl-cards.txt
python3 module-7-nasa-practice/code/tools/fault_draw.py build-record/verification/fmea.csv --count 4 --where bench > bench-cards.txt
```

Do not open the two files. Give them to your helper.

**Working alone:** print the files without reading them, cut the cards apart, fold them and draw one at a time. You will know which fault is planted, so the hunt cannot test your diagnosis. It still tests the thing that matters most, whether the detection in the table fires. Before unfolding each card, write what you believe your weakest detection is. Compare at the end.

If the script says fewer than four bench rows match, your FMEA is short of bench-testable proving tests. Add from this list and draw again:

| Plant (battery disconnected first) | FMEA area |
| --- | --- |
| Unplug W3 at the Pixhawk TELEM2 port | payload |
| Unplug W8 at the Pixhawk TELEM3 port | links |
| Remove the 3 A fuse from W2 | power |
| Unseat the camera ribbon W4 at the Pi | payload |
| Unplug W6 at the Pixhawk GPS1 port | navigation |
| Stop the payload logger service on the Pi (no battery change needed) | software |
| Fill the Pi's SD card to under 1 MB free with a junk file (no battery change needed) | software |
| Set the logger's trigger distance to a wrong value, for example 10 times too large | operator |
| Transmitter switched off, or its battery removed | links |

### Step 2. SITL hunt (25 min, four faults)

1. Start SITL with the aircraft's parameters and fly the survey mission, as in Session 2A.
2. Sit where you can see only the ground station, as you would in the field. The helper sits at the MAVProxy console.
3. For each card: the helper waits a random time between 20 and 90 seconds after you call "on the line", then types the injection.
4. You call out, and the helper writes down with the stopwatch time:
   - the moment you notice anything
   - what you noticed (a message, a mode change, a number, the aircraft's track)
   - your diagnosis: which FMEA row
   - the action you would take as pilot
5. After each, read the card and the FMEA row together. Fill the results table below.

### Step 3. Bench hunt (30 min, four faults)

For each card:

1. You leave the room or turn your back. The battery is disconnected.
2. The helper plants the fault, tapes the card number to the airframe where you will not see it at once, and reconnects nothing.
3. You return and run your **normal pre-flight sequence** from the Module 6 checklist as far as "ready to arm", props off: power check, battery on through the smoke stopper, ground station connected, transmitter on, payload logger started. Do not go looking for the fault. The question is whether your normal procedure and the system's own detection find it.
4. Stop when something flags a problem, or when you reach "ready to arm" with nothing flagged. Record which, and the time from battery on.
5. Only now diagnose. Use the ground station, the logger output and the multimeter. Name the FMEA row.
6. Battery off. The helper shows the card. Restore the aircraft, remove the tape.

A fault that reaches "ready to arm" unflagged is the most valuable result of the session.

### Step 4. Score the table against reality (5 min)

Fill one line per fault in `build-record/verification/fault-hunt-YYYY-MM-DD.md`:

| Card | FMEA row | Detection the table claims | What flagged it | Seconds to flag | Diagnosed correctly? | Claim confirmed? |
| --- | --- | --- | --- | --- | --- | --- |

"Claim confirmed" is yes only if the thing in the detection column is the thing that flagged it. If you noticed only because the aircraft's behavior looked odd, the answer is no, and the row's detection is "pilot notices".

For every "no":

- Correct the FMEA row to what happened.
- If the corrected row has no real detection and is severity 3 or more, add a mitigation and a proving test, and mark `test_status` as `open`.

### Step 5. Restore and prove it (5 min)

1. Battery disconnected. Check every connector listed in the table above is seated and latched: W3, W8, W4, W6, the W2 fuse.
2. Count the tape strips removed. The count must equal the number of bench cards.
3. Delete the junk file. Restore the trigger distance. Restart the logger service.
4. Power check, battery on through the smoke stopper. Confirm: ground station connects, transmitter sticks move the display, GPS gets a fix (near a window or outdoors), the logger takes one photo with a position.

**Definition of done**

- **8 faults** run (4 SITL, 4 bench), or 6 if working alone, each with a line in the results table and a time in seconds.
- Every "claim confirmed: no" has a corrected FMEA row.
- The count of faults that reached "ready to arm" unflagged is written in PROGRESS.md, even if it is zero.
- The restore check in Step 5 passed all four items, and the photo it took is in the build record.

## 3. Predict and explain (10 min)

Before Step 1, write: **how many of the eight detection claims will be confirmed, and which FMEA area will do worst?** After Step 4, compare.

Use [tutor/lesson-2.md](tutor/lesson-2.md) and explain the worst miss: why the table claimed a detection that did not fire, and what in your method of writing the table let that through.

## 4. Industry note (5 min)

Flight operations teams commonly rehearse with injected faults before a mission: one group plants anomalies in a rehearsal and the flight team has to detect and respond in real time. Software teams do the same thing under the name fault injection. This is general practice described here from the author's knowledge, not from a document looked up for this lesson. In each case the rule is the one you followed: the people being tested do not choose the fault.

Small operators almost never do this. The aircraft is the only one they have, and breaking it on purpose feels wrong.

**One improvement.** Your session shows it costs an hour and breaks nothing if the faults are limited to unplugging, switching off and mis-setting. A team could make a four-card bench hunt part of the first day of each field season and after any maintenance, and keep the results tables. Over a few seasons the "seconds to flag" column becomes real data for the likelihood and detection columns that today are guesses.

## 5. Log entry (5 min)

- **BUILD_LOG.md:** one line. The fault that was not detected as claimed, and the fix. Photo: the aircraft with one fault tag on it, before removal.
- **PROGRESS.md:** faults run, claims confirmed, faults that reached "ready to arm" unflagged.

### Sources

Opened only as search excerpts, see [TO-VERIFY.md](TO-VERIFY.md):

- ArduPilot, Using Simulation Parameters to Control the Simulation: <https://ardupilot.org/dev/docs/SITL_simulation_parameters.html>

Used directly:

- [AIRCRAFT.md](../AIRCRAFT.md) wire list for every connector named here. [SAFETY.md](../SAFETY.md) for the power-up rules.
