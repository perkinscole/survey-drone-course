# Build Session A: power distribution

**Goal:** assemble the kit's power distribution (W1, PM02, PDB, ESC power leads), find and record the tap for W2, build the W2 source leg, and prove the voltage at seven nodes against your predictions. No motor turns.

**Serves:** MR-7 and MR-8 (the power path every later measurement depends on), and design rule 8: nothing goes in without being drawn and recorded.

**You need**

- 4S pack, cell checker, smoke stopper, multimeter, T1, R-LOAD, jumper wires
- PM02 with its 6 pin cable, PDB, the four arms with motors and ESCs, Pixhawk 6C
- BEC, inline fuse holder, 3 A fuse, 20 AWG red and black wire, 22 AWG red and black wire, XT30 connectors
- Soldering iron, solder, heat shrink, strippers, side cutters, safety glasses, a fine marker for labels (written on yellow heat shrink or masking tape)
- Your Lesson 2 power budget. Paper and pen

> **Safety check.** Do the power check in [SAFETY.md](../SAFETY.md) before connecting a battery. Props off.

Props stay in their bag for this whole module. The ESC signal leads (W9) stay unplugged from the Pixhawk, so no motor can be commanded. Motors may beep when the ESCs get power. That is the ESC pulsing the windings, not rotation.

## 1. On the job (3 min)

A technician is handed a new airframe and told to power it. She does not plug in a battery and look for smoke. She writes down what every point should read, limits the current, powers one stage at a time and compares. The first stage that disagrees with her list is where the fault is. Finding it takes two minutes instead of a burned board and an afternoon.

## 2. Build task (70 min)

![Battery, smoke stopper, PM02, PDB with four ESC sockets, the Pixhawk on the PM02 cable with T1 on TELEM2, and the W2 source leg with fuse F1 and the BEC. Test nodes N1 to N7 are marked](diagrams/a-power-distribution.svg)

**Step 1. Draw it first (5 min)**

On paper, sketch the power path in the diagram above from your own parts: battery, PM02, PDB, four ESCs, W2 tap, F1, BEC. Mark N1 to N7. Photograph it into `build-record/drawings/m1-a-power-sketch.jpg`. Lesson 3 replaces this sketch with the real schematic.

**Step 2. Find the W2 tap (5 min)**

AIRCRAFT.md names a spare XT30 output on the board as the tap. Holybro describes the board's XT30 plugs as being for the ESCs and for peripherals, and its Pixhawk 6C sample wiring diagram draws a regulator fed from one. You confirm it now, by looking at your board.

1. Inspect both faces of the PDB under the lamp. Photograph both.
2. Choose the first of these that your board has:
   - **A. A spare socket** of the same type the ESCs plug into (XT30). W2-P1 is then the XT30 half that mates with it. Before you solder, find which contact of the spare socket is plus: battery unplugged, meter on continuity, one probe on the spare contact and the other on the red wire's contact in the board's battery plug. Do not rely on the molded marks alone.
   - **B. A spare pair of solder pads** marked plus and minus. W2-P1 is then two soldered joints.
   - **C. Neither.** Tap at the battery input pads, where W1 arrives, by soldering alongside the existing leads.
3. Write the choice, the markings printed beside it and the photo name in `build-record/parts/pdb-tap.md`.
4. If your board has no spare socket, add a carry-over in PROGRESS.md: "AIRCRAFT.md W2 row: tap is ____". The course builder corrects the shared file.

Whichever tap you use, F1 sits within 10 cm of it.

**Step 3. Assemble the kit power path (10 min)**

1. Lay the PDB on the mat, or fit it to the bottom plate if the kit manual has you do that first. Nothing metal under it.
2. PM02 output to the PDB input. This is the second half of W1.
3. Plug each ESC power lead into a PDB socket. Follow the kit manual for which arm goes where.
4. PM02 6 pin cable to Pixhawk **POWER1**. T1 into **TELEM2**.
5. Check that all four ESC signal leads are loose and not touching anything.

**Step 4. Build the W2 source leg (25 min)**

Glasses on. Fan on. Slide heat shrink onto the wire **before** you make each joint.

1. Cut 20 AWG red and black, 25 cm each.
2. Fit W2-P1 to suit your tap. For an XT30: tin the wire and the cup, heat the cup, feed the wire, hold still until it sets. Red to plus, black to minus. Shrink a sleeve over each joint.
3. Cut the red wire 8 cm from W2-P1. Splice the fuse holder into the gap: strip 8 mm, lay the two ends side by side overlapping, solder, shrink a sleeve over each splice. Fuse out for now.
4. Read the pad names on your BEC. Solder red to the input pad and black to the input ground pad.
5. Cut 22 AWG red and black, 20 cm each. Solder red to the BEC output pad and black to the output ground pad. Leave the far ends bare, bent apart and taped. Lesson 4 trims and crimps them.
6. Inspect each joint: shiny, wire outline visible, no blob, no stray strand. Redo any that fails.
7. Label the source leg **W2 PDB** next to W2-P1.

**Step 5. Checks before power (5 min)**

Battery unplugged. W2-P1 not connected to the PDB yet.

1. Fuse in. Continuity from W2-P1 plus to the BEC input pad: beep.
2. Continuity from W2-P1 minus to the BEC input ground pad: beep.
3. Meter on ohms across W2-P1 plus and minus. The reading may climb as the BEC's capacitor charges. It must not sit near 0 ohm.
4. Across the two bare 22 AWG ends: not near 0 ohm.
5. Connect W2-P1 to the tap.

**Step 6. Predict, then power (15 min)**

Create `build-record/test-cards/m1-a-node-voltages.md`. Read the pack with the checker. Fill the Predicted column **before** connecting the battery. Use the smoke stopper drop you measured in Lesson 1.

| Node | Where the probes go | Predicted | Measured | Limit |
| --- | --- | --- | --- | --- |
| N1 | Pack, by the checker | | | 14.0 to 16.8 V, no cell under 3.50 V |
| N2 | After the smoke stopper (PM02 input side) | | | N1 minus the stopper drop |
| N3 | PDB input pads | | | within 0.1 V of N2 |
| N4 | Each ESC socket or pad, four readings | | | each within 0.1 V of N3 |
| N5 | T1-1 to T1-6 | | | 4.9 to 5.4 V |
| N6 | BEC input pad to input ground, after F1 | | | within 0.1 V of N3 |
| N7 | The two bare 22 AWG ends | | | 4.8 to 5.2 V, or the range on your BEC's page |

1. Connect battery, smoke stopper, PM02. Watch the stopper for 5 seconds. If it trips or glows steadily, unplug and find out why before anything else.
2. Measure N2 to N7 in order. For N2, N3 and N4, reach the metal with the probe tips without bridging plus to minus. If you cannot reach a node safely, write "not reachable" and say why.
3. Clamp the two 22 AWG ends into R-LOAD. Measure N7 again and N6 again. Write both under the table.
4. Unplug the battery. Remove R-LOAD. Tape the bare ends apart again.
5. If the stopper never tripped, repeat N3 and N7 once with the stopper removed and write those too. Put the stopper back in the battery lead afterwards.

**Step 7. Close out (5 min)**

Read the cells with the checker and log them in `battery-log.md`. Storage charge if the pack will sit more than two days.

**Definition of done**

- All seven nodes are inside their limits, with the prediction written first.
- N7 with R-LOAD connected is within **0.05 V** of N7 with no load.
- The W2 tap choice is written in `build-record/parts/pdb-tap.md` with a photo.
- F1 is **10 cm or less** from the tap, measured with a ruler and written down.
- No motor turned. The ESC signal leads were never connected.

## 3. Predict and explain (10 min)

Your written predictions were the node table. Now explain, aloud or in your notes:

1. Why N2 is lower than N1, and what would make that gap larger.
2. Why N7 barely moved when R-LOAD was added, although Lesson 2 showed voltage dropping along a wire under load.
3. What you would have read at N6 and N7 with the fuse left out.

There is no tutor prompt for build sessions. Use the Lesson 2 prompt if you want a second opinion on an answer.

## 4. Industry note (5 min)

Bringing up new aircraft wiring in stages has a name in most shops: a power-on checkout, written as a procedure with an expected value and limits for every step, and signed as each step passes. Circuits are checked for shorts before any power is applied, protection is fitted first, and loads are connected last. FAA AC 43.13-1B chapter 11 describes the inspection and protection side of this. Your node table is a small power-on checkout.

**Could be better:** a smoke stopper tells you only "too much". A bench supply with an adjustable current limit and a display tells you how much, and a supply that logs voltage and current during the first power-up gives every aircraft a recorded electrical signature. The next aircraft off the bench can be compared with it in seconds. Few small shops keep that record.

## 5. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md). One photo: the whole power path on the mat with the meter on N7.
- The row in [PROGRESS.md](../PROGRESS.md): the N5 and N7 readings, and the tap carry-over.

### Sources

- Holybro, X500 V2 kit (power distribution board with an XT60 plug for the battery and XT30 plugs for ESCs and peripherals, arms pre-fitted with motors and ESCs, no soldering; checked 2026-12-06): https://docs.holybro.com/drone-development-kit/px4-development-kit-x500v2
- Holybro, Pixhawk 6C sample wiring diagram (PM02 between battery and board, a regulator on a spare board output): https://docs.holybro.com/autopilot/pixhawk-6c/sample-wiring-diagram
- PX4 documentation, Holybro X500 V2 with Pixhawk 6C (PM02 feeds the board and POWER1): https://docs.px4.io/main/en/frames_multicopter/holybro_x500v2_pixhawk6c.html
- PX4 documentation, Holybro Pixhawk 6C (POWER1 input range 4.9 to 5.5 V): https://docs.px4.io/main/en/flight_controller/pixhawk6c.html
- FAA Advisory Circular 43.13-1B, chapter 11: https://www.faa.gov/regulations_policies/advisory_circulars/index.cfm/go/document.information/documentID/99861
- The number of spare outputs on your board and the BEC output range could not be confirmed on the manufacturers' pages. Steps 2 and 6 settle both by inspection and measurement. See [TO-VERIFY.md](TO-VERIFY.md).
