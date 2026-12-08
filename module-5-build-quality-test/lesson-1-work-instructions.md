# Lesson 1: How aircraft are built: work instructions, inspection points and traceability

**Goal:** write a work instruction, do the work from it alone, then inspect the whole aircraft against your own drawings and record every part by serial number.

**Mission requirements served:** MR-6 (the payload power wire W2 keeps the camera and logger alive for the whole transect), MR-11 (the Remote ID serial number in your record must match the FAA registration), and every other requirement indirectly, because an aircraft that does not match its drawings has not been tested.

**You need**

- The aircraft, props off, and one battery
- Your Module 1 drawings and wire list from `build-record/drawings/`
- Ratcheting crimp tool, strippers, spare contacts and wire of the kind used on W2, heat shrink, multimeter, smoke stopper, cell checker
- Templates: [work-instruction.md](templates/work-instruction.md), [nonconformance-report.md](templates/nonconformance-report.md), [inspection-checklist.md](templates/inspection-checklist.md)
- Phone camera, fine marker, and yellow heat shrink or masking tape for labels

> **Safety check.** Do the power check in [SAFETY.md](../SAFETY.md) before connecting a battery. Props off.

## 1. On the job (3 min)

A technician on an assembly line installs a harness she has never seen before. She does it correctly because the instruction in front of her gives the strip length, the tool setting and the point where she must stop and call an inspector. Six months later a connector lot is found to be bad, and the shop finds every aircraft that holds one in an afternoon, because each lot number was written down when the part went in.

## 2. Concept (12 min)

A hobby build lives in the builder's head. An aircraft build lives on paper, so a second person can check it. Seven terms carry most of it.

**Work instruction.** A written procedure for one step: what to do, in what order, with which tool at which setting, and what the finished work must look like. It names the drawing revision it builds to. If the instruction is wrong, you change the instruction, then do the work. You do not improvise at the bench.

**Traveler** (also called a router). The list of every step for one part or one aircraft, in order. It moves with the hardware. Each step is signed when done. Your course traveler is PROGRESS.md plus the build record.

**Inspection point and buy-off.** A place in the instruction where work stops until someone looks. The inspector signs or stamps the step. That signature is the buy-off. The point sits where a defect is about to be hidden, for example before heat shrink covers a crimp.

**Nonconformance report (NCR).** A record of any mismatch between the hardware and its drawing or instruction. It says what was found, and then someone with authority decides: rework to the drawing, repair, use as is, or scrap. The aircraft does not move on with an open NCR.

**Traceability.** Writing down the serial number (one part) or lot number (one batch) of what was installed. It lets you go from a failed part to every aircraft that has its siblings.

**Configuration control.** The drawings change first, with a new revision letter, and the aircraft follows. At any moment the aircraft matches one known revision.

**Conformity inspection.** A check of the finished hardware against its drawings, item by item. The question is never "does it look right". It is "does it match".

These ideas appear in public sources. The FAA's rule for production approval holders, 14 CFR 21.137, lists required quality system elements including design data control, document control, inspection and testing, and nonconforming product control. AS9100 is the aerospace industry's quality management standard and covers the same ground. FAA AC 43.13-1B describes acceptable inspection and repair practices for aircraft without a maker's manual.

You are one person, so you cannot be your own independent inspector. The substitutes: time (inspect the next day), a photo reviewed by the tutor prompt, or a second person.

![How one build step is controlled](diagrams/l1-build-record-chain.svg)

**Picture it.** Think of a house being built. The inspector looks at the wiring in a wall before the drywall goes up, because after that nobody can see it. The wiring is your crimp, the drywall is the heat shrink or housing, the inspector's signature on the permit card is the buy-off, and the permit card that stays at the site is the traveler. If the wiring does not match the plans, the plans are changed and approved first or the wiring is redone, which is the nonconformance report and configuration control. Where the picture breaks: a building inspector is always another person, and you are one person, so your inspection point relies on a night's gap, a photo for the tutor prompt or a second pair of eyes.

## 3. Bench demo (20 min)

You write a work instruction and prove it on a practice wire before it touches the aircraft.

**Stage 1: write WI-001 (10 min).**

![Parts of a work instruction](diagrams/l1-demo-1-work-instruction.svg)

1. Copy [templates/work-instruction.md](templates/work-instruction.md) to `build-record/inspections/YYYY-MM-DD-wi-001-w2-crimp.md`.
2. Title it "Re-terminate W2 at the BEC input". If your W2 has no crimp there (Module 1 solders the BEC leads and crimps the 0.1 inch contacts at plug P-PI on the Pi end), choose a crimped W2 contact at P-PI and change the title.
3. Fill in the reference line with the revision letter of your wire list and harness drawing.
4. Take the wire gauge, color, contact type and pin names from your wire list. Write them into the instruction. Do not write them from memory.
5. Write the steps. One action per step. Each step that can have a number gets one: strip length in millimeters (measure the contact's conductor barrel and write that), tool die or setting, heat shrink length.
6. Write acceptance criteria you can see or measure. Use the diagram in stage 2.
7. Put a HOLD inspection point after the crimp and before any cover goes on.
8. Add the power-off step at the top (battery disconnected, voltage across W2 measured as 0 V) and the power-up check at the bottom (smoke stopper in line, 5 V measured at the BEC output).

**Stage 2: prove it on a practice wire (10 min).**

![W2 and the crimp to inspect](diagrams/l1-demo-2-w2-termination.svg)

1. Cut 100 mm of the same wire. Hand the instruction to yourself as if you had never seen the job. Do only what is written.
2. Each time you do something the page does not say, stop. Add the missing step to the instruction. Count these gaps.
3. At the HOLD, inspect against your criteria with the phone camera zoomed in: all strands inside the conductor crimp, strand ends just visible past it, insulation gripped by the insulation crimp, no insulation under the conductor crimp, contact not bent.
4. Pull the practice crimp by hand, firmly, along the wire. It must not move.
5. Raise the instruction to Rev B with the gaps fixed. Write the gap count in the revision note.

## 4. Build task (35 min)

**Part A: perform WI-001 on the aircraft (10 min).**

1. Follow WI-001 Rev B on the real W2. Battery disconnected. Sign each step as you finish it.
2. At the HOLD, take the photo `wi-001-crimp-before-cover` and get a buy-off: the tutor prompt's photo review, a second person, or yourself after a 10 minute break doing Part C. Then cover the joint.
3. Power-up check with the smoke stopper in line. Measure the BEC output. Write the reading on the instruction.

**Part B: conformity inspection (15 min).**

1. Copy Part B of [templates/inspection-checklist.md](templates/inspection-checklist.md) to `build-record/inspections/YYYY-MM-DD-conformity.md`.
2. Go wire by wire through your wire list: W1, W2, W3, W4, W6, W7, W8, W9. (W5 is retired. Confirm no leftover W5 wire or label is on the aircraft.) For each wire check both ends against the drawing: connector, port name, pin order, color, gauge, label present at both ends, routing clear of edges and props.
3. W3: confirm it has TX, RX and ground only, and no wire in the 5 V position.
4. W8: confirm it lands on TELEM3 and carries 5 V, TX, RX and ground.
5. Go item by item through the drawings for the pod and frame: every fastener shown is present, every part is the one drawn.
6. For **every** mismatch raise an NCR from [templates/nonconformance-report.md](templates/nonconformance-report.md), numbered NCR-001 onward. This includes cases where the aircraft is right and the drawing is wrong. Then the disposition is "update drawing to Rev __".
7. Close each NCR: fix, re-inspect, sign. Anything you cannot close today is listed as carry over in PROGRESS.md.

**Part C: parts traceability table (10 min).**

1. Create `build-record/parts/traceability.md` with the columns: item, maker and model, serial or lot number, where the number is marked, position on aircraft, date installed, photo file.
2. Record: Pixhawk 6C, PM02 power module, M10 GPS, SiK telemetry radio (air and ground units), ExpressLRS receiver and transmitter, **Remote ID module**, both batteries, four motors, four ESCs, Raspberry Pi, camera.
3. Where a part has no serial number (motors and batteries often have none), apply your own label, for example `MOT-1` to `MOT-4` by ArduPilot motor number and `BAT-A`, `BAT-B`. Write "own ID" in the table.
4. Compare the Remote ID module's serial number, character by character, with the one on your FAA registration, if you have registered. A mismatch is an NCR.

**Definition of done**

- WI-001 is signed on every step, with a bought-off inspection point, and the BEC output reads inside the limits on your Module 1 test card with the Pi connected (if that card gives none, use 4.9 V to 5.3 V).
- Every wire on the wire list has a pass or an NCR against it. Open NCR count is zero, or each open one is listed as carry over.
- The traceability table has a number and a photo for every item in step 2.

## 5. Predict and explain (10 min)

Before the conformity inspection, write down in your build log:

1. How many mismatches you expect to find between the aircraft and your drawings.
2. Which wire you expect to be the worst.
3. How many gaps you expect in your first draft work instruction.

Then compare with the NCR count and the gap count. Explain aloud, to the tutor prompt in [tutor/lesson-1.md](tutor/lesson-1.md), the path from a drawing to a signed record, and what an NCR is for. Paste in your numbers.

## 6. Industry note (5 min)

Shops that hold an FAA production approval must run a quality system with the elements in 14 CFR 21.137, and most aerospace suppliers are certified to AS9100. In practice that means released work instructions under revision control, travelers signed step by step, inspection stamps tied to named people, and NCRs decided by a review board. Much of this still runs on paper or on scanned paper, and a signature shows that a step was signed, not how it was done.

**One way it could be better:** digital work instructions that capture a photo and the tool reading at each inspection point, stored with the serial number. The buy-off then carries its own evidence, and a later reviewer can look at the crimp itself and not only at a stamp. You did a small version of this today with your phone.

## 7. Log entry (5 min)

- BUILD_LOG.md: one line (what the conformity inspection found that surprised you, and what fixed it) and one photo.
- PROGRESS.md: the row for Module 5 Lesson 1, with the NCR count (raised, closed, open) and the BEC reading.

### Sources

- [14 CFR 21.137, Quality system](https://www.ecfr.gov/current/title-14/chapter-I/subchapter-C/part-21/subpart-G/section-21.137). Read through the eCFR on 2026-12-06. Its list runs from (a) design data control to (o), and includes document control, supplier control, manufacturing process control, inspecting and testing, nonconforming product and article control, handling and storage, and control of quality records.
- [FAA AC 21-43A, Production Under 14 CFR Part 21, Subparts F, G, K, and O](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_21-43A.pdf), dated 10/01/15. FAA guidance on quality systems for production approval holders. Opened 2026-12-06 to confirm the number and title.
- [FAA AC 43.13-1B, Acceptable Methods, Techniques, and Practices: Aircraft Inspection and Repair](https://www.faa.gov/regulations_policies/advisory_circulars/index.cfm/go/document.information/documentid/99861). The FAA page for it was opened 2026-12-06 and carries this number and title.
- [SAE AS9100D, Quality Management Systems: Requirements for Aviation, Space, and Defense Organizations](https://www.sae.org/standards/content/as9100d/). A paid standard, described here only in general terms. See TO-VERIFY.md item 6.
- [AIRCRAFT.md](../AIRCRAFT.md) wire list.
