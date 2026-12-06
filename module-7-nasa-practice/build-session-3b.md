# Module 7, Build Session 3B: Rework, reinspection and return to service

**Goal:** fix every rejected item on W2, W3 and W8, reinspect each fix to the same criteria, and prove the aircraft works again.

**Mission requirements served:** MR-6, MR-7, MR-9, through the three cables.

**You need**

- The findings sheet with dispositions, and the parts list from Session 3A
- Your Module 1 drawing, wire list and the Module 1 lesson diagrams for each cable
- Crimp tool, terminals, wire, heat shrink, ties, edge protection (sleeving or grommet strip), labels
- Soldering iron and fume extraction if a W2 joint is being redone, safety glasses
- Loupe or microscope, multimeter, smoke stopper, one battery
- Transmitter, laptop with the ground station

> **Safety check.** Do the power check in [SAFETY.md](../SAFETY.md) before connecting a battery. Props off.

The battery stays out of the airframe until Step 4. All rework is done with no power on the aircraft.

## 1. On the job (3 min)

A technician finds a chafed wire, re-sleeves it, and signs the finding off. Two flights later the aircraft loses its payload. The re-sleeved wire was fine. In getting to it, a neighboring connector had been unplugged and put back one position over. Rework is the most common source of new defects, which is why a fix is not closed by doing it. It is closed by inspecting it and re-testing what it touched.

## 2. Build task (70 min)

### Step 1. Plan the rework (5 min)

1. Sort the findings: all `replace` and `rework` items, grouped by cable.
2. For each, write on the findings sheet's rework table what you will do. If one cable has three or more rework findings at one end, change its disposition to replace that end, or the whole cable. A patched cable has more joints to fail than a new one.
3. For any change that makes the cable differ from the drawing (a new length, a different route, an added sleeve), mark up the drawing first. The drawing changes before the wire does.

### Step 2. Rework, one cable at a time (35 min)

Work one cable to completion before starting the next, so nothing is left half open. Follow your Module 1 drawing and the Module 1 lesson diagram for that cable for every pin and color. Do not work from memory.

For each crimp you remake:

1. Make one sample crimp first with the same terminal and wire. Inspect it. If it fails C1 to C4, fix the technique before touching the harness.
2. Cut the old terminal off. Never re-crimp a used terminal.
3. Strip, crimp, and **inspect and photograph the new crimp under magnification before it goes into a housing**. After insertion it cannot be seen again.
4. Insert it in the position the drawing gives. Tug gently by hand to confirm the latch holds. This is a seating check, not a pull test.

For each cable-run finding:

- Bend too tight: re-route, or lengthen at the next replacement. Do not just push the bend somewhere else.
- Chafe point: add edge protection at the edge, and a tie that holds the cable off it. If the insulation is cut through to copper, the wire is replaced, not sleeved.
- Tie spacing: add ties to meet the spacing in your criteria table. Snug, not crushing the insulation.
- No strain relief: add a tie or adhesive mount within a few centimeters of the connector so the joint carries no load.
- Labels: remake to match the drawing, both ends.

If a W2 solder joint is being redone, wear safety glasses, use fume extraction, and check with the multimeter afterward that positive and negative are not bridged.

### Step 3. Reinspect (15 min)

Reinspect every reworked item against the **same criterion** that rejected it, under the same magnification, and fill the reinspection columns. Then look at everything within reach of the rework: adjacent pins, the next connector along, any tie you cut.

1. A reworked item either passes or gets a new finding number. Do not edit the old finding to say it passed.
2. Check each cable's pin order end to end with the multimeter on continuity, against the drawing:
   - W3: TELEM2 TX to Pi RX, TELEM2 RX to Pi TX, ground to ground. No continuity from the TELEM2 5 V pin to anything on the Pi.
   - W8: TX to RX, RX to TX, 5 V to 5 V, ground to ground.
   - W2: positive to positive through the fuse, negative to negative, and no continuity between positive and negative.
3. Reinstall the cables on the photographed routes. Check no cable can reach a propeller arc. Fit a propeller by hand, unpowered, turn it one full turn at each motor to check, then **take it off again**.

### Step 4. Return to service (15 min)

1. Power check from SAFETY.md. **Smoke stopper in line.** Battery on.
2. Watch the smoke stopper's indicator for 10 seconds. If it shows a fault, battery off at once and back to Step 3.
3. Measure the BEC output at the Pi end of W2 with the multimeter. Predict the reading first. Record it.
4. Ground station: connects, shows GPS status.
5. Transmitter on: the ground station shows stick movement. W8 is good.
6. Start the payload logger: it reports position and takes one photo with a position stamp. W3 is good.
7. Wiggle test. With everything running, gently flex each of the three cables at each end while watching the logger output and the ground station. Any dropout is a new finding.
8. Battery off. Remove the smoke stopper for storage.

### Close-out

Tick the close-out checklist on the findings sheet. Update the drawing's revision and date if it changed. Add one line to the verification matrix for any requirement whose evidence is this inspection.

**Definition of done**

- **Zero open findings**: every finding is accept, or reworked and reinspected with a pass, or replaced and reinspected with a pass.
- BEC output measured at the Pi: record the voltage. It must be within the range the Pi and your BEC's documentation give, which you looked up in Module 1.
- The return-to-service checks 4 to 7 all passed, with the wiggle test showing no dropout.
- The drawing matches the aircraft, and its revision is on the findings sheet.

## 3. Predict and explain (10 min)

Before Step 3, write: **how many new findings will reinspection produce?** Most people write zero. Compare with what you found. Also compare the predicted and measured BEC voltage.

Use [tutor/lesson-3.md](tutor/lesson-3.md) and explain: one rework from finding to close-out, and what the wiggle test can and cannot show.

## 4. Industry note (5 min)

In aerospace work, a defect is documented, given a disposition by someone with the authority to give it, reworked to a written procedure, and reinspected by an inspector, with the record kept for the life of the hardware. The workmanship standards treat rework and repair as separate things. NASA-STD-8739.4A defines rework as action that makes a nonconforming product "conform to the requirements", and repair as action that makes it "acceptable for the intended use". NASA-STD-8739.6B (section 6.8) allows rework if each case is recorded, and requires a repair to be approved by a material review board before it is done.

A small shop fixes the wire and moves on. Nothing records that the cable was ever opened.

**One improvement.** Keep the distinction even if you keep nothing else. When a fix leaves the cable different from the drawing, either change the drawing or call it a repair and write down who accepted it. The cost is a line of text. The benefit comes a year later, when someone, likely you, is troubleshooting against a drawing and needs it to be true.

## 5. Log entry (5 min)

- **BUILD_LOG.md:** one line. What rework broke, or nearly broke, and how reinspection caught it. Photo: one new crimp through the magnifier, before insertion.
- **PROGRESS.md:** findings closed, new findings from reinspection, BEC voltage at the Pi.

### Sources

Opened and read on 2026-12-06. Details in [TO-VERIFY.md](TO-VERIFY.md).

- NASA-STD-8739.4A with Change 4, definitions in section 3.2: <https://standards.nasa.gov/standard/nasa/nasa-std-87394>
- NASA-STD-8739.6B, Implementation Requirements for NASA Workmanship Standards, section 6.8: <https://standards.nasa.gov/standard/nasa/nasa-std-87396>

Used directly:

- [AIRCRAFT.md](../AIRCRAFT.md) wire list. [SAFETY.md](../SAFETY.md) power check and smoke stopper rule. The Module 1 lessons for each cable's wiring diagram: [Module 1](../module-1-electricity-wiring/README.md).
