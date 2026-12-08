# Lesson 4: Improvement study: one build technique against an alternative

**Goal:** run a small, honest experiment on one build technique used on this aircraft, and write up the result with its limits.

**Mission requirements served:** depends on the design you choose. (a) W2 crimp quality: MR-6, because the payload loses power mid-transect if that crimp fails. (b) Fastener locking: MR-2 and MR-7, because a loosening motor screw raises vibration. (c) Pod joining or print settings: MR-8, because strength per gram decides what the pod weighs.

**You need**

- The lever fixture: stiff bar about 250 mm, pivot bolt, two clamps, the 5 kg load cell with its Pico readout from the Module 3 thrust stand
- Safety glasses
- [templates/improvement-study.md](templates/improvement-study.md) and [code/study_summary.py](code/study_summary.py)
- For (a): 16 to 24 lengths of the W2 load leg wire (22 AWG), 150 mm each, the same 0.1 inch contacts W2 uses, the ratcheting crimp tool, plain pliers, the soldering iron if you add the third group, multimeter, inline watt meter, the Pi as a load
- For (b): scrap plate, 16 to 24 M3 screws of one kind, plain nuts, nylon lock nuts, thread locker (applied a day ahead), hex key, paint marker
- For (c): 16 to 20 printed or laid-up coupons made a day ahead, scale reading to 0.1 g if you can borrow one

> **Safety check.** Do the power check in [SAFETY.md](../SAFETY.md) before connecting a battery. Props off.

Only design (a) connects a battery, for the resistance measurement. Wear safety glasses for every pull and break test: wires and coupons let go suddenly.

## 1. On the job (3 min)

A harness shop has always crimped one contact with a hand tool. A technician thinks a different tool gives better joints. The shop does not switch on her say-so, and it does not dismiss her either. It asks for samples from both tools, pulled to failure on the same fixture, with the numbers on one page. Then it asks what the page does not show.

## 2. Concept (12 min)

An experiment answers one question by changing one thing.

**The question** names the technique, the alternative and the measurement: "Does a crimp from tool A hold more pull force on W2 wire than a crimp made with pliers?"

**One variable.** Only the technique differs between groups. Wire, contacts, operator, fixture, day and room are the same. If two things change, you cannot say which one caused the difference.

**Groups and samples.** Group A is your current technique. Group B is the alternative. A sample is one test piece. With 8 to 10 per group you can afford the parts and finish in a session.

**Mix the order.** Make and test samples in an order set by a random draw, not all of A then all of B. Otherwise your tiring hand, or a warming fixture, lines up with one group and looks like a result. This is called randomizing.

**The measurement** is fixed before you start: what is read, with what, in what unit, and what counts as failure.

**Expected result first.** Write what you think will happen and by roughly how much.

**Simple statistics.** Three numbers per group:

- **Mean**: the average. Add the values, divide by the count.
- **Range**: lowest to highest. It shows consistency.
- **Count** (n).

For a build technique the weakest sample often matters more than the mean. A method that averages high but sometimes produces a very weak joint is worse than a steady, slightly lower one, because the aircraft fails at its weakest joint.

**Small-sample caution.** With 8 samples, one odd result moves the mean a lot. Two groups from the very same process will show different means by chance. A plain rule for this course: call a difference real only if the two ranges do not overlap, or if it shows again when you repeat the study. Otherwise say "no clear difference at this sample size". That is a result too.

**Honest limits.** Your result holds for your tool, your parts, your hands and that day. It says nothing yet about heat, cold, vibration over months, or another operator.

**Keep every sample.** A spoiled sample stays in the table with a note. Dropping the ones you dislike is how experiments lie.

![One question, one variable, one measurement](diagrams/l4-experiment.svg)

**Picture it.** Roll one ordinary die 8 times and write down the mean, then roll the same die 8 more times and write that mean. The two means will differ, often by half a point or more, though nothing about the die changed. The die is one unchanged technique, each roll is one sample, and the two sets of 8 are group A and group B. That gap is what chance alone produces at this sample size, so a gap of that kind between your two techniques is no evidence, and the rule about ranges that do not overlap is there to guard against it. Where the picture breaks: a die stays the same all evening, while your hand tires and a fixture warms, so a real study also needs the mixed order that a die does not.

## 3. Bench demo (20 min)

**Stage 1: build and check the fixture (12 min).**

![Lever pull fixture](diagrams/l4-demo-1-pull-fixture.svg)

The 5 kg load cell reads up to about 49 N. A sound crimp or coupon may hold more. The lever lets the cell see a quarter of the sample's load.

1. Bolt one end of the bar to a clamped block as a pivot. Mark the bar 50 mm and 200 mm from the pivot.
2. The sample attaches at 50 mm and anchors to the bench straight below. The load cell hooks at 200 mm and is pulled straight up.
3. Force on sample = load cell reading x (200 / 50) = reading x 4. With the bar level, both pulls are at right angles to it. Keep it near level.
4. Check the fixture: hang a known mass, for example a full 1 liter water bottle weighed on your scale, from the 50 mm mark in place of a sample. The load cell should read one quarter of it. Record the error. If it is more than 5%, find the cause (friction at the pivot, marks in the wrong place) before going on.
5. Set the Pico readout to record the peak value. Pull slowly and steadily, taking about 5 seconds to reach failure, the same for every sample.
6. The fixture's limit is 4 x 49 N = 196 N. A sample that reaches it without failing is recorded as "greater than 196 N", not as 196.

For design (b) you do not need the lever: use the 100 mm hex key arm from Lesson 2 to read breakaway torque.

**Stage 2: prove the data path with example data (8 min).**

![From samples to a result](diagrams/l4-demo-2-data-flow.svg)

1. Run `python3 code/study_summary.py code/example_study_synthetic.csv --png example.png`. The file is **synthetic**: invented numbers that show the format. It is not a measurement of any tool.
2. Read the table and plot. Note that the two example ranges overlap even though the means differ. Say aloud what you could and could not claim from it.
3. Copy the CSV header into a new file for your study. If your value needs arithmetic (lever ratio, torque from force, load per gram), write it in `derive()` where the `TODO(learner)` is, and check one row by hand.
4. Draw your test order: `python3 -c "import random; ids=[g+str(i).zfill(2) for g in 'AB' for i in range(1,9)]; random.shuffle(ids); print(ids)"`. Write it on the study sheet.

## 4. Build task (35 min)

Choose one design. Fill in the question, method and expected result in [templates/improvement-study.md](templates/improvement-study.md) **before** the first test.

**Design (a): crimp quality on W2 wire.**

- Groups: A is the ratcheting crimp tool, used as on the aircraft. B is the same contact closed with plain pliers. C is optional: the wire soldered to the contact with no crimp. Every tool is already on your bench. Nothing is bought for this study.
- Samples: 8 per group. Same wire, same contact lot, 150 mm long, tagged A01 to A08 and B01 to B08 (and C01 to C08), made in the drawn order. If three groups will not fit in the session, drop C. Do not cut the group size.
- Reference line: Table 12-1 of NASA-STD-8739.4A Change 4 gives a minimum of 57 N for a crimp on 22 AWG wire (22 N for 28 AWG, 92 N for 20 AWG). Write beside each group how many samples reached the figure for your wire. The standard's test uses a tensile machine and closed-barrel contacts, so record this as a comparison. It is not a pass against the standard.
- Measurement 1, resistance under load: put each sample in series between the BEC and the running Pi. Read the current on the inline watt meter. Read the voltage drop from the wire, 10 mm back from the contact, to the contact body, with the multimeter on its millivolt range. Resistance = volts / amps. If your meter cannot tell samples apart at this current, write that down: it is a finding about the measurement.
- Measurement 2, pull force: pull each sample to failure on the lever. Record the peak force and how it failed: wire pulled out, wire broke at the crimp, wire broke elsewhere, contact tore.
- Do resistance first. Pulling destroys the sample.

**Design (b): fastener locking.**

- Groups: plain nut, nylon lock nut, plain nut with thread locker cured 24 hours. Three groups of 8, or drop one group.
- Samples: M3 screws through one scrap plate, each tightened to your Lesson 2 arm screw reference torque with the 100 mm arm, each striped.
- Exposure (optional): clamp the plate to a steady vibration source for a fixed time, for example an orbital sander with no paper, clamped upside down, for 5 minutes. **Never use a propeller or an unbalanced motor as a shaker.** Record how many stripes broke.
- Measurement: breakaway torque, the torque in the loosening direction at first movement, with the 100 mm arm and load cell. Mixed order.

**Design (c): payload pod joining or print settings.**

- Groups: two ways of making the same Module 3 coupon. For example two print orientations, two infill settings, or a bonded joint against a screwed joint.
- Samples: 8 per group, weighed and tagged.
- Measurement: load to failure on the lever, loaded the way the pod part is loaded on the aircraft, divided by coupon mass. Unit: newtons per gram.

**For every design:**

1. Enter each reading in the CSV as you take it. Photograph the failed samples in order.
2. Run `study_summary.py` with `--png`. Paste the table and plot into the write-up.
3. Write the result in two or three sentences, the limits, and the last section: what an aerospace shop would need before adopting the better technique.
4. If the study shows your aircraft's current technique is the weaker one, raise an NCR against the affected joint and decide its disposition. Changing the technique means revising WI-001 first.

**Definition of done**

- A CSV with at least 8 samples per group and no deleted rows.
- A table of count, mean, lowest, highest and range for each group, and a saved plot.
- A written result that states whether the ranges overlap and names at least three limits.
- The fixture check from stage 1 recorded with its error in percent.

## 5. Predict and explain (10 min)

Before testing, write on the study sheet:

1. Which group will have the higher mean, and by roughly what ratio.
2. Which group will have the wider range.
3. For (a): how most samples in each group will fail.

After the summary, compare. Then explain aloud to the tutor prompt in [tutor/lesson-4.md](tutor/lesson-4.md) what your data supports and what it does not. Paste in the table.

## 6. Industry note (5 min)

Aerospace shops do not adopt a new process on one bench test. Publicly documented practice includes process qualification with defined sample sizes, workmanship standards that fix the tool and the acceptance test, and first article inspection when a process changes. NASA's workmanship standard for crimping and harnesses, NASA-STD-8739.4 (Revision A with Change 4), is a public example: it specifies the type of crimp tool and requires pull testing of sample crimps against stated minimum values. Sample sizes are often small there too, three pulls per tool setting in one clause, which works because the tool, contact and wire are tightly controlled.

**One way it could be better:** keep every pull test value, not only pass or fail, and trend it by tool and lot. A pass or fail record cannot show a tool drifting toward the limit. A stored number can. A NASA paper on crimp pull test data makes the case for analyzing the measured values.

## 7. Log entry (5 min)

- BUILD_LOG.md: one line (what the study found, or what went wrong with the method and how you fixed it) and one photo.
- PROGRESS.md: the row for Module 5 Lesson 4 with the two group means, the two ranges and "overlap" or "no overlap".

### Sources

- [NASA-STD-8739.4A, Workmanship Standard for Crimping, Interconnecting Cables, Harnesses, and Wiring](https://standards.nasa.gov/standard/NASA/NASA-STD-87394). Opened 2026-12-06 (version A with change 4, active). Section 12.3.1 requires crimp tools with a full-cycle ratcheting mechanism. Section 12.3.5 requires a three-sample pull test at each tool setting considered for a new crimp process, against table 12-1. No pull force value from it is used in this lesson.
- [NASA Technical Reports Server: Analysis of Pull Force Test Results for Crimped Connections](https://ntrs.nasa.gov/citations/20210025663). The record and its abstract were opened 2026-12-06. The paper itself was not read.
- [SAE AS9102, Aerospace First Article Inspection Requirement](https://www.sae.org/standards/content/as9102c/). A paid standard, named only as the public reference for first article inspection. Not read.
- [AIRCRAFT.md](../AIRCRAFT.md): load cell, test coupons, W2.
