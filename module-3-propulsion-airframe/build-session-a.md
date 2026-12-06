# Build Session A: Finish the airframe

**Goal:** complete the airframe assembly and prove, with props off, that every motor is in the right place, on the right output and spinning the right way.

**Serves:** MR-8 (nothing extra goes on), MR-9 (the aircraft must hold itself level in wind, which starts with correct motor order), MR-11 (Remote ID module mounted).

**You need:**

- The ARF kit, all four arms (arm 1 comes off the thrust stand), the kit's screw bags and tools
- Autopilot set, GPS mast, SiK radio, ExpressLRS receiver, Remote ID module, the harness from Module 1
- Hex keys or drivers (1.5, 2.0, 2.5 and 3.0 mm), paint marker, cable ties, calipers or ruler, masking tape and pen for labels
- One battery, cell checker, smoke stopper
- Laptop with Mission Planner
- A printed copy of the [motor layout](diagrams/a-motor-layout.svg) and a pen

> **Safety check.** Do the power check in [SAFETY.md](../SAFETY.md) before connecting a battery. Props off.

All four propellers are in their box, in another part of the room, for the whole session.

## 1. On the job (3 min)

A new multirotor flips over on its first takeoff, in under a second, breaking four propellers and an arm. The cause is nearly always one of two things: a motor on the wrong output, or a motor turning the wrong way. Both are found on the bench in five minutes by a props-off motor test against a drawing. Shops that build aircraft do not rely on the assembler's memory for this. They test, and they record the test against the drawing.

## 2. Build task (70 min)

![ArduPilot QUAD X motor layout and record sheet](diagrams/a-motor-layout.svg)

ArduPilot's QUAD X layout, seen from above with the nose away from you:

| Motor | Position | Spins | Pixhawk output (W9) | Motor Test button |
| --- | --- | --- | --- | --- |
| 1 | front right | counterclockwise | main 1 | A |
| 2 | rear left | counterclockwise | main 2 | C |
| 3 | front left | clockwise | main 3 | D |
| 4 | rear right | clockwise | main 4 | B |

Holybro's guide is written for PX4 firmware. Holybro's Pixhawk 6C sample wiring diagram draws the same four positions and directions as the table above. Arm numbers printed on the kit follow the kit's scheme. **Use the table above for which output each ESC plugs into**, and use the kit's markings only for which arm (clockwise or counterclockwise motor) goes in which corner.

**Work plan**

1. **Mark the nose (3 min).** Put a tape arrow on the top plate pointing forward. The Pixhawk's arrow and the GPS's arrow will both match it.
2. **Rails, battery board and platform board (8 min).** If Module 1 did not fit them: rubber rings into the hangers, hangers onto the two 10 mm rails, battery board and platform board onto the rails, per the kit guide. Leave the rail positions adjustable. You will slide the battery to set the balance in Build Session B.
3. **Bottom plate, power distribution board, landing gear (8 min).** Check them against your Module 1 drawing. Landing gear screws go into the bottom plate. Do not thread-lock anything yet.
4. **Arms (15 min).** Lay the four arms in their corners before fastening any. A clockwise motor goes front left and rear right, a counterclockwise motor front right and rear left. The kit marks direction on the motor or the plate. Then:
   - Seat each arm's square end in its pocket in the bottom plate.
   - Route each ESC's power lead to the power distribution board and its signal lead toward the Pixhawk. Label each signal lead M1 to M4 by **position**, using the table.
   - Fit the top plate. Start all 16 long arm screws and their flanged locknuts loosely before tightening any, so the plates can settle.
   - Tighten in a cross pattern, a little at a time. Stop when the plates are in firm contact with the arm and the arm cannot be rocked by hand. Carbon plate crushes: more torque after that point only damages it. Holybro's X500 V2 pages give no torque value, see TO-VERIFY.md.
   - Put a paint stripe across each nut and its screw end. This is a **witness mark**: if the stripe is ever broken, the nut has moved.
5. **Motor screws: the too-long screw check (6 min).** The motors come fitted. On each motor, look through the gaps in the base with a light, turning the can by hand. No screw tip may stand above the inside of the motor base, and none may be near the copper windings. A screw that is 2 mm too long reaches the windings, rubs through their coating and shorts the motor. Turn each can a full turn with one finger: it must turn freely with an even, light notchiness and no scraping. Write "4 of 4 clear" or what you found.
6. **Autopilot, GPS, radios (10 min).** Pixhawk on its foam pads, arrow to the nose. GPS on its mast with its arrow to the nose (W6). SiK radio (W7) and ExpressLRS receiver (W8) where your Module 1 drawing puts them, antennas clear of carbon, which blocks radio signals.
7. **Remote ID module (4 min).** It is stand-alone: its own GPS and battery, no wire to the aircraft. Mount it on top, on the platform board or the top plate, with a clear view of the sky, at least 50 mm from the M10 GPS and where you can reach its switch and charging port. Hook-and-loop tape plus one cable tie. Its weight is already a line in your budget. Check the line.
8. **Plug in W9 (4 min).** Signal lead M1 to main output 1, M2 to 2, M3 to 3, M4 to 4. Check the plug orientation against the Pixhawk's pin labels and your Module 1 drawing: signal, power and ground rows are marked on the case.
9. **Motor order and direction test (12 min).**
   - Confirm no propeller is on any motor. Say it aloud.
   - Do the power check. Smoke stopper in line for this first power-up since the wiring changed. Connect the battery.
   - Mission Planner over the SiK radio or USB: Setup, Optional Hardware, Motor Test. Throttle 10%. Press the safety switch if fitted.
   - Stick a short tape flag on each motor can so you can see the direction.
   - Press **Test motor A**. Exactly one motor turns. Write on the printed sheet which corner turned and which way. Repeat for B, C, D.
   - Expected: A front right CCW, B rear right CW, C rear left CCW, D front left CW. The test walks clockwise round the frame starting front right.
   - Disconnect the battery before changing anything.
   - **Wrong corner:** two signal leads are swapped at the Pixhawk. Move them and re-test.
   - **Right corner, wrong direction:** swap any two of that motor's three phase wires, if they are on connectors. If they are soldered or sealed in the arm, do not cut them: reversing direction in the ESC's settings is the other route. Holybro documents it only for its Tekko ESCs, not for the kit's BLHeli S ESC, so it stays in TO-VERIFY.md. Stop and ask Holybro support before trying it.
   - Re-test until all four rows match. Remove the tape flags.
10. **Record.** Sign and date the sheet. File it in `../build-record/inspections/`. Add the arm screws, the Remote ID mount and any changed wire to your drawing in `../build-record/drawings/`.

**Definition of done**

- Motor Test A, B, C, D turns front right, rear right, rear left, front left in that order, with directions CCW, CW, CCW, CW, recorded on the signed sheet.
- All 16 arm locknuts carry an unbroken witness mark, and no arm can be rocked by hand at its root.
- All four motors turn freely by hand with no scraping, and the screw check is recorded.
- GPS arrow, Pixhawk arrow and nose tape arrow point the same way.
- The airframe stands level on its landing gear on a flat bench, all four feet touching.

## 3. Predict and explain (10 min)

Before step 9, write down for each test button (A to D) which corner will turn and in which direction, from memory, without the diagram. Then write what the aircraft would do on takeoff if the front right and rear right signal leads were swapped.

Run the test and compare. Explain to the tutor why the two diagonal pairs spin opposite ways and what yaw (turning the nose) has to do with it. Use [tutor/lesson-2.md](tutor/lesson-2.md), which covers motor direction, and give it your signed sheet.

## 4. Industry note (5 min)

When a production shop builds the first unit of a new design, it does a **first article inspection**: every dimension, part number and functional check on the drawing is verified on that first unit and recorded line by line, before more are built. The aerospace standard for the record is SAE AS9102. The idea is that the first build proves the drawing and the process as much as the part.

One way to do it better: a first article record is usually a form filled in after the fact. Capturing the evidence at the moment of the check (a photo of each motor's direction flag with the test letter in frame, the ground station's log of the test commands) would make the record harder to fill in from memory and easier to trust. Your photo list asks for this.

## 5. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): what was wrong at the first motor test, if anything, and the fix. One photo: the airframe from above with the nose arrow and motor labels visible.
- Fill in the row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [ArduPilot Copter: Connect ESCs and Motors](https://ardupilot.org/copter/docs/connect-escs-and-motors.html): QUAD X diagram (motor numbers, directions, test letters), Motor Test order, props off, reversing a motor. Checked on the live page and its QUAD X drawing on 2026-12-06.
- [ArduPilot AP_MotorsMatrix.cpp](https://github.com/ArduPilot/ardupilot/blob/master/libraries/AP_Motors/AP_MotorsMatrix.cpp): the QUAD X table in the firmware (motor 1 at 45 degrees CCW, motor 2 at -135 CCW, motor 3 at -45 CW, motor 4 at 135 CW, test order 1, 4, 2, 3). Read directly.
- [PX4 guide: Holybro X500 V2 with Pixhawk 6C](https://docs.px4.io/main/en/frames_multicopter/holybro_x500v2_pixhawk6c.html): assembly order, the 16 arm screws with flanged locknuts, motors pre-fitted to arms, GPS mount. Checked against the page source in the PX4 repository. It describes the PX4 build, so its motor numbering is not used here.
- [Holybro X500 V2 documentation](https://docs.holybro.com/drone-development-kit/px4-development-kit-x500v2) and [Pixhawk 6C sample wiring diagram](https://docs.holybro.com/autopilot/pixhawk-6c/sample-wiring-diagram): kit contents, motors and ESCs pre-fitted with XT30 plugs, motor positions and directions. Read 2026-12-06.
- SAE AS9102, Aerospace First Article Inspection Requirement. Cited from memory, see [TO-VERIFY.md](TO-VERIFY.md).
