# Lesson 3: Reading and drawing schematics

**Goal:** read the manufacturer pinouts for the Pixhawk 6C, the PM02 and the Pi, confirm them on the real parts, and draw the aircraft schematic and wire list that Lesson 4 builds from.

**Serves:** MR-6 (the Pi gets position from the autopilot over W3), MR-11 (a build record that can be inspected), and design rule 8.

**You need**

- Laptop with KiCad installed, or A3 paper, pencil and ruler. Either is acceptable
- Browser open on the pages under Sources
- Pixhawk 6C, PM02, PDB, BEC, Raspberry Pi, ExpressLRS receiver, a kit 6 pin cable, all in hand
- 4S pack, smoke stopper, multimeter, T1
- A magnifier or phone camera for reading pad names
- Python 3, for `code/check_sheet.py`

> **Safety check.** Do the power check in [SAFETY.md](../SAFETY.md) before connecting a battery. Props off.

## 1. On the job (3 min)

A harness arrives at an aircraft builder from an outside shop. The inspector does not ask who made it. She lays it beside the drawing and the wire list and checks each end against a line on the page. A wire that works but is not on the drawing is a defect. When the aircraft is repaired in a field two years later, the drawing is the only thing the repairer can trust.

## 2. Concept (12 min)

A **schematic** is a drawing of what connects to what. It ignores where parts sit and how long wires are. A **wiring diagram** adds the physical side: connector shapes, colors, lengths. A **wire list** is the same information as a table, one row per conductor. Shops build from the wire list and inspect against all three.

![Nine schematic symbols: battery, fuse, resistor, ground, connector, joined wires, crossing wires, net label and no-connect mark](diagrams/l3-symbols.svg)

Rules that make a schematic readable:

- **Every part has a reference designator**, a short unique name: BT1 for the battery, F1 for the fuse, J or P for connectors. The label on the real part matches it.
- **Every connector pin is drawn and numbered**, including the empty ones. An empty pin gets a no-connect mark, so a reader knows it was left empty on purpose.
- **A net** is one electrical node: every point joined by wire. Give important nets a name, such as VBAT, PI_5V, GND. Two places with the same net label are connected, even with no line drawn between them.
- **A dot** means wires join. Crossing lines with no dot do not touch.
- **Signal names are written from one side's point of view.** Pixhawk "TX" is the pin the Pixhawk transmits on. It must land on the other device's "RX" (receive) pin. Most serial wiring mistakes are a TX wired to a TX.

A **pinout** is the manufacturer's table of what each connector pin does and at what voltage. It is the only source you wire from. Forum posts, photos and this course are not sources for a pin.

What the pinouts say about this aircraft, which you confirm today:

- Pixhawk TELEM ports are 6 pin JST-GH: 5 V, TX, RX, CTS, RTS, GND. CTS and RTS are flow control lines, which you do not use. On TELEM3, pins 4 and 5 are not connected. Signals are 3.3 V.
- The Pi's header pins 8 and 10 are its serial transmit and receive. They are 3.3 V and are damaged by 5 V.
- Both sides use 3.3 V logic, so W3 connects them directly with no level converter.

**Picture it.** Think of a subway map next to a street map of the same city. The subway map is the schematic: it shows which stations connect and ignores distance and the real route of the tunnels. The stations are pins, each colored line is a net, and a station name printed in two places on the map is still one station, like a net label. The street map with the real tunnel routes is the wiring diagram, and the printed list of stops is the wire list. Where the picture breaks: a rider can change lines at any shared station, but two nets never join unless a dot is drawn, and no map tells you the voltage on a pin, only the pinout does.

## 3. Bench demo (20 min)

**Stage 1. From the page to the part (10 min)**

![A 6 pin JST-GH plug with pin 1 on the red wire, the TELEM2 table, and the two meter readings that prove pin 1, pin 2 and pin 6](diagrams/l3-demo-1-pin1.svg)

1. Open the Holybro Pixhawk 6C ports page. Find TELEM2, TELEM3 and POWER1. The table in the diagram was checked against that page on 2026-12-06 and matched row for row. Look at the page anyway, so you know where a pinout lives. The readings in steps 3 and 4 are your own proof on your own board.
2. Holybro's tables give pin 1 as the red wire of a kit cable, with the other wires black. Find the red wire's end on the real TELEM2 socket and on a kit cable.
3. Plug T1 into TELEM2. Power the Pixhawk through the smoke stopper. Repeat the two readings from Lesson 1: T1-1 to T1-6, and T1-2 to T1-6.
4. Move T1 to **TELEM3**. Read T1-1 to T1-6. W8 will take its 5 V from this pin.
5. Unplug the battery.
6. Open the Raspberry Pi GPIO documentation. With the Pi in your hand, use the header diagram on that page to find pin 1 and pin 2. Count along pin 2's row to pins 4, 6, 8, 10, 12 and 14. These six neighbors are where P-PI sits. Put a paint dot on the board beside pin 4.
7. Read the pad names on your BEC and your receiver with the magnifier. Write them down exactly as printed.

**Stage 2. Draw W3 (10 min)**

![W3 as a schematic: TELEM2 pin 2 to P-PI position 4, pin 3 to position 3, pin 6 to position 6, with no-connect marks on the unused pins](diagrams/l3-demo-2-w3-schematic.svg)

In KiCad's Schematic Editor:

1. New project named `aircraft-schematic`, saved in `build-record/drawings/`.
2. Place two generic 1 x 6 connector symbols (search the symbol chooser for `Conn_01x06`). Name them `W3-P1` and `P-PI`.
3. Draw the three wires exactly as in the diagram. Put a no-connect flag on every unused pin.
4. Add net labels `PI_RXD`, `PI_TXD` and `GND`. Add text beside each wire with color and gauge.

On paper: draw the same thing with a ruler, pins as numbered boxes.

Then say aloud which device transmits on the yellow wire.

## 4. Build task (35 min)

Draw the **whole aircraft**, W1 to W9, and write the wire list.

![Partly complete reference drawing with the battery, PM02, PDB, Pixhawk and Pi placed, W1 drawn, and stubs marked for the wires you draw](diagrams/l3-reference-schematic-partial.svg)

The reference shows the level of detail to aim for and where the blocks go. It is unfinished on purpose. The drawing is yours.

1. **Blocks.** Place every part in the AIRCRAFT.md baseline that has a wire: BT1, PM02, PDB, four ESCs and motors, Pixhawk, GPS, telemetry radio, receiver, Pi, camera, F1, BEC. The Remote ID module has no wire to the aircraft. Draw it as a box with no connections and a note.
2. **Kit and bought wires at block level.** W1, W4, W6, W7 and W9: one line each between named ports, labeled with the wire ID and the connector type. You do not need every pin of the GPS cable.
3. **Your wires at pin level.** W2, W3 and W8: every pin of every connector, every conductor with color and gauge, the fuse with its rating, no-connect marks on empty pins.
   - W2: tap (as recorded in Build Session A), F1, BEC input, BEC output, P-PI positions 1 and 2.
   - W3: as in Stage 2.
   - W8: TELEM3 pins 1, 2, 3 and 6 to the receiver's four pads, using the pad names you read off the board. Pixhawk TX to receiver RX. Pixhawk RX to receiver TX.
4. **W5.** Add a text note: "W5 not used. ID retired."
5. **Title block.** Aircraft name, your name, date, revision A.
6. **Wire list.** Copy `code/wire_list.csv` to `build-record/drawings/wire-list.csv`. Replace each `TODO` and correct any row that differs from your drawing.
7. **Generate the check sheet.** Run:

   ```
   python3 module-1-electricity-wiring/code/check_sheet.py build-record/drawings/wire-list.csv --out build-record/inspections/m1-harness-check-sheet.md
   ```

8. **Export.** Plot the schematic to PDF into `build-record/drawings/`. On paper: photograph or scan it there.

If time runs out, steps 3, 6 and 7 come first. Steps 1 and 2 can be finished before Lesson 4 as a carry-over.

**Definition of done**

- `check_sheet.py` exits with code **0**, prints **no warnings**, and the sheet lists **12 continuity checks**.
- Every pin of W2, W3 and W8 on the drawing has been matched to a manufacturer page or to a marking you read off the part, and you can name which.
- T1 on TELEM3 read **4.9 to 5.4 V** between T1-1 and T1-6.
- The drawing and the wire list agree line for line. Check by reading the wire list aloud against the drawing.

## 5. Predict and explain (10 min)

Before you run the Stage 1 readings, write on paper: **when W3 is built and plugged into the powered Pixhawk only, what will P-PI position 4 read against position 6, which Pi pin does position 4 sit on, and what did T1-3 read today?** You measure this in Lesson 4. A sound answer gives about 3.3 V on position 4, names Pi pin 10 and gives the reason: the Pixhawk's transmit pin rests high, and it must land on the Pi's receive pin.

Your T1-3 reading may also be near 3.3 V. Many boards hold an idle input high through a large internal resistor, called a pull-up. A meter alone cannot tell a driven pin from a pulled-up one. Lesson 4 shows a way that can.

Paste [tutor/lesson-3.md](tutor/lesson-3.md) into an AI assistant with your PDF and wire list. Trace W2 aloud from battery plus to battery minus.

## 6. Industry note (5 min)

Wire harness shops work to IPC/WHMA-A-620, "Requirements and Acceptance for Cable and Wire Harness Assemblies". It sorts products into three classes, and class 3 covers products that must keep working in harsh service. The buyer states the class on the drawing, and the drawing with its wire list is what the harness is accepted against. The standard is sold by IPC. Its table of contents is free and shows what an inspector looks at.

**Could be better:** in many shops the schematic and the wire list are separate documents kept in step by hand, and they drift. Your CSV has the same weakness: nothing forces it to match the drawing. A wire list generated from the schematic's own netlist cannot disagree with it. KiCad can export a netlist. Turning that into the CSV that `check_sheet.py` reads is a small script, and a fair project once the harness works.

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md). One photo or screenshot: the W3 part of your schematic.
- The row in [PROGRESS.md](../PROGRESS.md): the check sheet row count and any pinout that differed from this course.

### Sources

- Holybro, Pixhawk 6C ports (manufacturer pin tables for TELEM1 to 3, GPS1 and POWER1, checked 2026-12-06): https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports
- Pixhawk Connector Standard, DS-009 (telemetry, GPS, CAN and power port pin order and levels): https://github.com/pixhawk/Pixhawk-Standards/blob/master/DS-009%20Pixhawk%20Connector%20Standard.pdf
- ArduPilot, Pixhawk 6C (TELEM2 is SERIAL2, TELEM3 is SERIAL5, receivers using CRSF need a full serial port): https://ardupilot.org/copter/docs/common-holybro-pixhawk6C.html
- ArduPilot, Communicating with Raspberry Pi via MAVLink (TELEM2 to the Pi's ground, TX and RX pins): https://ardupilot.org/dev/docs/raspberry-pi-via-mavlink.html
- Raspberry Pi documentation, GPIO and the 40 pin header (pin functions, 3.3 V, not 5 V tolerant): https://www.raspberrypi.com/documentation/computers/raspberry-pi.html. Checked 2026-12-06 in its source file: https://github.com/raspberrypi/documentation/blob/develop/documentation/asciidoc/computers/raspberry-pi/gpio-on-raspberry-pi.adoc
- Holybro, power module comparison (PM02 V3): https://docs.holybro.com/power-module-and-pdb/power-module-comparison
- IPC/WHMA-A-620 table of contents: https://www.ipc.org/TOC/IPC-WHMA-A-620E_TOC.pdf
- KiCad documentation: https://docs.kicad.org/
- What was confirmed, corrected or left open is in [TO-VERIFY.md](TO-VERIFY.md).
