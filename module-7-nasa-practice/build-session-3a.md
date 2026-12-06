# Module 7, Build Session 3A: Inspecting W2 and W8, and pull-test evidence

**Goal:** finish the formal inspection of the harness you built, and produce pull-test evidence for each crimp type on it.

**Mission requirements served:** MR-7 (W2 is on the flight battery), MR-9 (W8 is the pilot's link).

**You need**

- The aircraft, **battery removed from the airframe**
- Your inspection findings sheet from Lesson 3, with the criteria table filled
- Loupe or USB microscope, lamp, white card, multimeter
- Spare terminals of every crimp type on W2, W3 and W8, matching wire, the Module 1 crimp tool
- Load cell, HX711, Pico, bench clamp, locking pliers, safety glasses
- Masking tape and a pen for tags

No battery is connected in this session. The Pico runs from laptop USB.

## 1. On the job (3 min)

A harness shop is asked why a batch of cables failed in the field. They can answer in an afternoon, because every build day started with five sample crimps pulled to failure and logged with the tool's serial number. The log shows the day the readings dropped by a third: a worn die. Without those samples the only evidence would have been the failed aircraft.

## 2. Build task (70 min)

### Step 1. Inspect W2, payload power (25 min)

W2 runs from the power distribution board through the 3 A fuse and the 5 V regulator (BEC) to the Pi. It is the only cable you built that connects to the flight battery, so it gets the most time.

1. Photograph the routing. Do not desolder W2 from the power distribution board for inspection. Inspect that end in place.
2. Work from the battery side to the Pi, and record a verdict for each item:
   - **Board joint.** Solder joints are outside NASA-STD-8739.4, which covers crimps and cables. Do not judge the solder against it. Do judge what the cable criteria cover: is the wire supported so the joint carries no load when the cable moves (C5)? Is the insulation melted back, leaving more bare conductor than at any other joint?
   - **Fuse holder.** Is the fuse the 3 A one on the drawing? Are the holder's leads strained or kinked where they enter it?
   - **Every crimp or splice** on the way to the BEC and from the BEC to the Pi: C1 to C4 from four sides.
   - **Cable run.** C6 bend radius at each bend, measured against the limit you wrote in the criteria table. C7 tie spacing, measured with a ruler between each pair of ties. C8: every point where W2 passes a carbon plate edge, a standoff or a screw. Carbon edges cut insulation. Look for a flat or shiny mark.
   - **Polarity and labels** at both ends against the drawing (C9).
3. With the multimeter on resistance, battery still out: check that W2's positive and negative are not shorted to each other at the Pi end, and that the fuse has continuity.
4. Write findings as you go. Dispositions: accept, rework or replace. No rework today.

### Step 2. Inspect W8, receiver cable (15 min)

W8 runs from Pixhawk TELEM3 (JST-GH 6 pin: 5 V, TX, RX, ground) to the ExpressLRS receiver.

1. Unplug at TELEM3 by the housing. Leave the receiver end attached if it is soldered.
2. Inspect: the JST-GH crimps you can see, C1 to C4. The receiver end for strain relief (C5): a receiver hanging by its solder pads is a reject. The cable run for C6 to C8. Labels (C9).
3. Check pin order against the drawing with the multimeter on continuity: TELEM3 TX goes to receiver RX, TELEM3 RX to receiver TX, 5 V to 5 V, ground to ground. Only four of the six positions are used.
4. Look at the receiver's antenna while you are there. It is not part of W8, but a kinked or prop-reachable antenna is a finding for the FMEA row on the pilot link.

### Step 3. Pull-test samples for each crimp type (25 min)

Sample crimps only. **Never pull-test a cable that will fly.** A crimp that survives a proof pull may have been weakened by it.

1. List each distinct crimp type on W2, W3 and W8: terminal type, wire gauge, tool and die position. Typically two or three types.
2. For each type make **5 samples** on 150 mm wires, with the same tool and setting used on the harness.
3. Inspect each sample under magnification first. A sample that fails C1 to C4 is not pulled. Remake it, and count how many you had to remake. That count is evidence too.
4. Write the acceptance number for each type on the sheet, and where it came from: Table 12-1 of the standard if it lists your wire gauge (the numbers are on the findings sheet and in Lesson 3 Stage 2), otherwise the terminal maker's figure. Read the gauge off the wire's insulation or reel label. Do not assume it. If neither source has a value, write "no published value" and use the samples only to look at consistency.
5. Predict the lowest and highest peak force for the type before pulling.
6. Pull each sample as in Lesson 3 Stage 2, safety glasses on, stopping at 45 N. Record peak force and failure type.
7. For each type compute, with a calculator: the lowest, the highest, and lowest divided by highest.

Reading the results:

- All five reach 45 N without failing: record "did not fail at 45 N". If the acceptance number is above 45 N, your load cell cannot verify it. Say so on the sheet.
- Lowest divided by highest under about 0.7: the process is inconsistent even if every sample passed. That is a finding against the tool or technique, and it applies to the harness crimps made the same way.
- Any sample where the wire slid out of the crimp intact: look at that crimp type on the harness again under magnification before you leave the bench.

### Step 4. Tally (5 min)

At the bottom of the findings sheet write: findings per cable, how many are rework and how many replace, and the list of parts you need for Build Session 3B. Tag each cable with masking tape: "inspected, N findings".

**Definition of done**

- W2 and W8 each have a verdict for every applicable criterion at every termination and along the run, and the tie spacing and tightest bend are recorded **in millimeters**.
- **5 pull samples per crimp type**, each with a peak force in newtons and a failure type, plus the lowest, highest and their ratio.
- Every finding on W2, W3 and W8 has a photo and a disposition.
- The parts list for rework is written.

## 3. Predict and explain (10 min)

Predictions: the lowest and highest pull force for each crimp type, written before pulling. Also write, before Step 1, **which cable will have the most findings**. Compare both.

Use [tutor/lesson-3.md](tutor/lesson-3.md) and explain: what your pull results say about your crimp process, and one thing they cannot tell you about the crimps on the aircraft.

## 4. Industry note (5 min)

In NASA's standard (clause 12.3.5) the pull test belongs to proving the crimp process, which means the combination of tool, contact and wire, on samples: three at the start and end of each shift or production run, all three passing, with the record traceable to the tool and setting. The crimps on the hardware itself are inspected, every one (clause 12.1.1), and not pulled. A published NASA analysis of 780 crimp pull-force results (see Sources) found most failed well above the minimum. Production harness shops outside spaceflight add automated crimp force monitoring on the press, which checks every crimp as it is made.

A small builder has a hand tool with no calibration record and tests nothing.

**One improvement.** Even without calibration, a builder can track the tool against itself. Keep the five-sample pull results for each session in one CSV, and plot lowest force by date. A falling line means a worn tool or a changed batch of terminals, long before a crimp fails in the air. Your thrust stand already logs force to a file, so the only new work is keeping the file.

## 5. Log entry (5 min)

- **BUILD_LOG.md:** one line. The finding you least expected, and on which cable. Photo: the five pulled samples of one type laid out in order of force.
- **PROGRESS.md:** total findings across W2, W3 and W8, and the lowest pull force per crimp type.

### Sources

Opened and read on 2026-12-06. Details in [TO-VERIFY.md](TO-VERIFY.md).

- NASA-STD-8739.4A with Change 4, chapter 12 and Table 12-1: <https://standards.nasa.gov/standard/nasa/nasa-std-87394>
- Analysis of Pull Force Test Results for Crimped Connections, NASA Technical Reports Server record 20210025663 (abstract read): <https://ntrs.nasa.gov/citations/20210025663>

Not opened, the host could not be reached:

- NASA Workmanship Standards pictorial reference: <https://workmanship.nasa.gov/>

Used directly:

- [AIRCRAFT.md](../AIRCRAFT.md) wire list: W2 route and fuse value, W8 port and signals.
