# Module 1: Electricity and aerospace wiring

**Weeks 1 to 2. Six sessions of 90 minutes.**

## Outcome

You can measure voltage, current and resistance on a live aircraft, read and draw a schematic, and build a wiring harness that passes a written check sheet.

## What gets built

The aircraft's power distribution and wiring harness, from your own drawing:

- **W1 and the power distribution board (PDB)**, assembled from the kit and checked node by node.
- **W2**, payload power: PDB tap, 3 A fuse, 5 V regulator (BEC), Raspberry Pi.
- **W3**, serial data: Pixhawk TELEM2 to the Pi header.
- **W8**, radio control: Pixhawk TELEM3 to the ExpressLRS receiver.
- The **aircraft schematic and wire list** covering W1 to W9, in `build-record/drawings/`.

W5 is retired in [AIRCRAFT.md](../AIRCRAFT.md). Nothing is built for it. It stays in your wire list as "not used".

## The gaps this module closes

- Kits hide voltage, current and power. Real aircraft fail on exactly those.
- Aerospace shops communicate in drawings and judge people by their wiring.

## Session order

| # | Session | You leave with |
| --- | --- | --- |
| 1 | [Lesson 1: Voltage, current and resistance](lesson-1-measure.md) | Test lead T1 and an electrical baseline table of the real parts |
| 2 | [Lesson 2: Power, wire sizing, fuses and battery safety](lesson-2-power-and-batteries.md) | A power budget, a wire and fuse choice for W2, pack A balance charged with a cell log |
| 3 | [Build Session A: power distribution](build-session-a.md) | W1, PM02, PDB and the W2 source leg powered and measured at seven nodes |
| 4 | [Lesson 3: Reading and drawing schematics](lesson-3-schematics.md) | The aircraft schematic and wire list |
| 5 | [Lesson 4: Harness building](lesson-4-harness.md) | W2, W3 and W8 built, labeled, checked and powered |
| 6 | [Build Session B: fault hunt](build-session-b.md) | Planted faults found by measurement, with method and time recorded |

Tutor prompts for the four lessons are in [tutor/](tutor/). Photos to take are in [PHOTOS-NEEDED.md](PHOTOS-NEEDED.md). What was checked against the manufacturers' pages on 2026-12-06, what was corrected and what is still open are in [TO-VERIFY.md](TO-VERIFY.md).

## Names used in this module

| Name | What it is |
| --- | --- |
| W2 source leg | W2 from the PDB tap through fuse F1 to the BEC input. Battery voltage, 20 AWG |
| W2 load leg | W2 from the BEC output to the Pi. 5 V, 22 AWG |
| F1 | The 3 A mini blade fuse on the W2 source leg |
| W2-P1, W3-P1, W8-P1 | The first connector on each cable. W3-P1 and W8-P1 are 6 position JST-GH housings |
| P-PI | One 0.1 inch 1 x 6 housing on Pi header pins 4, 6, 8, 10, 12, 14. W2 uses positions 1 and 2. W3 uses positions 3, 4 and 6 |
| T1 | Test lead: a JST-GH 6 position plug broken out to six screw terminals. Test equipment, never flown |
| T2 | Test lead: two single 0.1 inch contacts on 15 cm wires, for reading the Pi header without probing bare pins |
| R-LOAD | A 10 ohm, 10 W resistor on a 2 position terminal strip. The test load |
| R-TEST | A 10 kilohm resistor, used to tell a pin that drives 3.3 V from one that is only held there weakly |

## Tools and parts

From [PARTS.md](../PARTS.md):

- Multimeter with DC volts, ohms, continuity and a 10 A DC range. Cell checker. Smoke stopper. Balance charger, metal box, sand bucket.
- Holybro X500 V2 ARF kit: PDB and the four ESCs. Pixhawk 6C set: Pixhawk, PM02, cables.
- One 4S 5000 mAh pack (two if you have them). 5 V BEC. Raspberry Pi 4. ExpressLRS receiver.
- Wire: 20 AWG red and black, 22 AWG red and black, and the 28 AWG ribbon (ten black wires that peel apart). JST-GH pre-crimped leads and 6 position housings. 0.1 inch housings and female contacts. Where a lesson names a wire color you do not have, shrink a colored band from the heat shrink kit on both ends.
- Inline mini blade fuse holders (2) and 3 A fuses. XT30 connectors. Heat shrink. For wire labels, write on a yellow heat shrink sleeve with a fine marker before you shrink it, or use masking tape and a pen.
- The 10 ohm 10 W resistor (R-LOAD), the 10 kilohm resistors (R-TEST) and three 4 position screw terminal blocks. Together the blocks give the 10 positions that T1 (6), T2 (2) and R-LOAD (2) need.
- The ratcheting crimp tool, wire strippers, the soldering iron with its stand, rosin core solder, safety glasses. PARTS.md buys no separate flux: the solder carries its own. Side cutters and small pliers are on the "assumed owned" list. A heat source for heat shrink (a heat gun, or the side of the iron barrel).
- Jumper wires (male to male). They are in the first order.

**Not bought. Use what you own** (PARTS.md lists these under "Use what you own"):

| Item | Used for |
| --- | --- |
| Small cable ties (zip ties, 100 mm) | Strain relief |
| Two 1 liter bottles and a carrier bag | Pull test weights |
| A kitchen scale or measuring jug | Weighing the pull test bag |
| A magnifier or your phone camera | Reading pad names and inspecting crimps |

The 22 AWG wire is the thickest that common 0.1 inch contacts accept, and it is inside the crimp tool's 18 to 28 AWG range. If a 22 AWG wire will not sit in your contact, 28 AWG is allowed for the W2 load leg only if the Lesson 4 voltage measurement passes.

## Before the first session

- The bench passes the "before the first charge" list in [Module 0 bench setup](../module-0-setup/bench-setup.md).
- You have read [SAFETY.md](../SAFETY.md). Every session here starts with its power check.
- The Pixhawk has been powered once over USB. If it already runs ArduPilot, one step in Lesson 1 gets easier. It is not required.

## Definition of done for the module

All of these are true and recorded in `build-record/`:

1. `test-cards/m1-l1-electrical-baseline.md`: every row predicted before it was measured.
2. `test-cards/m1-l2-power-budget.md` and `parts/battery-log.md`: hover current estimate, W2 wire and fuse choice, pack A charged with all cells between 4.17 and 4.20 V.
3. `test-cards/m1-a-node-voltages.md`: seven nodes inside their limits.
4. `drawings/aircraft-schematic` (KiCad file and PDF, or a scanned hand drawing) and `drawings/wire-list.csv`. `code/check_sheet.py` runs on the wire list with no warnings.
5. `inspections/m1-harness-check-sheet.md`: every continuity and short row passed, after the fault hunt.
6. With the Pi working hard, the Pi header reads **4.75 V or more**, and the drop from the BEC output to the Pi header is **0.15 V or less**.
7. `test-cards/m1-b-fault-hunt.md`: each planted fault found by measurement, with method and minutes.
8. Every learner-built cable has a label at both ends that matches the drawing.
9. Rows in [PROGRESS.md](../PROGRESS.md) and lines in [BUILD_LOG.md](../BUILD_LOG.md) for all six sessions.

## What the later modules take from here

- Module 2 plugs the payload logger into W2 and W3 and expects 5 V and a working serial link.
- Module 3 routes the harness on the airframe and measures the real hover current against your Lesson 2 estimate.
- Module 4 sets the serial port parameters for W3 (TELEM2) and W8 (TELEM3).
- Module 5 inspects this harness against the check sheet you wrote.
