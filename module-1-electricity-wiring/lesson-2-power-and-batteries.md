# Lesson 2: Power, wire sizing, fuses and lithium battery safety

**Goal:** estimate the aircraft's hover current from its weight, choose the wire and fuse for W2 with arithmetic, and carry out the first balance charge with a written cell log.

**Serves:** MR-7 (12 minute flight, land with 30 percent left), MR-8 (2.0 kg), and the lithium battery procedure in SAFETY.md.

**You need**

- Balance charger with its XT60 charge lead, metal box, sand bucket, cell checker, pack A (and pack B if you have it)
- Multimeter, smoke stopper, PM02, PDB, Pixhawk, T1, R-LOAD, two jumper wires
- 2 m of 28 AWG wire and 2 m of 20 AWG wire, each cut into two 1 m pieces, ends stripped
- One inline fuse holder and one 3 A fuse
- The BEC, to read its markings. It is not powered today
- A clock, and `build-record/parts/battery-log.md`

> **Safety check.** Do the power check in [SAFETY.md](../SAFETY.md) before connecting a battery. Props off.

## 1. On the job (3 min)

A payload wire chafes through on a carbon frame edge in flight. If the wire has a fuse at the battery end, the fuse opens, the camera goes dark and the aircraft flies home. If it has no fuse, a lithium pack pushes hundreds of amps through a thin wire until the insulation burns. The fuse rating and its position were chosen at a bench, with arithmetic, weeks earlier.

## 2. Concept (12 min)

**Power** is the rate of using energy. The unit is the watt (W). Power = volts x amps.

- R-LOAD in Lesson 1: 5 V x 0.5 A = 2.5 W. That is why it was warm.
- A wire is a resistor too. The heat made in it is current x current x resistance. Double the current and the heat goes up four times. Thin wire has more resistance per meter, so it drops more voltage and runs hotter.

**Wire gauge.** AWG (American Wire Gauge) numbers run backwards: a smaller number is a thicker wire. Copper wire resistance, in ohms per meter:

| AWG | 12 | 14 | 20 | 22 | 28 |
| --- | --- | --- | --- | --- | --- |
| ohm per meter | 0.0052 | 0.0083 | 0.033 | 0.053 | 0.213 |

**Battery capacity and C rating.** Your pack holds 5000 mAh, which is 5 Ah: 5 A for one hour. "C" is current as a multiple of that. 1C is 5 A. The charge limit in SAFETY.md is 1C. A pack sold as 50C claims it can supply 250 A in a burst. Treat that as the size of the hazard.

**The power tree** shows every load and the voltage it should see.

![Power tree from the 4S pack through W1, PM02 and the PDB to the ESCs, the Pixhawk and its ports, and through W2, fuse and BEC to the Pi](diagrams/l2-power-tree.svg)

**Hover current, from the weight budget.** A planning figure for this size of propeller is about 8 grams of lift per watt. Module 3 measures the real figure. At the 2.0 kg limit (MR-8): 2000 / 8 = 250 W for the motors. Add about 10 W for the electronics. 260 W / 14.8 V = about 17.6 A.

**Fuses.** A fuse is a thin link that melts when the current passes its rating. It protects the wire after it, so it sits at the source end of that wire. It does not protect the load from a wrong voltage. Choose a rating above the normal load and far below what the wire can carry.

**Picture it.** Think of a garden hose fed from a rain barrel, with a shut-off valve. The barrel is the battery, the hose is wire W2, the water is the current, and the valve is fuse F1. If the hose splits halfway along, a valve at the barrel stops the spill, and a valve at the nozzle end does nothing because the water never reaches it. That is why the fuse sits at the source end and protects the wire after it. Where the picture breaks: a valve is closed by a person and opens again, while a fuse acts by itself when the heat from current x current x resistance melts its link, stays open for good, and reacts to too much current, never to a wrong voltage.

## 3. Bench demo (20 min)

**Stage 1. Start the balance charge (8 min)**

A balance charge fills the pack while holding all four cells at the same voltage. It uses both leads.

![Pack in the metal box with the lid resting, main lead and balance lead to the charger, sand bucket beside it](diagrams/l2-demo-1-charge-setup.svg)

1. Inspect pack A: no swelling, dents or torn wrap. Read the cells with the checker. Start `battery-log.md` with the table in the build task.
2. Pack in the metal box on the surface that does not burn. Lid resting on top.
3. Charger settings: **LiPo, 4S, 5.0 A, balance charge.** Use 5.5 A only if you bought a 5500 mAh pack. Lower is always allowed.
4. Connect the balance lead, then the main lead.
5. The charger must report 4 cells. If it reports anything else, stop.
6. Start. Note the time. You stay in the room until it ends.

**Stage 2. Voltage drop in thin and thick wire (8 min)**

![The Pixhawk 5 V pin feeding the 10 ohm resistor through 1 m of test wire out and 1 m back, with the voltmeter at the source end and the load end](diagrams/l2-demo-2-voltage-drop.svg)

1. Flight battery not available while pack A charges? Use pack B. With one pack, do this stage first and start the charge after it.
2. Power the Pixhawk through the smoke stopper as in Lesson 1. T1 on TELEM2.
3. Clamp one 1 m piece of 28 AWG from T1-1 to R-LOAD and the other from R-LOAD back to T1-6.
4. Write your predicted drop. Measure volts across T1-1 and T1-6, then across R-LOAD. Subtract.
5. Swap in the two 20 AWG pieces. Predict, measure, subtract.
6. Unplug the battery.

**Stage 3. Fuse and holder (4 min)**

![A mini blade fuse in its inline holder with the meter on continuity across the two holder leads](diagrams/l2-demo-3-fuse-check.svg)

1. Seat the 3 A fuse in the holder. Meter on continuity across the two holder leads. It beeps.
2. Pull the fuse. It goes silent. Look through the fuse body at the link you just tested.
3. Read the voltage rating printed on the fuse or its packet. It must be 32 V DC or more. The aircraft's highest voltage is 16.8 V.

## 4. Build task (35 min)

Two jobs run side by side: the charge log, and the power budget for the aircraft and W2.

**Job 1. Cell log (a line every 15 minutes)**

| Time | Cell 1 | Cell 2 | Cell 3 | Cell 4 | Pack V | mAh in | Warm? |
| --- | --- | --- | --- | --- | --- | --- | --- |
| start | | | | | | 0 | |

Read the cells from the charger's screen. Touch the pack each time. Stop the charge if it is warm, swollen or smells. When the charger ends, read the cells once more with the checker and write the spread: highest cell minus lowest cell.

**Job 2. Power budget**

Create `build-record/test-cards/m1-l2-power-budget.md`. Work each line by hand and write the sum, not only the answer.

![Fuse F1 on the W2 source leg within 10 cm of the PDB tap, compared with the wrong position at the BEC end](diagrams/l2-fuse-placement.svg)

1. **Hover power and current.** Repeat the concept sum with your own numbers if Module 0 gave you a weight estimate. Otherwise use 2.0 kg.
2. **Per ESC.** Hover current / 4. Compare with the 20 A rating. Then compare the whole hover current with the PM02's battery lead: Holybro rates its XT60 plug and 12 AWG wire at 30 A continuous and 60 A for one minute.
3. **C rate in hover.** Hover current / 5 A.
4. **Flight time.** MR-7 leaves 30 percent in the pack, so 70 percent of 5 Ah is usable. Usable Ah / hover amps x 60 = minutes. Compare with 12 minutes. Write one sentence on the margin you see.
5. **W2 normal current, source leg.** The BEC can deliver 5 V x 3 A = 15 W. Assume it wastes 15 percent, so it draws about 15 / 0.85 = 17.6 W. At the land-now voltage of 14.0 V that is 17.6 / 14.0 = about 1.3 A. This is the largest normal current in the source leg.
6. **Fuse.** 3 A is more than twice 1.3 A, so it will not open in normal use. Now the fault case. Assume the pack and its leads have about 0.02 ohm of internal resistance (a planning figure). A dead short at the BEC end of a 30 cm, 20 AWG source leg adds 0.6 m x 0.033 = 0.02 ohm. Current = 16.8 / 0.04. Write the answer and what it would do to 20 AWG wire without F1.
7. **Source leg gauge.** Heat in 1 m of 20 AWG at the full 3 A the fuse allows: 3 x 3 x 0.033 W. Write it. Is 20 AWG enough? Would 28 AWG be? Do the same sum with 0.213.
8. **Load leg gauge.** The Pi working hard draws about 1.2 A (Raspberry Pi's stress figure). The load leg is 15 cm out and 15 cm back. Work out the drop for 22 AWG and for 28 AWG. Your budget for the whole path from BEC to Pi header, contacts included, is 0.15 V.
9. **Decision.** Write the gauge for each leg, the fuse rating, the fuse position (distance from the tap, 10 cm or less) and which wire it sits in.

**Job 3. Storage charge**

SAFETY.md: a pack that will sit more than two days goes to 3.80 V per cell.

- With two packs: when pack A finishes, put pack B on the charger's **storage** mode. Log start and end cells.
- With one pack: if Build Session A is within two days, leave pack A full in the box. If not, run storage mode on pack A now and stay with it. Chargers discharge slowly, so this can take over an hour. Plan the calendar to avoid it.

**Definition of done**

- Pack A log ends with every cell between **4.17 and 4.20 V**, spread **0.03 V or less**, and "no" in every Warm column.
- The power budget shows a hover current in amps, a flight time in minutes, and a W2 decision with gauge, fuse rating and fuse position.
- Stage 2 measured drops are written beside their predictions.
- Any pack not used within two days reads **3.78 to 3.82 V** per cell.

If the charge has not finished at 90 minutes, stay until it does, or stop it and note the cell voltages. Never leave it running.

## 5. Predict and explain (10 min)

The prediction was Stage 2: the two voltage drops, written before measuring. A sound prediction is about 0.21 V for 28 AWG and about 0.03 V for 20 AWG.

Paste [tutor/lesson-2.md](tutor/lesson-2.md) into an AI assistant with your power budget and cell log. Explain aloud why F1 sits where it does.

## 6. Industry note (5 min)

Aircraft maintenance practice sizes each wire from three things: the current it must carry, the voltage drop allowed over its length, and the heat it can shed where it is routed. The circuit protection is then chosen to protect that wire. FAA Advisory Circular 43.13-1B, chapter 11, covers wire selection and circuit protection for aircraft electrical systems and is free to read. You did a small version of the same sums.

**Could be better:** a fuse is silent. It opens once, tells nobody why, and must be replaced by hand. Larger aircraft are moving to electronic circuit breakers, often called solid state power controllers, which limit current, can be reset by command and report each trip. On a 2 kg survey aircraft the cheap version is to have the autopilot log payload current, so a rising draw is seen in the flight log before the fuse ever opens.

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md). One photo: the charge setup with the lid resting and the charger screen readable.
- The row in [PROGRESS.md](../PROGRESS.md): final cell spread, hover current estimate and flight time estimate.

### Sources

- [SAFETY.md](../SAFETY.md), lithium battery procedure, and [AIRCRAFT.md](../AIRCRAFT.md), electrical limits. These govern the lesson.
- Raspberry Pi documentation, power supply (Pi 4: 0.6 A idle, about 1.2 A under stress, 3 A supply recommended): https://www.raspberrypi.com/documentation/computers/raspberry-pi.html. Checked 2026-12-06 in its source file: https://github.com/raspberrypi/documentation/blob/develop/documentation/asciidoc/computers/raspberry-pi/power-supplies.adoc
- Holybro, power module comparison (PM02 V3: 2S to 12S input, board rated 60 A continuous, 5.2 V 3 A output): https://docs.holybro.com/power-module-and-pdb/power-module-comparison
- Holybro, connector and wire rating (XT60 with 12 AWG: 30 A continuous, 60 A burst): https://docs.holybro.com/power-module-and-pdb/power-module/connector-and-wire-rating
- Holybro, X500 V2 kit (BLHeli S 20 A ESCs, 4S 2000 to 5000 mAh battery recommended, checked 2026-12-06): https://docs.holybro.com/drone-development-kit/px4-development-kit-x500v2
- FAA Advisory Circular 43.13-1B, chapter 11, Aircraft Electrical Systems: https://www.faa.gov/regulations_policies/advisory_circulars/index.cfm/go/document.information/documentID/99861
- The 20 and 22 AWG rows of the wire table agree with table 11-9 of AC 43.13-1B within 3 percent. The 8 grams per watt figure, the BEC efficiency and the pack resistance are planning values, not checked against a source. See [TO-VERIFY.md](TO-VERIFY.md).
