# Build Session B: Fault hunt, static load test and final weigh-in

**Goal:** find planted faults in the propulsion and structure by inspection and measurement, then prove the airframe carries twice its takeoff weight and balances where it should.

**Serves:** MR-8 (final weight), MR-7 (final endurance number), MR-9 (structure and balance for wind), and the Module 4 first hover, which depends on everything checked here.

**You need:**

- The complete aircraft with the chosen pod fitted. Props in their box
- One battery, cell checker, smoke stopper, laptop with Mission Planner and this module's `code/`
- The signed motor layout sheet from Build Session A, a fresh printed copy, pen
- Hex drivers, paint marker, flashlight, calipers or ruler, tape
- The cracked spare cap from Lesson 4
- For the load test: four equal supports about 150 mm tall (four identical tins or wood blocks), a strap or loop of rope, a strong bag, ballast you can weigh (water bottles, bags of rice), the scale, a steel ruler
- A 10 mm rod or dowel about 300 mm long
- Safety glasses

> **Safety check.** Do the power check in [SAFETY.md](../SAFETY.md) before connecting a battery. Props off.

Three more rules for this session:

- Faults are planted and restored with the **battery disconnected and in its box**.
- The only powered step is the props-off motor test.
- **The aircraft does not leave this session with a planted fault in it.** The session is not done until every card in the sealed answer is restored and re-checked.

## 1. On the job (3 min)

After maintenance, an inspector who did not do the work checks it against the drawing, because the person who did the work sees what they meant to do. On a one-person team you have to be both people. The method is to inspect from a written list, in order, touching each item, and to trust the list over your memory of having done it right.

## 2. Build task (70 min)

### Part 1: write the inspection list (8 min)

Before planting anything, write your propulsion and structure inspection list in `../build-record/inspections/propulsion_structure_checklist.md`. Each line names a thing, a method, and what pass looks like. It must include at least these:

| Item | Method | Pass |
| --- | --- | --- |
| Motor order | Motor Test A to D, props off, against the layout sheet | Front right, rear right, rear left, front left |
| Motor direction | Tape flag on each can during Motor Test | CCW, CW, CCW, CW in test order |
| Propeller type per motor | Battery disconnected. Hold each prop over its motor without fitting it. Thick rounded edge leads in that motor's direction | 4 of 4 match the layout sheet |
| Arm joints | Witness mark on all 16 nuts. Rock each arm tip up and down by hand | Marks unbroken. No movement or click at the root |
| Motor mounts and screws | Flashlight through the motor base. Turn the can by hand | No screw tip near the windings. Free, even rotation |
| Landing gear | Witness marks. Twist each leg by hand | No movement |
| Pod | Count the clamp screws and nuts. Inspect each printed part under the flashlight, flexing it gently | All present. No cracks, no white stress lines |
| GPS and Pixhawk | Arrow direction against the nose tape | Both point to the nose |
| Wiring near structure | Look and feel along W2, W3, W9 where they pass carbon edges | No wire rubbing on carbon, none pulled tight |

Add your own lines. A fault your list has no line for is a fault you find only by luck.

### Part 2: plant (8 min)

1. Battery disconnected, in its box. Props off.
2. Run `python3 code/fault_picker.py plant`. Answer its questions about your build. It shows one card at a time. Do what each card says, press Enter, and the card scrolls away. One card is a decoy that changes nothing. You are not told how many cards are real. The answer is sealed in a file.
3. If someone else is at home, hand them the laptop and leave the room while they do the cards. That is a better hunt.
4. Take a 10 minute break away from the bench. Do the prediction in part 3 during it.

Working alone, you will remember some of what you did. That is accepted. What is being tested is your list: followed line by line, does it catch each fault by its own method, in a way that would also work on an aircraft someone else had built?

### Part 3: hunt (20 min)

1. Work down your list in order. Do every line, including the ones you believe are fine.
2. For the two motor lines: power check, smoke stopper in line, connect the battery, run Motor Test A to D at 10% with the props off, record corner and direction for each on the fresh sheet, disconnect the battery.
3. For each finding write: the list line that caught it, what you measured or saw, and what it would have done in flight. Do not fix anything yet.
4. Write down anything wrong that you did not plant. Real faults count most.

### Part 4: reveal, restore, re-check (10 min)

1. Run `python3 code/fault_picker.py reveal`.
2. For each real card: was it found, and by which line? For any card not found, add or rewrite a list line so it would be, then re-inspect with the new line.
3. Battery disconnected. Restore each card as the reveal says. Renew witness marks. The cracked cap goes in a bag marked REJECT, not back in the parts tray.
4. Repeat the Motor Test A to D once more, props off, and check the result against the signed sheet from Build Session A.
5. Sign the restore list: every card, restored, re-checked, initialed.

### Part 5: static load test at 2 x takeoff weight (14 min)

![Static load test and center of gravity check](diagrams/b-load-test-cg.svg)

In flight the motors hold the aircraft up at the motor mounts. In a hard pull-up or a gust the structure can briefly carry about twice its weight. This test puts that load on the bench.

1. Battery **fitted and strapped as for flight, but disconnected**, connector capped. Props off. Glasses on.
2. Weigh the complete aircraft. This is the takeoff weight less the props: add their weight from the budget.
3. Stand the aircraft on the four supports, one under each motor mount, landing gear hanging free. Measure the height from the bench to the underside of the bottom plate at its center, to 0.5 mm. Write it.
4. Weigh out ballast equal to the takeoff weight. Put it in the bag. Loop the strap over both rails next to the battery board, so the load enters where the battery and pod loads do. Lower the bag gently until the strap carries it, with the bag no more than 20 mm above the bench.
5. The structure now carries its own weight plus the same again: 2 x. Listen while loading. A crack or tick means stop and unload.
6. Leave it 5 minutes. Measure the plate height again. Look at each arm root, the plates around the arm screws, the rail hangers and the motor mounts with the flashlight.
7. Lift the ballast off. Wait one minute. Measure the height a third time.

Pass: no cracking sound, no visible crack or whitening, no gap opened at any arm root, all witness marks unbroken, and the unloaded height returns to within 1 mm of the first reading. Write the three heights. The sag under load is a number worth having: if it is ever larger in a later test, something has loosened.

### Part 6: final weigh-in and center of gravity (10 min)

1. Remove the supports. Update the weight budget with any line that changed. Run `weight_budget.py` with your measured grams per watt and full thrust from Lesson 2. This is the module's final answer for MR-8 and MR-7.
2. Mark the point where the two motor diagonals cross: stretch string from motor 1 to motor 2 and from motor 3 to motor 4, and put a tape cross on the top plate under the crossing.
3. Props off, battery fitted and disconnected. Lay the rod on the bench, side to side. Set the aircraft on it so the rod runs under the bottom plate, left to right, and slide the aircraft forward or back until it balances. Mark the rod's line on the plate edge with tape. Turn the aircraft a quarter turn and repeat with the rod running nose to tail.
4. The two lines cross at the **center of gravity**: the point where the aircraft's weight acts. Measure from there to the tape cross.
5. Target: within 10 mm. The motors sit about 177 mm from the center line, so 10 mm off means the motors on the heavy side work about 6% harder than the others (10 / 177), all flight long. Slide the battery along the rails to correct it, mark the battery's position on the rail with paint, and measure again.

**Definition of done**

- Every real card in the sealed answer was found by a named line of the inspection list, or the list was changed so that it would be, and every card is restored, re-checked and initialed.
- Motor Test after restoring matches the Build Session A sheet: A, B, C, D turn front right, rear right, rear left, front left, as CCW, CW, CCW, CW.
- Static load test at 2 x takeoff weight passed: three heights recorded, unloaded height back within 1 mm, no cracks, no joint movement.
- Final takeoff weight is 2000 g or less, with the margin written down.
- Center of gravity is within 10 mm of the motor diagonal crossing, and the battery position is marked on the rail.
- Final hover minutes to the 30% reserve are written beside MR-7, with the planned survey flight time that fits inside them.

## 3. Predict and explain (10 min)

During the break in part 2, write down:

1. For each line of your inspection list, one fault it would catch and one it would miss.
2. How far the center of the bottom plate will sag under the 2 x load, in mm.
3. Which way the center of gravity will be off before you adjust it: nose-heavy or tail-heavy, and by how much. Think about where the pod and battery sit.

After the session, mark each. Then explain to the tutor why a props-off motor test catches both a swapped signal lead and a swapped phase wire, but cannot catch a wrong propeller. Use [tutor/lesson-4.md](tutor/lesson-4.md) for the structure questions and [tutor/lesson-2.md](tutor/lesson-2.md) for the motor questions.

## 4. Industry note (5 min)

Certified aircraft structure is designed to carry its largest expected load, the limit load, without permanent deformation, and 1.5 times that load without breaking. The rule for transport aircraft is in 14 CFR 25.303 and 25.305, and it is proven by static tests on a complete airframe. Your 2 x bench test is a small proof load in the same spirit, with one honest difference: nobody calculated this aircraft's real flight loads, so 2 x is a round number, not a derived one.

One way to do it better: a proof test gives a pass or fail on the day. Measuring deflection at several load steps, as you did with three heights, and keeping the numbers gives a stiffness record. Repeating the same test after the first hard landing and comparing would show damage that the eye cannot see. Few small-aircraft operators keep such a baseline. You now have one.

## 5. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): faults planted and found, anything real you found, the sag under load, final weight and balance. One photo: the aircraft on its four supports with the ballast hanging.
- Fill in the row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [ArduPilot Copter: Connect ESCs and Motors](https://ardupilot.org/copter/docs/connect-escs-and-motors.html): Motor Test order and directions for QUAD X, props off. Checked against the page source.
- [14 CFR 25.303, Factor of safety](https://www.ecfr.gov/current/title-14/section-25.303) and [14 CFR 25.305, Strength and deformation](https://www.ecfr.gov/current/title-14/section-25.305): cited from memory and not opened. See [TO-VERIFY.md](TO-VERIFY.md).
- The 177 mm figure is half the side of the motor square for a 500 mm diagonal: 500 / 1.414 / 2.
