# Module 7, Lesson 2: Failure analysis

**Goal:** list what can go wrong with this aircraft on this survey, what catches each failure, and which test proves it.

**Mission requirements served:** MR-3 (height limits), MR-6 (position stamp), MR-7 (battery reserve), MR-9 (aircraft in sight), MR-10 (wildlife).

**You need**

- The aircraft with props off, one battery, the smoke stopper
- Transmitter, laptop with the ground station and the SiK radio
- A way to see the payload logger's output (SSH to the Pi, or a screen)
- `templates/fmea.csv`, `code/tools/fault_draw.py`
- Paper and pencil for the fault tree

> **Safety check.** Do the power check in [SAFETY.md](../SAFETY.md) before connecting a battery. Props off.

## 1. On the job (3 min)

A field team flies a marsh survey with the geofence on and feels covered. The GPS antenna cable works loose, the position estimate degrades, and the fence, which needs a position to act on, does nothing. The pilot recovers the aircraft by hand. Back at the shop they find their risk list had "GPS loss" and "fly-away" as two rows, each with a mitigation, and nobody had noticed that one mitigation depended on the thing that failed in the other.

## 2. Concept (12 min)

A **failure modes and effects analysis** (FMEA) is a table built from the bottom up. You go through the system part by part and ask of each: how can this stop doing its job (the **failure mode**), why would it (the **cause**), what happens right there (the **local effect**), and what happens to the mission (the **mission effect**). Then three more columns that make the table useful:

- **Detection:** what notices, and how soon. A failsafe, a telemetry value, an event, the pilot's eyes.
- **Mitigation:** what limits the harm once it happens, or makes it less likely.
- **Proving test:** the test that shows the detection and mitigation work. A mitigation nobody has tested is a hope.

![One FMEA row read left to right](diagrams/fmea-chain.svg)

To sort the rows, score each on two scales. These are this course's scales. NASA projects define their own.

| Score | Severity (the mission effect) | Likelihood (the cause) |
| --- | --- | --- |
| 1 | No effect on the survey | Hard to imagine in 100 flights |
| 2 | Some data lost, refly one line | Might happen once in 100 flights |
| 3 | Survey flight lost, aircraft unharmed | Once in 20 flights |
| 4 | Aircraft damaged | Once in 5 flights |
| 5 | Harm to a person or an animal, aircraft leaves the area, or a rule is broken | Most flights |

**Risk = severity x likelihood**, from 1 to 25. The rule for this aircraft: any row with **severity 5, or risk 10 or more**, must have a proving test that has been run and passed. Likelihood scores are guesses. Severity is not, which is why severity 5 rows get tested whatever their risk number.

A **fault tree** works the other way, from the top down. Start with one bad outcome, the **top event**, and ask what combinations of failures produce it. An **OR** gate means any one input is enough. An **AND** gate means all inputs are needed, which is how barriers such as a geofence appear. The tree's value is that it shows a **common cause**: one failure that sits under both sides of an AND gate and so defeats the barrier along with the thing it guards.

The FMEA finds the failures. The fault tree shows which ones combine.

**Picture it.** Think of fire safety in a house. The FMEA is a walk from room to room: at the stove you ask how it could start a fire (failure mode), why (cause), what burns first (local effect) and what happens to the people in the house (mission effect), then what notices (the smoke alarm is detection), what limits the harm (a closed door and an extinguisher are mitigation) and how you know those work (pressing the alarm's test button and holding a fire drill are the proving tests). The fault tree starts from the other end, with the top event "someone is hurt by a fire", which needs a fire AND a silent alarm. If the alarm is wired to the same circuit that started the fire, one electrical fault sits under both sides of that AND gate, and that is a common cause. Where the picture breaks: house fires have decades of statistics behind them, while your likelihood scores are guesses from a handful of flights, which is why the severity 5 rule does not depend on them.

## 3. Bench demo (20 min)

Take two rows from the template FMEA and make them happen on the bench, props off. For each, write the prediction, then watch what detects it.

### Stage 1: row F-02, pilot link lost (10 min)

![Radio control link loss on the bench](diagrams/demo-stage-1-rc-loss.svg)

1. Props off. Power check. Battery on, through the smoke stopper if any wiring changed since the last power-up.
2. Transmitter on. Ground station connected over the SiK radio. Confirm the ground station shows stick movement.
3. Leave the aircraft **disarmed**. This demo is about detection, not about the failsafe action. The action is tested in SITL in Build Session 2A.
4. Predict in writing: what exact text or indicator will the ground station show when the transmitter is switched off, and after how many seconds?
5. Start a stopwatch and switch the transmitter off.
6. Record the exact text and the time. Switch the transmitter back on and record how long the indication takes to clear.
7. Open `fmea.csv` row F-02. Does the detection column say what you just saw? Correct it to the exact wording.

### Stage 2: row F-04, MAVLink cable W3 open (10 min)

![W3 unplugged at the Pixhawk end](diagrams/demo-stage-2-position-lost.svg)

1. **Battery off.** Wait for the Pixhawk lights to go out. No connector on this aircraft is pulled with power on.
2. Unplug W3 at the Pixhawk TELEM2 port. Grip the connector housing, not the wires.
3. Predict in writing: what will the payload logger report, and within how many seconds of starting? Will the ground station show anything at all?
4. Power check. Battery on, through the smoke stopper. Start the payload logger on the Pi.
5. Record what the logger prints or logs, and what the ground station shows.
6. Battery off. Plug W3 back in until the latch clicks. Battery on, start the logger, confirm it reports position again.

The second half of the prediction is the lesson. The payload detects this failure. The pilot, looking at the ground station, very likely sees nothing. Write that in the detection column as it is: "Logger reports it. Pilot is not told."

## 4. Build task (35 min)

Write the FMEA and one fault tree for your aircraft.

1. Copy `templates/fmea.csv` to `build-record/verification/fmea.csv`.
2. **Finish the worked rows** (5 min). F-05 needs an in-flight detection and a proving test. F-07 and F-08 are empty.
3. **Add rows until all eight areas have at least two** (20 min): power, propulsion, navigation, links, payload, software, operator, wildlife interaction. Sources for causes, in this order:
   - BUILD_LOG.md. Everything that already broke is a cause with a known likelihood.
   - The wire list. For each of W1 to W9 (W5 is retired): open, shorted, wrong pin.
   - The Module 5 test cards. Anything a card checks is a failure someone expected.
   - MR-9 and MR-10. Wind over the limit, losing sight of the aircraft, a bird approaching, a person walking into the site.
   - You. Wrong mission uploaded, wrong battery, skipped checklist line, flying tired.
4. Score every row. Multiply. Mark each row that meets the rule: severity 5, or risk 10 or more.
5. For every marked row, write the proving test. Start it with `SITL:` or `Bench, props off:` or `Demonstration:` so `fault_draw.py` can sort it.
6. **Draw the fault tree** (10 min) for the top event **"aircraft leaves the survey area"**. Start from this one and replace each leaf with row IDs from your own FMEA:

![Fault tree for the aircraft leaving the survey area](diagrams/fault-tree-leaves-area.svg)

   Then look for any row ID that appears under both branch A and branch B. Circle it. That is a common cause, and its mitigation cannot be the geofence.
7. Run:

```bash
python3 module-7-nasa-practice/code/tools/fault_draw.py build-record/verification/fmea.csv --count 99
```

**Definition of done**

- The FMEA has **16 rows or more**, with at least 2 in each of the 8 areas, every one scored.
- Every row with severity 5 or risk 10 or more has a proving test. `fault_draw.py` lists no such row under "No proving test yet".
- The fault tree is on paper, photographed into the build record, with an FMEA row ID on every leaf and every common cause circled.
- Rows F-02 and F-04 carry the exact detection wording and times you measured in the bench demo.

## 5. Predict and explain (10 min)

The two predictions are in the bench demo: the ground station's response to the transmitter going off, and who is told when W3 opens. Put predicted and observed side by side in the build record.

Then paste [tutor/lesson-2.md](tutor/lesson-2.md) into an AI assistant and explain aloud: your highest-risk row from cause to proving test, and the common cause your fault tree exposed.

## 6. Industry note (5 min)

NASA flight projects do failure analysis as a formal reliability task. Goddard Space Flight Center publishes a handbook for it (GSFC-HDBK-8004, Guideline for Failure Modes and Effects Analysis and Risk Assessment, approved 2024-08-20), which rates each failure mode on severity, likelihood of occurrence and its detection or prevention provisions. NASA's Fault Tree Handbook with Aerospace Applications (2002) is the standard text for the top-down method. On those projects the analysis is done by reliability engineers alongside the design and updated as it changes.

A small aircraft company usually does this once, in a spreadsheet, for a customer or a waiver application, and the file then sits. A field team often has only a preflight checklist, which is an FMEA with every column deleted except mitigation.

**One improvement.** Tie each FMEA row to a test that runs without a person deciding to run it. ArduPilot's SITL can inject failures by parameter, so a script can fly the survey mission in simulation, inject each fault in turn and check the logged mode change against the detection column. Run after every parameter or firmware change, that turns the table from a document into a regression test. Build Session 2A does it by hand so you see each one. Scripting it is the natural next step.

## 7. Log entry (5 min)

- **BUILD_LOG.md:** one line. The failure with no detection that you found today, and the mitigation you chose. Photo: the fault tree.
- **PROGRESS.md:** number of FMEA rows, number marked for proving tests, number of common causes circled.

### Sources

Opened and read on 2026-12-06, see [TO-VERIFY.md](TO-VERIFY.md):

- GSFC-HDBK-8004, Guideline for Failure Modes and Effects Analysis and Risk Assessment, baseline, approved 2024-08-20, active. Record: <https://standards.nasa.gov/standard/GSFC/GSFC-HDBK-8004>. PDF: <https://standards.nasa.gov/sites/default/files/standards/GSFC/Baseline/0/GSFC-HDBK-8004_Approved_1.pdf>
- ArduPilot, Using Simulation Parameters to Control the Simulation: <https://ardupilot.org/dev/docs/SITL_simulation_parameters.html>

Not opened, the hosts could not be reached. Title, version and date are from search results only:

- NASA Fault Tree Handbook with Aerospace Applications, Version 1.1, August 2002: <https://extapps.ksc.nasa.gov/reliability/Documents/Fault_Tree_Handbook_with_Aerospace_Applications_August_2002.pdf>
- NASA Software Engineering Handbook, software failure modes and effects analysis topic: <https://swehb.nasa.gov/x/kABiC>

The severity and likelihood scales and the "severity 5 or risk 10" rule are this course's own. They are not taken from a NASA document.
