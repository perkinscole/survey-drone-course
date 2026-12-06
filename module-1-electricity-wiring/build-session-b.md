# Build Session B: the fault hunt

**Goal:** real faults are put into your own harness in a way that hides from you which are present. You find each one by measurement only, and record the method and the minutes.

**Serves:** MR-6 and MR-7 (a harness fault in the field ends the survey), and the module outcome: you can measure.

**You need**

- The finished harness: W2, W3, W8 and P-PI. Your schematic, wire list and Lesson 1 and Build Session A tables
- 4S pack, cell checker, smoke stopper, PM02, PDB, Pixhawk, multimeter, T1, T2, R-LOAD, R-TEST
- Two 3 A fuses, side cutters, opaque tape, a cup
- 2 m of 28 AWG wire, three male to male jumper wires, soldering iron, heat shrink
- 10 cm of black heat shrink or tape to sleeve two wires
- A pin or fine tweezers, a timer, glasses
- A fresh printed check sheet, and `build-record/test-cards/m1-b-fault-hunt.md`
- Optional: a helper for 5 minutes

> **Safety check.** Do the power check in [SAFETY.md](../SAFETY.md) before connecting a battery. Props off.

The Raspberry Pi stays **unplugged** for the whole hunt. R-LOAD stands in for it. A fault that would hurt the Pi cannot reach it.

## 1. On the job (3 min)

At a field site the ground station shows no data from the payload. There is an hour of light left. The person who finds the fault is not the one who swaps parts until it works. It is the one who measures at the middle of the path, learns which half is good, and halves it again. Three measurements find one fault among eight joints. Today you practice that on faults you cannot see.

## 2. Build task (70 min)

![Three blind draws: two taped fuses, the two W3 signal contacts at P-PI sleeved and shuffled, and two wrapped links, with the test circuit from BEC through P-PI and the link to R-LOAD](diagrams/b-fault-kit.svg)

**Step 0. Finish W8 if it carried over (up to 10 min)**

Build it and pass its check sheet rows before anything else.

**Step 1. Make the blind fault kit (15 min)**

You prepare three pairs of look-alike parts. In each pair you know what the two parts are, and not which one you fitted.

*Draw 1, the fuse.*

1. Glasses on. Take one 3 A fuse. Cut through the plastic body and the thin metal link at the middle with side cutters. Confirm with the meter that it reads open.
2. Wrap one layer of opaque tape around the body of the cut fuse and of a good fuse, so the link cannot be seen and the blades are clear.
3. Drop both in the cup. Shake. Without looking, take one and fit it in F1. Leave the other in the cup, face down.

*Draw 2, W3 at P-PI.*

1. Unplug W3 at both ends. Slide black sleeve over the last 8 cm of the yellow and the green wire at the P-PI end, so the colors are hidden. Cover the W3 PI label.
2. Lift the housing tab with the pin and pull the contacts out of P-PI positions 3 and 4.
3. Hold the two wires behind your back. Pass them from hand to hand several times.
4. Push them back into positions 3 and 4 in whatever order they come, without checking. They are now right or swapped, and you do not know which.

*Draw 3, the 5 V link.*

1. Cut one jumper wire in half. Solder the 2 m of 28 AWG between the halves. Sleeve the joints. Coil the wire tightly.
2. Coil a second, uncut jumper wire around a wad of tape of the same size.
3. Wrap both in tape so only the two pins show and they look the same.
4. Cup, shake, take one without looking. It goes between P-PI position 1 and R-LOAD. A third jumper goes from P-PI position 2 to R-LOAD.

*Draw 4, a pin backed out, if you have a helper.* Hand them this card and leave the room:

> Flip a coin. Tails: do nothing. Heads: on the small white 6 wire plug labeled W3 TELEM2, lift the tiny plastic latch over the yellow or sleeved wire in the second slot with the pin, pull that wire back about 1 mm, and let the latch down. Tell me nothing.

With no helper, do Draw 4 last as an open drill: plant it yourself and record what the meter shows.

**Step 2. Rules of the hunt**

- Measurement only. No unwrapping, no peeling sleeve, no looking through tape, no reading the cup.
- The smoke stopper is in line every time you power up. The wiring has changed.
- The Pi stays unplugged. W3-P1 may be plugged into TELEM2. W8 stays unplugged.
- Start the timer. Write every measurement as you take it: time, what you probed, expected value, reading.
- When you find a fault, write your verdict, fix it, and carry on. One fault can hide another.
- Before you unwrap anything, the verdict table must be complete.

**Step 3. Hunt (35 min)**

Set up `m1-b-fault-hunt.md` with a measurement log and this verdict table:

| Draw | Possible fault | Your verdict: present or absent | Measurement that decided it | Minutes from start |
| --- | --- | --- | --- | --- |
| 1 | F1 open | | | |
| 2 | W3 TX and RX swapped at P-PI | | | |
| 3 | High resistance in the 5 V path | | | |
| 4 | W3-P1 pin 2 backed out | | | |

You choose the order and the method. Your baseline numbers tell you what "right" looks like:

- Build Session A: N6 and N7, with and without R-LOAD.
- Lesson 4: the voltage across R-LOAD in Step A, and the four readings at P-PI positions 3 and 4, with and without R-TEST.
- Lesson 2: what 2 m of 28 AWG does at 0.5 A.

Think before each power-up: what are the two possible readings, and what would each one tell you?

Some facts you may use:

- A good fuse and an open fuse both look the same to a voltmeter on the side nearer the battery.
- A continuity beep passes anything under a few tens of ohms on most meters.
- For Draw 4, an unplugged cable hides a backed-out pin. The fault only shows through the mated connector.
- A pin-to-pin continuity check finds a swap directly. With W3-P1 mated to the powered Pixhawk, R-TEST at P-PI tells a driven pin from a pulled-up or floating one, as in Lesson 4. Work out what a swap and a backed-out transmit pin would each read before you measure.

**Step 4. Reveal (5 min)**

Only now: unwrap the fuse left in the cup and the one in F1, peel the sleeves, unwrap both links, and ask the helper. Score each verdict right or wrong in the table. For any wrong verdict, write which measurement misled you and what you would measure instead.

**Step 5. Restore and re-prove (15 min)**

1. Fit a good, unwrapped fuse. Put green in P-PI position 3 and yellow in position 4. Reseat any backed-out contact until it clicks. If a housing tab no longer clicks, replace the housing.
2. Remove the link, the sleeves and the tape. Uncover the labels.
3. Battery unplugged. Run the **whole** check sheet again on W2, W3 and W8, on a fresh copy. Save it as the module's final sheet.
4. Power up through the smoke stopper with R-LOAD on P-PI positions 1 and 2. Voltage across R-LOAD matches Lesson 4 Step A within 0.05 V.
5. W3-P1 in TELEM2: P-PI position 4 rests at 3.2 to 3.4 V against position 6, and stays above 3.0 V with R-TEST across it.
6. Unplug. Checker on the pack. Storage charge if it will sit more than two days.

**Definition of done**

- The verdict table was complete **before** the reveal, and every verdict has a deciding measurement and a time.
- Every fault that was present is found. A wrong verdict is acceptable if the note beside it names the misleading measurement.
- The final check sheet has every row ticked: **12 continuity checks** and all short checks.
- R-LOAD voltage is within **0.05 V** of the Lesson 4 value, and P-PI position 4 rests at **3.2 to 3.4 V**.
- No part was unwrapped during the hunt, and the Pi was never connected.

## 3. Predict and explain (10 min)

Before the hunt starts, write for each draw the reading you expect if the fault is present and if it is absent. Four draws, two readings each. After the reveal, explain aloud:

1. Why the beep test could not separate the two links.
2. Which single measurement told you the most, and why.
3. Which of these faults a preflight check on the finished aircraft would catch, and which it would miss.

There is no tutor prompt for build sessions. The Lesson 4 prompt's third question covers this ground.

## 4. Industry note (5 min)

Finding faults in aircraft wiring is a taught method, not a talent. The usual approach is called half-splitting: measure at the midpoint of the suspect path, discard the good half, repeat. Shops record each fault with its symptom, the measurement that found it and the fix, so the next person starts with a history. Wiring that has been disturbed is inspected and tested again before the aircraft is released, which is why you re-ran the whole sheet. FAA AC 43.13-1B chapter 11 covers inspection of electrical systems. NASA-STD-8739.4A sets what a reworked harness must meet.

**Could be better:** a person with a meter checks one pin pair at a time and gets bored, and bored inspectors tick rows they did not test. Harness test machines check every pin against every other pin in seconds and can measure resistance under a real current, which is what catches a high-resistance joint. They are priced for factories. A microcontroller, two analog switch boards and your `wire-list.csv` would make a small one, and it would have found Draw 2 and Draw 4 without you.

## 5. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): the fault that took longest and the measurement that found it. One photo: the fault kit before the hunt, wrapped, beside the cup.
- The row in [PROGRESS.md](../PROGRESS.md): faults present, faults found, total minutes.

### Sources

- FAA Advisory Circular 43.13-1B, chapter 11: https://www.faasafety.gov/files/events/SO/SO35/2020/SO35100907/AC_43.13_Chapter_11_Electrical.pdf
- NASA-STD-8739.4A: https://standards.nasa.gov/standard/nasa/nasa-std-87394
- Raspberry Pi documentation (GPIO pins are 3.3 V and not 5 V tolerant, the reason the Pi stays unplugged): https://www.raspberrypi.com/documentation/computers/raspberry-pi.html
- Pixhawk Connector Standard, DS-009 (TELEM pin 2 is TX at 3.3 V): https://github.com/pixhawk/Pixhawk-Standards/blob/master/DS-009%20Pixhawk%20Connector%20Standard.pdf
- The description of half-splitting and of harness test machines is general practice, not taken from a linked document. See [TO-VERIFY.md](TO-VERIFY.md).
