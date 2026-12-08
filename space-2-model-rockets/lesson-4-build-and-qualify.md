# Space 2, Lesson 4: Build and qualify it

**Goal:** build your design from standard parts so that the rocket on the table matches the design sheet, then qualify it for flight with seven ground tests, none of which ignites anything.

**Serves:** SR-1, SR-3 and SR-9: legal materials, stability shown on the as-built rocket, and a record for every build step and every flight.

**You need:**

- Your design sheet with `Checks failed: 0`, and `code/data/my_design.json`
- The scratch-build parts from [parts.md](parts.md): body tubes, nose cone, 18 mm motor mount kit, balsa sheet, launch lug, shock cord, parachute
- Wood glue, a sharp hobby knife and a cutting mat, a metal ruler, fine sandpaper on a flat block, pencil, a paper strip, masking tape, modeling clay
- The 0.1 g scale, string, a door frame
- One motor of the type you designed for, in its package until ground test G2
- Copies of [templates/build-record.md](templates/build-record.md) and [templates/flight-card.md](templates/flight-card.md)

> **Safety check.** No motor is ignited in this session, and **nothing is ever ignited on the ground as a test**: no motor, no ejection charge, no starter. One motor is slid in for tests G2, G3 and G5 with no starter, away from heat and flame, and goes back in its package. Cut away from your hands, on the mat, with a sharp blade.

## 1. On the job (3 min)

A flight structure arrives for integration 4% over its predicted mass. Nobody did anything wrong: adhesive, paint and fasteners each came in a little heavy. The mass properties engineer does not shrug. They weigh it, find the new balance point, rerun the stability and performance numbers with the as-built values, and sign that the vehicle that exists still meets the requirements the designed one met. Then they write down what changed. Today the vehicle is 300 mm long and the engineer is you.

## 2. Concept (12 min)

![Added mass moves the CG](diagrams/l4-concept-moment-shift.svg)

**As designed is not as built.** Your design sheet describes a rocket that does not exist yet. Glue, paint, a fin cut 2 mm long and a nose cone seated deeper than you assumed all move the real one away from it. The numbers that kept the design safe, margin above all, have to be shown again on the real object. That is **qualification**: evidence, from the thing itself, that it meets its requirements.

**Where mass goes matters more than how much.** Add a small mass to a rocket and its balance point moves toward it. Read the equation aloud:

**CG shift = m × arm / (M + m)**

- **m** is the added mass, in grams.
- **arm** is the distance from the old CG to where the mass was added, in mm.
- **M** is the mass before, in grams.
- The shift is in mm, toward the added mass.

Double the added mass and the shift nearly doubles. Double the arm and the shift doubles exactly. **Sanity check:** 3 g of glue and paint at the fins of a 55.6 g rocket, 78.8 mm behind the CG: 3 × 78.8 / 58.6 = **4.0 mm toward the tail**, which takes 0.16 calibers off the margin of a 25 mm rocket. The same 3 g of clay in the nose tip, 178.2 mm ahead of the CG: **9.1 mm forward**, adding 0.36 calibers.

So: **fillets and paint at the tail cost margin. A little nose weight buys it back at more than double the rate.** It also costs altitude, so use it only when a check demands it.

**Three things a scratch build must get right:**

- **Fins straight and evenly spaced.** A fin glued at an angle steers the rocket for the whole flight.
- **The motor held both ways.** A thrust ring ahead of it takes the push. A hook behind it holds it against the ejection charge, which otherwise spits the motor out and leaves the parachute in the tube.
- **The recovery system able to leave.** The nose cone must hold in handling and still slide off freely.

**The record.** A build record says what was built, from what, in what order, with which measurements. A flight card puts predicted and actual side by side.

**Picture it.** A seesaw. The pivot is the **CG**. A small child sitting right at the far end can balance a heavy adult sitting close to the pivot, because what counts is weight times distance from the pivot: the **m × arm** on top of the equation. Three grams of paint out at the fins is the child at the end of the board. Where the picture breaks: a seesaw's pivot is bolted down, while on a rocket nothing holds the balance point in place, so the "pivot" itself slides toward the added mass, and the equation tells you how far.

## 3. Bench demo (20 min)

### Stage 1: mark fin lines on a spare tube (10 min)

![Fin alignment](diagrams/l4-bench-fin-guide.svg)

Use the third tube from the pack as a practice piece.

1. Wrap a paper strip round the tube and mark where it overlaps. Lay it flat. The distance between the marks is the circumference. Divide it into three equal parts and mark them.
2. Wrap the strip round the tube again, near the back end, and copy the three marks onto the tube.
3. Hold the tube in the corner of a door frame so it lies straight along the edge. Run the pencil along the edge at each mark to draw three lines down the tube.
4. **Predict** (part 5, Prediction 1), then measure the gaps between the lines at the front of the tube and at the back with the strip. They should match each other within 1 mm.

### Stage 2: a test joint (10 min, plus overnight)

1. Cut one practice fin from balsa scrap. Stack and sand its root edge flat and square on the sanding block.
2. Lightly sand the tube's glossy surface along one line. Glue does not hold well to a glassy surface.
3. Spread a thin line of wood glue on the root edge, press the fin onto its line, hold it for a minute, and sight along the tube from behind: the fin must stand straight out from the center, on its line.
4. When it holds itself, run a small bead of glue along both sides of the joint and smooth it with a fingertip. This is a **fillet**. It spreads the load over more of the tube.
5. **Tomorrow, break it off by hand.** Look at what failed. If paper tore away from the tube, the joint was stronger than the tube and that is what you want. If the fin came off clean, the surface was not sanded or the glue was too thin.

## 4. Build task (35 min today, then finished over several evenings)

Glue sets the pace. The steps below are in build order. The ground tests come last, when everything is dry. Fill in [templates/build-record.md](templates/build-record.md) as you go: date, step, part, what you measured, a photo.

### Build

1. **Weigh every part before any glue.** Write the masses in the build record next to the design sheet's numbers.
2. **Motor mount.** Assemble the mount kit by its own instructions: hook, thrust ring, centering rings. The motor should slide in until it meets the thrust ring, and the hook should snap over its back end. Glue the mount into the body so the motor's back end sits where your design file says.
3. **Fins.** Cut them with the grain along the leading edge. Stack all three and sand them to the same outline. Mark the tube as in the bench demo and glue one fin at a time, sighting each from behind. Fillet both sides when all three are set.
4. **Launch lug.** On a line midway between two fins, at the position on your design sheet, parallel to the tube.
5. **Shock cord.** Anchor it inside the body as the parts' instructions show, well below the tube's front edge so the nose cone still seats. Tie the other end to the nose cone. Attach the parachute at the nose cone end.
6. **Altimeter mounting**, as its instructions say, with any vent hole they ask for.
7. **Paint, if you want it, now**, in thin coats, and let it dry fully. Then weigh.

### Ground tests

![Ground tests G1 to G7](diagrams/l4-build-ground-tests.svg)

Record each in `build-record/inspections/s2-ground-tests.md` with its number.

| ID | Test | How | Pass |
| --- | --- | --- | --- |
| G1 | Mass | Flight ready, altimeter in, no motor, on the 0.1 g scale | Within **5%** of the design sheet's mass without motor. If not, put the as-built mass and CG in `my_design.json`, re-run `design_sheet.py`, and it still prints `Checks failed: 0` |
| G2 | Center of gravity | Balance with the motor in, no starter, three times | Margin from your Barrowman CP and this CG is **1.0 caliber or more**, and no more than 2.5 |
| G3 | Swing test | As in Lesson 2: loaded, no starter, outdoors, 5 m clear | Nose first on **3 of 3** swings |
| G4 | Fins and lug | Sight from behind. Tug each fin sideways with two fingers. Slide the lug on the launch rod | Each fin within **1 mm** of its line at the tip. No movement. The lug slides freely |
| G5 | Motor retention | Push the motor forward by hand, then pull it back | No movement either way until you lift the hook |
| G6 | Nose cone fit | Hold the rocket by the nose cone alone. Then hold the body and give one firm shake, nose down | It holds the rocket's weight, and it slides off on the shake. Too tight: sand the shoulder. Too loose: one wrap of masking tape |
| G7 | Recovery, by hand | Pack wadding and parachute as for flight. Pull the nose cone off and draw the cord out | The parachute slides out without force and opens fully. Lines untangled. The cord holds a firm tug at both ends |

**One fail stops the list.** Fix it, write the fix in the build record, and start again at G1, because a fix changes mass.

If G2 fails low, add modeling clay inside the nose cone tip, a gram at a time. Use the equation from the Concept to predict how much before you add it. Then return to G1.

### The flight card

Fill in the top half of [templates/flight-card.md](templates/flight-card.md) for the first flight of this rocket, using the as-built mass: predicted altitude at your fitted Cd and at Cd ±0.2, delay, speed off the rod, descent rate, drift. It flies in Build Session B.

### Definition of done

- The build record has a row for every step, with **each part's mass before assembly** and the as-built mass.
- G1 to G7 are all recorded as passed, in order, with numbers: **mass within 5%** or the sheet re-run at zero failed checks, **margin 1.0 to 2.5 calibers**, **3 of 3** swings, fins **within 1 mm**.
- The test joint was broken and what failed is written down.
- The first flight card has its prediction filled in.

## 5. Predict and explain (10 min)

**Prediction 1, in the bench demo.** How far apart, in mm, should your three fin lines be around the tube? Circumference divided by 3. Write it before you measure.

**Prediction 2, before G1.** The as-built mass. Your design sheet allowed 10% for glue and paint. Will the real figure be under, on or over? Write a number in grams.

**Prediction 3, before G2.** The as-built CG with the motor in. Start from the design sheet's CG and use the Concept's equation for the mass you added and where.

After:

1. What fraction of the finished mass was glue and paint? Where on the rocket did most of it go, and which way did it move the CG?
2. Was your predicted CG within 5 mm? If not, which part's position did you have wrong?
3. Which ground test would catch a motor mount glued 10 mm too far back? Which would catch a parachute packed too tight?

Then explain aloud why a fix made after G5 sends you back to G1 and not just to G5. Use the tutor prompt in [tutor/lesson-4.md](tutor/lesson-4.md).

## 6. Industry note (5 min)

Aircraft and spacecraft are built against a controlled design and delivered with an as-built record: what was installed, in what configuration, what was measured, what deviated and who accepted it. Mass and center of gravity are measured on the real article and compared with the predicted values, and a difference is dispositioned in writing. In aircraft maintenance the same habit is a duty: the FAA's Aviation Mechanic Airman Certification Standards list "create a maintenance record for a weight and balance change" as a skill a mechanic must demonstrate.

One way it could be better: weighing only at the end tells you the total is off but not which step did it. Weigh after each stage, as your build record asks, and you can see mass growth while there is still time to do something about it.

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): design mass against as-built mass, design CG against as-built CG, final margin, and which ground test failed first, if any. One photo: the finished rocket on the scale with the reading visible.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [FAA-S-ACS-1, Aviation Mechanic General, Airframe, and Powerplant Airman Certification Standards](https://www.faa.gov/training_testing/testing/acs/Aviation_Mechanic_Certification_Standards.pdf), read on 2026-12-08 (General Subject C, Weight and Balance, skill AM.I.C.S7, and the other weight and balance elements)
- [NASA Rockets Educator Guide](https://www.nasa.gov/wp-content/uploads/2012/07/rockets-educator-guide-20.pdf) (swing test with the rocket set up as for launch, adding mass to the nose to move the center of mass forward)
- [14 CFR 101.22](https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-101/subpart-C/section-101.22) (paper, wood or breakable plastic, no substantial metal parts)
- NAR Model Rocket Safety Code, revision of August 2012, rules 1, 5 and 10, read in a reprint. Details in [TO-VERIFY.md](TO-VERIFY.md)

The construction techniques here (sanding the tube, fillets, grain along the leading edge, the door frame, the paper strip) are common hobby practice written from general knowledge, not from a source opened on 2026-12-08. The pass limits in G1 to G7 are this course's choices. Where a part's own instructions differ, follow the part's instructions.
