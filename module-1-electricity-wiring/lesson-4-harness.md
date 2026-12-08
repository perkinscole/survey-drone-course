# Lesson 4: Harness building to aviation practice

**Goal:** crimp, pin, label and strain-relieve W2, W3 and W8 from your drawing, prove them with the check sheet, then power the Pi through W2 and measure the voltage at its header under load.

**Serves:** MR-6 (the photo log needs the Pi powered and talking to the autopilot for the whole flight), MR-9 (wind and vibration act on every joint), MR-11 (an inspectable build record).

**You need**

- Your schematic, wire list and printed `m1-harness-check-sheet.md`
- Ratcheting crimp tool, strippers, side cutters, soldering iron, solder, heat shrink, a fine marker for labels (written on yellow heat shrink or masking tape), cable ties, glasses
- 0.1 inch housings (one 1 x 6, three 1 x 1) and female contacts. JST-GH pre-crimped leads and two 6 position housings
- 22 AWG and 28 AWG wire. The BEC assembly from Build Session A. ExpressLRS receiver. Raspberry Pi
- Multimeter, T1, R-LOAD, R-TEST (10 kilohm), jumper wires, 2 positions of terminal strip for T2
- Pliers or a small vise, a carrier bag, two 1 liter bottles, water, a kitchen scale or measuring jug
- 4S pack, cell checker, smoke stopper, PM02, PDB, Pixhawk

> **Safety check.** Do the power check in [SAFETY.md](../SAFETY.md) before connecting a battery. Props off.

## 1. On the job (3 min)

An aircraft comes back from a windy survey with a gap in its photo log. On the bench everything works. A technician flexes the harness near the companion computer while watching a meter, and the 5 V reading flickers. One crimp had gripped the insulation instead of the copper. It passed a beep test on the day it was built. A pull test on a sample, or a look at the crimp under a lamp, would have caught it.

## 2. Concept (12 min)

A **crimp** joins a wire to a metal **contact** by squeezing the contact around the bare strands until the metals are pressed into one solid mass. A good crimp has no air gaps, so its resistance stays low under vibration. Aircraft harnesses are mostly crimped, not soldered, because solder wicks up the strands and makes a stiff point where the wire later breaks.

The contacts you use are **open barrel**: two pairs of wings. The front pair closes on the copper (the conductor crimp). The rear pair closes on the insulation and takes the bending load off the copper.

![Side view of a good open-barrel crimp, and cross-sections of a good, an under-crimped and an over-crimped conductor crimp](diagrams/l4-crimp-cross-section.svg)

What to inspect on every crimp, under the lamp:

- Strand ends visible just past the front wings. No strand outside the crimp.
- Insulation edge visible between the two pairs of wings. No insulation under the front wings.
- Rear wings grip the insulation without piercing it.
- The contact is straight and its mating end is not crushed.

A **pull test** loads sample crimps until they hold a set force or fail. It is done on samples, never on the flight wire. It proves the tool, contact and wire work together today.

**Pinning** is pushing a crimped contact into its plastic **housing** until a latch clicks behind it. A contact that did not latch looks fine and backs out when the connector is mated. Tug every wire after the click.

**Strain relief** means the wire is held so that movement bends the wire, not the joint. Tie the cable down within a few centimeters of each connector, and leave a little slack between the tie and the connector.

**Labels** go at both ends of every cable and match the drawing.

**Continuity before power.** Each conductor is checked end to end, and each connector is checked for shorts between pins, on paper, before a battery is connected. A beep proves a path exists. It does not prove the path can carry current. The loaded voltage measurement at the end of this lesson proves that.

The JST-GH contact is tiny, is listed for 30 to 26 AWG wire and is made for machine crimping. So the JST-GH ends use factory-crimped leads, and you crimp the larger 0.1 inch contacts.

**Picture it.** Think of a single thin plank laid across a stream. One person can walk over it, so a path exists, but a loaded cart would bend it to the water. The plank is a poor crimp where only a few strands touch the contact, the walker is the meter's tiny test current that gives the beep, and the cart is the real current the Pi draws. The sag under the cart is the voltage lost across the joint, which is why the loaded voltage measurement comes after the continuity check. Where the picture breaks: a plank snaps at once, while a poor crimp usually keeps conducting, runs warm, drops a little voltage and gets worse slowly with vibration.

## 3. Bench demo (20 min)

**Stage 1. Six sample crimps (12 min)**

![Three steps: wire placed in the open contact, conductor wings closed, insulation wings closed](diagrams/l4-demo-1-strip-and-crimp.svg)

1. Cut three 15 cm pieces of 28 AWG and three of 22 AWG.
2. Lay a wire on a contact and mark where the insulation must end. Strip to that length. Twist the strands once, lightly.
3. Crimp the conductor wings in the die that matches the gauge. Then the insulation wings in the next die up.
4. Inspect under the lamp against the four points in the concept. Photograph each sample beside a ruler.
5. Cut one of your worst samples through the conductor crimp with side cutters and look at the cut face. Compare it with the cross-sections.

**Stage 2. Pull test (8 min)**

![A crimped contact held in pliers at the bench edge with the wire hanging down to a bag of water bottles](diagrams/l4-demo-2-pull-test.svg)

1. Glasses on. Grip a sample's contact body in pliers or a vise at the bench edge. Tie the wire's free end to the bag handle.
2. Hold test: **0.75 kg for 10 seconds** on 28 AWG, **3.0 kg for 10 seconds** on 22 AWG. One liter of water is 1 kg.
3. Then add water until it fails. Weigh the bag. Write the mass and where it failed.
4. Test two samples of each gauge. Keep the third as your reference sample in a labeled bag.

These hold values are this course's working numbers for hobby contacts crimped with the hobby ratcheting tool in PARTS.md. NASA-STD-8739.4A table 12-1 sets the aerospace minimum at 22 newtons (about 2.2 kg) for 28 AWG and 57 newtons (about 5.8 kg) for 22 AWG. Write beside each failure mass whether it reached the NASA figure. If a sample fails the hold test, change one thing (die, strip length, squeeze) and make three more before you touch a flight wire.

## 4. Build task (35 min)

Build in this order. W8 may carry over to the start of Build Session B.

**W2 load leg (6 min)**

![W2 pin to pin: PDB tap, fuse F1, BEC, then P-PI positions 1 and 2 to Pi pins 4 and 6](diagrams/l4-w2.svg)

1. Trim the two 22 AWG wires on the BEC to 15 cm or less. Crimp a 0.1 inch contact on each.
2. Push red into P-PI position 1 and black into position 2 until each clicks. Tug.
3. Tie the wires together 3 cm from the BEC. Label **W2 PI**. Leave the BEC bare until step 9 of the first power-up, and keep it on the mat, clear of metal.

**W3 (10 min)**

![W3 pin to pin: TELEM2 pins 2, 3 and 6 to P-PI positions 4, 3 and 6](diagrams/l4-w3.svg)

1. Take three pre-crimped JST-GH leads: yellow, green, black. If yours are one color, shrink a colored band on both ends of each.
2. Push them into W3-P1 at positions 2 (yellow), 3 (green) and 6 (black), copying pin 1 from a kit cable as you did for T1. Tug each.
3. Cut to 20 cm. Crimp a 0.1 inch contact on each free end.
4. Into P-PI: green to position 3, yellow to position 4, black to position 6. Position 5 stays empty.
5. Twist the three wires loosely. Label **W3 TELEM2** and **W3 PI**.

**Check sheet for W2 and W3 (5 min)**

![Cable unplugged at both ends, meter on continuity, one probe on each end of the same wire, then moved to the other pins](diagrams/l4-continuity-setup.svg)

Battery unplugged. Both cables unplugged from everything. To reach a 0.1 inch contact, push a jumper wire pin into it and probe the jumper. To reach a JST-GH contact, touch the probe tip to the metal visible through the housing window. Work down the sheet. Tick a row only after you hear the beep, or hear none.

**First power-up (9 min)**

![Battery, smoke stopper, PM02, PDB, fuse and BEC feeding P-PI. Step A loads it with R-LOAD. Step B loads it with the Pi and reads at the header through T2](diagrams/l4-first-power-up.svg)

1. Make T2: two 15 cm 28 AWG wires, a 0.1 inch contact in a 1 x 1 housing on one end of each, the other ends in a 2 position terminal strip.
2. **Step A.** Two jumper wires from P-PI positions 1 and 2 to R-LOAD. Battery through the smoke stopper. Measure across R-LOAD. Check red is plus. Unplug.
3. With W3-P1 in TELEM2 and the Pixhawk powered, measure P-PI position 4 to position 6, then position 3 to position 6. Compare with your Lesson 3 prediction. Now hold R-TEST, the 10 kilohm resistor, between position 4 and position 6 and read again. Do the same on position 3. A pin the Pixhawk drives stays near 3.3 V, because 3.3 V across 10 kilohm is only 0.33 mA. A pin that is only pulled up sags. Write all four readings. Unplug. Never put R-LOAD on a signal pin: 10 ohm would ask a data pin for a third of an amp.
4. **Step B.** Battery unplugged. Fit P-PI on Pi pins 4 to 14, position 1 on pin 4 at your paint dot. Look from the side: no pin exposed at either end except pin 2. Push the T2 contacts onto Pi pin 2 and pin 9.
5. Battery through the smoke stopper. The Pi boots. Measure at T2. This is the header voltage.
6. Load the Pi. If it has an operating system, run four busy loops for one minute:

   ```
   for i in 1 2 3 4; do timeout 60 sh -c 'while :; do :; done' & done
   ```

   Read T2 during that minute. Then run `vcgencmd get_throttled`. `throttled=0x0` means the Pi has seen no under-voltage.
7. With the Pi still loaded, measure across the BEC output pads. BEC output minus header voltage is the drop in the load leg.
8. Put the meter in series on the 10 A jack only if you want row 10 of your Lesson 1 baseline today. Otherwise leave it for Module 2.

9. Unplug the battery. Shrink a sleeve over the whole BEC so no metal shows.

If the Pi has no operating system yet, record the idle reading, and write a carry-over to repeat step 6 in Module 2.

**W8 (5 min, or carry over)**

![W8 pin to pin: TELEM3 pins 1, 2, 3 and 6 to the receiver pads 5V, RX, TX and GND](diagrams/l4-w8.svg)

1. Four pre-crimped leads into W8-P1: red 1, yellow 2, green 3, black 6. Tug. Cut to 12 cm.
2. Solder to the receiver pads from your drawing: yellow to the pad marked RX, green to the pad marked TX. Red goes only to a pad printed 5V, or VCC on a receiver whose label or packet states a 5 V supply. If the supply pad is printed 3V3, stop: TELEM3 pin 1 is 5 V and would destroy it. Shrink a sleeve over the receiver and the first 1 cm of wire.
3. Label **W8 TELEM3** and **W8 RX**. Run its rows of the check sheet.
4. Do not plug W8 into the Pixhawk until its rows pass.

**Definition of done**

- Two samples of each gauge held the hold test. Failure mass and failure place are written for each.
- Every row of the check sheet for the cables built today is ticked, with the lead reading at the top.
- P-PI position 4 rests at **3.2 to 3.4 V** against position 6 with W3 on the powered Pixhawk, and stays above **3.0 V** with R-TEST across it.
- With the Pi loaded, T2 reads **4.75 V or more**, and BEC output minus T2 is **0.15 V or less**.
- `vcgencmd get_throttled` returns `throttled=0x0`, if the Pi has an operating system.
- Each cable has a label at both ends that matches the drawing.

## 5. Predict and explain (10 min)

Before step 5 of the first power-up, write the header voltage you expect with the Pi loaded. Use your Step A reading, the 1.2 A stress figure and your Lesson 2 drop for the load leg you built. A sound prediction is your BEC's no-load output minus 0.02 to 0.10 V.

Paste [tutor/lesson-4.md](tutor/lesson-4.md) into an AI assistant with photos of your sample crimps and both ends of each cable.

## 6. Industry note (5 min)

NASA-STD-8739.4A is NASA's workmanship standard for crimping, cables and harnesses. It calls for full-cycle ratcheting crimp tools, which cannot be released until the squeeze is complete, and for pull tests on sample crimps to verify the tool and contact combination. It asks for three samples when a crimp tool setting is being chosen. FAA AC 43.13-1B chapter 11 gives the aircraft maintenance view of routing, clamping and protecting wire. Your crimp tool ratchets, but it is a hobby tool with no calibration record, and open-barrel hobby contacts are outside what the standard covers. The inspection and the pull test are how you make up for that.

**Could be better:** a pull test destroys a few samples and says nothing direct about the crimps that fly. Production lines fit crimp force monitors that record the force curve of every single crimp and reject one that departs from a good reference. That is a check on each flight part with no damage. For hand tools the gap is still open. A bench-scale version, a load cell under the tool, is within reach of the thrust stand parts you build in Module 3.

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md). One photo: P-PI on the Pi with the meter showing the loaded header voltage.
- The row in [PROGRESS.md](../PROGRESS.md): loaded header voltage, the drop, and whether W8 carried over.

### Sources

- NASA-STD-8739.4A with Change 4, Workmanship Standard for Crimping, Interconnecting Cables, Harnesses, and Wiring (active; section 12.3.1 full-cycle ratcheting tools, section 12.3.5 three-sample pull test, table 12-1 crimp tensile strength; read 2026-12-06): https://standards.nasa.gov/standard/nasa/nasa-std-87394
- NASA Technical Reports Server, Analysis of Pull Force Test Results for Crimped Connections (three-sample pull tests, full-cycle tools): https://ntrs.nasa.gov/citations/20210025663
- IPC/WHMA-A-620 table of contents: https://www.ipc.org/TOC/IPC-WHMA-A-620E_TOC.pdf
- FAA Advisory Circular 43.13-1B, chapter 11: https://www.faa.gov/regulations_policies/advisory_circulars/index.cfm/go/document.information/documentID/99861
- JST, GH series connector (contact SSHL-002T-P0.2, 30 to 26 AWG; distributor listing of JST data): https://www.digikey.com/en/products/detail/jst-sales-america-inc/MINI-SSHL-002T-P0-2/807829
- Raspberry Pi documentation (5 V header pins accept power input, under-voltage detection at 4.63 V, GPIO is 3.3 V): https://www.raspberrypi.com/documentation/computers/raspberry-pi.html. Checked 2026-12-06 in its source files: https://github.com/raspberrypi/documentation/blob/develop/documentation/asciidoc/computers/raspberry-pi/gpio-on-raspberry-pi.adoc and https://github.com/raspberrypi/documentation/blob/develop/documentation/asciidoc/computers/raspberry-pi/power-supplies.adoc
- ArduPilot, Communicating with Raspberry Pi via MAVLink: https://ardupilot.org/dev/docs/raspberry-pi-via-mavlink.html
- ArduPilot, Pixhawk 6C (CRSF and ELRS receivers need a full serial port such as TELEM3, which is SERIAL5): https://ardupilot.org/copter/docs/common-holybro-pixhawk6C.html
- Holybro, Pixhawk 6C ports (TELEM2 and TELEM3 pin tables, checked 2026-12-06): https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports
- Pixhawk Connector Standard, DS-009: https://github.com/pixhawk/Pixhawk-Standards/blob/master/DS-009%20Pixhawk%20Connector%20Standard.pdf
- The JST-GH contact details and the receiver pad names are not confirmed on the manufacturers' pages. The harness uses factory-crimped JST-GH leads for that reason. See [TO-VERIFY.md](TO-VERIFY.md).
