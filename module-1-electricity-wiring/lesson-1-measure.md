# Lesson 1: Voltage, current and resistance

**Goal:** measure voltage, current and resistance on the aircraft's own parts, and predict each reading with Ohm's law before you take it.

**Serves:** MR-7 (flight time is set by current), MR-6 (the payload only stamps photos while its supply stays inside limits).

**You need**

- Multimeter with its probes, cell checker, smoke stopper
- One 4S pack, PM02 with its 6 pin cable, PDB, Pixhawk 6C, one ESC (on its arm is fine)
- 6 JST-GH pre-crimped leads (3 double-ended leads cut in half), one 6 position JST-GH housing
- Screw terminal strip, small screwdriver, wire strippers, marker
- R-LOAD parts: the 10 ohm 10 W resistor and 2 positions of terminal strip
- Two male to male jumper wires
- `build-record/test-cards/` open on the laptop

> **Safety check.** Do the power check in [SAFETY.md](../SAFETY.md) before connecting a battery. Props off.

## 1. On the job (3 min)

A survey team is at a marsh and the camera computer keeps restarting. The pilot says the battery is fine because the checker shows 15.9 V. The technician puts a meter on the computer's own supply pins and reads 4.5 V. The fault was never the battery. It was the path between the battery and the load, and only a measurement at the load could show it.

## 2. Concept (12 min)

Three quantities describe every wire on the aircraft.

**Voltage** is the electrical push between two points. The unit is the volt (V). It is always measured between two points, so a meter needs two probes on two different places.

**Current** is the flow of charge through one point. The unit is the ampere, or amp (A). To measure it, the flow has to pass through the meter.

**Resistance** is how hard a path is to push current through. The unit is the ohm.

**Ohm's law** ties them together: voltage = current x resistance. Know two and you can work out the third.

![A 5 V source driving 0.5 A around a loop through a 10 ohm load, with a voltmeter across the load](diagrams/l1-concept-ohms-law.svg)

Worked example with your test load. A regulator holds 5.0 V across a 10 ohm resistor. Current = 5.0 / 10 = 0.5 A. Double the resistance and the current halves.

The same sum describes parts that are not resistors. Raspberry Pi's documentation lists about 0.6 A for an idle Pi 4 on 5 V. To the supply, that Pi looks like 5 / 0.6 = 8.3 ohm.

Terms you will meet today:

- **Regulator**: a circuit that takes a higher voltage and holds a steady lower one. The PM02 power module contains one that feeds the Pixhawk about 5.2 V. A **BEC** (battery eliminator circuit) is the hobby name for a stand-alone regulator. Yours feeds the Pi.
- **Ground (GND)**: the shared return path, called 0 V. Voltages are quoted against it.
- **Logic level**: the voltage a data pin uses for "1". The Pixhawk's serial pins and the Pi's pins both use 3.3 V. A serial transmit pin rests at "1" when idle, so you can read its level with a meter.

Three meter rules. Each one prevents a common way to destroy a part.

1. **Volts: across.** Probes touch two points. Nothing is disconnected.
2. **Amps: in the loop.** You break the circuit and the meter bridges the gap. Set to amps, the meter is nearly a bare wire. Put it across a battery in that mode and it is a short circuit.
3. **Ohms: power off.** The meter supplies its own tiny current. Battery unplugged, always.

**Picture it.** Think of water in a loop of pipe driven by a pump. Voltage is the pressure difference between two points on the pipe, which is why a meter needs two probes, like a gauge with two ports. Current is the liters per second passing one point, so a flow meter has to be plumbed into the pipe, and resistance is a narrow section that the pump has to push through. In voltage = current x resistance, the 10 ohm R-LOAD is the narrow section: hold the pressure at 5 V, make the section twice as hard to push through, and the flow halves from 0.5 A to 0.25 A. Where the picture breaks: an open pipe end spills water, but an open wire end carries no current at all, so nothing moves until the loop is closed.

## 3. Bench demo (20 min)

Lay the parts on the mat. Nothing is mounted yet.

**Stage 1. Voltage (7 min)**

![Battery, smoke stopper, PM02 and PDB in a chain, with the voltmeter probes in an open XT30 socket and the cell checker on the balance lead](diagrams/l1-demo-1-voltage.svg)

1. Plug the cell checker into the pack's balance lead. Write all four cell voltages and the pack voltage. Add the four cells by hand. The sum equals the pack reading, because cells in series add.
2. Connect PM02 output to the PDB. Connect the PM02 6 pin cable to Pixhawk **POWER1**. Leave the ESCs unplugged.
3. Connect battery, then smoke stopper, then PM02 input. The Pixhawk lights up.
4. Meter on DC volts. Measure across plus and minus of one open ESC socket on the PDB. If your PDB has no sockets, use the two battery input pads.
5. Write the reading. It is a little below the checker's pack reading. The difference is the drop across the smoke stopper.
6. Unplug the battery.

**Stage 2. Resistance (5 min)**

![Meter on ohms across the 10 ohm resistor, and between an ESC signal lead ground pin and the ESC black power lead](diagrams/l1-demo-2-resistance.svg)

1. Battery unplugged. Meter on ohms. Touch the probes together and write the reading. That is the resistance of your leads.
2. Clamp the 10 ohm resistor in two positions of terminal strip. This is R-LOAD. Measure it.
3. Take one ESC. Its thin three-wire lead is the **signal lead**: it carries the motor command from the Pixhawk (W9). Measure from the black wire's pin in that lead to the ESC's black power lead. A reading under 1 ohm shows the signal ground and the power ground are the same metal.

**Stage 3. Test lead T1 (8 min)**

![Six pre-crimped leads in a JST-GH housing, each far end in its own numbered screw terminal, with the TELEM2 signal table](diagrams/l1-demo-3-t1-breakout.svg)

1. Hold a kit 6 pin cable next to the empty housing, latch side matching. The kit cable's red wire marks pin 1.
2. Push a pre-crimped lead into each of the 6 positions until it clicks. Tug each one lightly. It must not come out.
3. Strip 5 mm from each far end and clamp it in its own screw terminal. Number the terminals 1 to 6.
4. Battery unplugged. Plug T1 into Pixhawk **TELEM2**. Power up through the smoke stopper.
5. Measure T1-1 to T1-6. Then T1-2 to T1-6. Write both.
6. Unplug the battery.

If T1-2 reads near 0 V, the port may be switched off in the firmware that is loaded. Holybro ships the board with PX4 firmware, and this course loads ArduPilot later. Move T1 to TELEM1 and repeat. Note it as a carry-over.

## 4. Build task (35 min)

You build the **electrical baseline** of the aircraft: a table of what the real parts read, each value predicted first. Later sessions compare against it. The fault hunt depends on it.

Create `build-record/test-cards/m1-l1-electrical-baseline.md` with this table. Fill the **Predicted** column for every row before you measure any of them.

| # | Measurement | Predicted | Measured | Meter mode |
| --- | --- | --- | --- | --- |
| 1 | Pack voltage, checker | | | |
| 2 | Cells 1 to 4, checker | | | |
| 3 | PDB socket, through the smoke stopper | | | volts |
| 4 | Pixhawk 5 V: T1-1 to T1-6 | | | volts |
| 5 | Pixhawk TX idle: T1-2 to T1-6 | | | volts |
| 6 | R-LOAD resistance, leads subtracted | | | ohms |
| 7 | Voltage across R-LOAD on T1 | | | volts |
| 8 | Current through R-LOAD on T1 | | | amps |
| 9 | ESC signal ground to ESC power ground | | | ohms |
| 10 | Pi 4 idle current at 5 V (prediction only today) | | Lesson 4 | amps |

Rows 1 to 6 and 9 you measured in the demo. Predicting them now, after the fact, does not count. Write "measured in demo" and move on. Rows 7, 8 and 10 are the real predictions.

**Rows 7 and 8: Ohm's law on a live circuit**

![The Pixhawk 5 V pin feeding the 10 ohm resistor through the meter set to amps, then the voltmeter across the resistor](diagrams/l1-build-current.svg)

1. Use your own row 4 and row 6 values. Predicted current = row 4 / row 6. Write it in row 8.
2. Battery unplugged. Move the red meter lead to the 10 A jack. Dial to DC amps.
3. Run a jumper wire from T1-6 to one side of R-LOAD. Hold the red probe on T1-1's screw and the black probe on the other side of R-LOAD. The meter completes the loop. If you have clip leads, use them.
4. Connect the battery through the smoke stopper. Read amps. Unplug the battery.
5. **Move the red meter lead back to the V jack now.**
6. Replace the meter with a second jumper wire, T1-1 to R-LOAD. Power up. Measure volts across R-LOAD. Unplug.
7. The resistor is warm. Lesson 2 explains why.

This loads the Pixhawk's port with 0.5 A. Holybro's specification for this board gives one 1.5 A limit for TELEM1 plus GPS2 and a second 1.5 A limit shared by all the other ports, TELEM2 among them, so the test is inside it. Do not leave it running.

**Row 10: the Pi**

From Raspberry Pi's figure of 0.6 A idle, write the Pi's equivalent resistance and the current you expect in Lesson 4.

**Close out**

Unplug the battery. Read the cells with the checker again and write them under the table. If the pack will sit more than two days, SAFETY.md says it goes to storage voltage. Lesson 2 teaches that step, so schedule Lesson 2 inside two days.

**Definition of done**

- T1 exists, each lead holds a light tug, and its terminals are numbered.
- Row 4 reads between **4.9 and 5.4 V**. Row 5 reads between **3.2 and 3.4 V**.
- Row 8 measured is within **10 percent** of row 4 divided by row 6.
- Row 9 reads **under 1 ohm** after subtracting the leads.
- Every row has a prediction or the note "measured in demo".

## 5. Predict and explain (10 min)

Before step 4 of rows 7 and 8, write one more prediction on paper: **with R-LOAD drawing current, will row 3 (the PDB socket voltage) go up, go down or stay the same compared with Stage 1, and why?** Then measure it during step 6.

Paste [tutor/lesson-1.md](tutor/lesson-1.md) into an AI assistant. Give it your table. Explain aloud, or in writing, the path the current takes from the battery plus terminal to R-LOAD and back.

## 6. Industry note (5 min)

In an aircraft shop a reading only counts if the instrument is known to be right. Meters carry a calibration sticker with a due date, and the test record names the instrument used. Crimp tools are controlled the same way: NASA-STD-8739.4A requires calibrated, full-cycle crimp tools. Your $30 meter has no calibration record. You can still borrow the habit: write the meter's model in every test card, and check it against a known source now and then. Your BEC or the Pixhawk's 5 V pin will do.

**Could be better:** hand-copied readings are where numbers get swapped. A logging meter that writes time-stamped values straight into the test record removes the copying step and shows drift over a whole run instead of one instant. Low-cost meters with a data link exist. The open question for a small shop is whether the logged file is trusted as much as a signed sheet.

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): what broke or surprised you and what fixed it. One photo: T1 plugged into TELEM2 with the meter showing the row 5 reading.
- The row in [PROGRESS.md](../PROGRESS.md): write the row 5 and row 8 values in the definition of done column.

### Sources

- Pixhawk Connector Standard, DS-009 (telemetry port pin order, 3.3 V signal levels): https://github.com/pixhawk/Pixhawk-Standards/blob/master/DS-009%20Pixhawk%20Connector%20Standard.pdf
- Holybro, Pixhawk 6C ports (the manufacturer's pin tables, checked 2026-12-06): https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports
- Holybro, Pixhawk 6C technical specification (port current limits, 6 V maximum input): https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification
- Holybro, power module comparison (PM02 V3: 2S to 12S input, 5.2 V and 3 A output): https://docs.holybro.com/power-module-and-pdb/power-module-comparison
- PX4 documentation, Holybro Pixhawk 6C (POWER input range 4.9 to 5.5 V): https://docs.px4.io/main/en/flight_controller/pixhawk6c.html
- PX4 documentation, Holybro PM02 (5.2 V, 3 A regulator output): https://docs.px4.io/main/en/power_module/holybro_pm02.html
- Raspberry Pi documentation, power supply (typical current by model, 3.3 V GPIO): https://www.raspberrypi.com/documentation/computers/raspberry-pi.html. Checked 2026-12-06 in its source files: https://github.com/raspberrypi/documentation/blob/develop/documentation/asciidoc/computers/raspberry-pi/power-supplies.adoc and https://github.com/raspberrypi/documentation/blob/develop/documentation/asciidoc/computers/raspberry-pi/gpio-on-raspberry-pi.adoc
- NASA-STD-8739.4A, Workmanship Standard for Crimping, Interconnecting Cables, Harnesses, and Wiring: https://standards.nasa.gov/standard/nasa/nasa-std-87394
- What was confirmed, corrected or left open is listed in [TO-VERIFY.md](TO-VERIFY.md).
