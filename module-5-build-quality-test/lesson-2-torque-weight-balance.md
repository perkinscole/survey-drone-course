# Lesson 2: Torque, fastener locking, and weight and balance

**Goal:** torque, lock and stripe every structural fastener with a signed sheet, then weigh the aircraft and put its center of gravity on the center of the motors.

**Mission requirements served:** MR-8 (takeoff weight 2.0 kg or less), MR-2 (a loose motor or arm shakes the camera and blurs 3 cm detail), MR-7 (an off-center aircraft makes two motors work harder and shortens the flight).

**You need**

- The aircraft, props off, both batteries (not connected)
- Hex keys or drivers, an M3 nut driver or small pliers, medium strength thread locker, torque stripe paint or paint marker
- The lever arm kit: thrust stand load cell with its Pico readout, a hex key, tape, ruler. PARTS.md buys no torque driver. If you already own one, bring it
- A spare M3 screw, flange locknut and a scrap of plate close to the frame plate thickness (an offcut or a failed Module 3 coupon)
- Digital scale, dowel about 300 mm long, string, masking tape, ruler in millimeters
- Templates: [torque-signoff.md](templates/torque-signoff.md), [weight-and-balance.md](templates/weight-and-balance.md)

> **Safety check.** Do the power check in [SAFETY.md](../SAFETY.md) before connecting a battery. Props off.

No battery is connected in this lesson. The battery rides on the aircraft for weighing with its connector capped.

## 1. On the job (3 min)

A mechanic finishes a propeller installation and paints a stripe across each nut. On the next inspection one stripe is broken: the two halves no longer line up. Nobody has to guess whether that nut moved. A field team launching a survey drone has the same question about four motors and sixteen arm screws, and thirty seconds to answer it.

## 2. Concept (12 min)

**Clamp load.** A screw holds parts by being stretched. Tightening stretches it slightly, like a stiff spring, and the spring squeezes the parts together. That squeeze is the clamp load. Its friction stops the parts sliding. Parts that slide under vibration work the screw loose.

**Torque** is turning effort: force times distance from the center, in newton meters (N m). We control torque because we cannot see clamp load. Most of the torque you apply is used up by friction under the head and in the threads, and only the rest stretches the screw. So the same torque gives a different clamp load on dry threads, oily threads and threads wet with thread locker. A torque value means little without its thread condition.

**Too little or too much.** Too little: the joint slides and loosens. Too much: threads strip in the soft aluminum motor base, the screw yields, or the carbon plate is crushed under the head. Carbon plate gives no dent as a warning. It cracks between layers.

**Locking.** Three common ways to stop a fastener backing off:

- **Thread locker**: a liquid that hardens in the threads where air is shut out. Medium strength (blue) can be undone with hand tools. Use it on metal screws into metal threads, such as motor screws. Keep it off plastic: the data sheet for a common grade warns it can crack thermoplastics.
- **Nylon insert lock nut**: a nut with a plastic ring that grips the threads. The frame's arm screws use flange lock nuts. No thread locker. The screw end must show past the nylon ring.
- **Plain nut or screw with nothing**: relies on clamp load alone.

**Witness mark** (torque stripe): a line of paint across the fastener and the part, applied after final torque. If the fastener turns, the line breaks. It locks nothing. It makes movement visible.

**Weight and balance.** The center of gravity (CG) is the point where the aircraft balances. On a quadcopter it should sit at the center of the four motors. If it sits forward, the front motors run harder all flight and have less margin left for control.

**The number problem.** No torque value from the frame maker was found for this kit (see TO-VERIFY.md). So this lesson gives you no number. It gives you a way to measure a reference torque on your own hardware and repeat it.

![Clamp load](diagrams/l2-clamp-load.svg)

**Picture it.** Put a rubber band around a deck of cards. The stretched band is the screw, the squeeze it puts on the deck is the clamp load, and the friction between the cards is what stops the parts sliding. Wrap the band round twice so it stretches further and the cards grip harder, while a slack band lets them slip, like a joint with too little torque. You can see a rubber band stretch, but you cannot see a screw stretch, so you measure the turning effort and accept that thread friction takes most of it. Where the picture breaks: a band stretches a long way and springs back, while a steel screw stretches too little to see, and overdoing it strips the aluminum thread or cracks the carbon plate with no warning.

## 3. Bench demo (20 min)

**Stage 1: make a torque gauge and read a stripe (10 min).**

![Reading a torque stripe](diagrams/l2-demo-1-torque-stripe.svg)

1. Put the spare M3 screw through the scrap plate with the flange locknut. Clamp the plate to the bench.
2. Tape the hex key's long arm to a ruler. Hook the load cell at a mark exactly 100 mm from the screw axis. Pull at a right angle to the key, slowly.
3. Torque in N m = force in newtons x 0.100 m. Your readout is probably in grams: newtons = grams x 0.0098. Example: 400 g at 100 mm is 3.9 N x 0.1 m = 0.39 N m.
4. Tighten until the head seats (snug). Note the reading. Paint a stripe across head and plate.
5. Tighten one eighth of a turn more. Look at the stripe. This is what "it moved" looks like.
6. Now keep tightening this spare joint in steps of 100 g, checking the plate under the head and nut after each step. Stop at the first crush mark, cracking sound or thread slip. Record that **damage torque**. The course rule: never use more than half of it on the aircraft. This rule is a course choice, not a published limit.

**Stage 2: measure the reference torque on the aircraft (10 min).**

![Tightening order](diagrams/l2-demo-2-tightening-order.svg)

The ARF kit's motors arrive installed. The factory's tightness is the best evidence you have of what the maker intends.

1. On one motor, set up the same 100 mm arm on one screw. Pull slowly in the **tightening** direction and watch the screw head against a pencil mark. Record the force at the first movement. This is a first-movement check.
2. Repeat on two more screws on other motors. Use the **lowest** of the three as your motor screw reference torque. Do not go above half the damage torque.
3. Do the same on three arm clamp screws (hold the nut with the nut driver). Lowest of three is your arm screw reference.
4. Write both references on the torque sign-off sheet with the condition: "as received, thread locker present yes or no".
5. Optional, only if you already own a torque driver: set it to the reference and check it against the lever on the spare joint. If they disagree by more than about 10%, trust neither until you find out why.

## 4. Build task (35 min)

**Part A: torque and stripe (20 min).**

1. Copy [templates/torque-signoff.md](templates/torque-signoff.md) to `build-record/inspections/YYYY-MM-DD-torque-signoff.md`. List every structural fastener group: motor screws (4 per motor), arm clamp screws and locknuts (16), landing gear screws, payload pod and rail screws, battery plate screws, GPS mast screws.
2. Motor screws: work one motor at a time in the cross pattern. If a screw has to come out, check its length against the hole depth before it goes back (a screw that is too long touches the motor windings), add one small drop of thread locker, and tighten in two passes to the reference.
3. Arm clamp screws: opposite corners first, two passes to the reference. Confirm each screw end shows past the nylon ring. Try to twist each arm in the plates by hand. It must not move.
4. Remaining groups: snug plus the same feel, checked with the lever on one screw per group. Plastic parts get no thread locker.
5. Stripe each fastener only after its final torque. Initial the sheet per group.
6. Prop check: fit one propeller, confirm it locks fully by its marking (or that its nut is tight, if your props use nuts), then remove it.

**Part B: weight and balance (15 min).**

![Center of gravity and motor center](diagrams/l2-cg-balance.svg)

1. Copy [templates/weight-and-balance.md](templates/weight-and-balance.md) into `build-record/inspections/`.
2. Put the aircraft in flight configuration: battery strapped in, pod, camera, Remote ID module, props on for the weighing only. Weigh it. Weigh the battery alone.
3. Tape string between opposite motor shafts, both diagonals. Mark the crossing on a piece of tape on the top plate. That is the motor center.
4. Balance the aircraft on the dowel lying left to right under the bottom plate. Mark the balance line on tape. Turn the dowel front to back, balance again, mark.
5. Measure from the motor center to each line in millimeters.
6. Predict the fix before you make it: battery shift needed = CG error x (total mass / battery mass). Slide the battery, re-balance, re-measure.
7. Mark the final battery position on the battery plate with a paint line. That line is now part of the configuration. Add it to the pod or frame drawing as a new revision.

**Definition of done**

- Every structural fastener is on the sign-off sheet, initialed, and has an intact stripe. No arm twists by hand.
- Takeoff weight is 2.0 kg or less (MR-8), written to the gram.
- CG is within 5 mm of the motor center front to back and left to right, with the battery at its painted mark. (5 mm is a course target, not a published limit.)

## 5. Predict and explain (10 min)

Write these down before measuring:

1. Takeoff weight in grams, from your Module 3 weight budget.
2. Which way the CG is off, and by how many millimeters.
3. How far the battery must move to correct a 10 mm CG error, using your two masses.

Measure, then compare. Explain aloud to the tutor prompt in [tutor/lesson-2.md](tutor/lesson-2.md) why torque is not the same as clamp load, and why the stripe goes on last.

## 6. Industry note (5 min)

Aircraft maintenance manuals give a torque value and a thread condition for each fastener, and FAA AC 43.13-1B chapter 7 gives general torque guidance and standard values for use when the maker gives none. Shops use calibrated torque wrenches with recorded calibration dates, apply torque in a set order, and mark torqued fasteners with inspection lacquer. A second person often verifies critical joints. The record usually shows that a fastener was torqued and by whom. It does not usually show the value actually reached.

**One way it could be better:** torque tools that record the applied value and time for each fastener and attach it to the build record. Automotive assembly lines have done this for years. Your lever and load cell did it today: you have a number for each reference, not only a signature.

## 7. Log entry (5 min)

- BUILD_LOG.md: one line (which fastener was furthest from the reference, or how far the CG was off, and the fix) and one photo.
- PROGRESS.md: the row for Module 5 Lesson 2, with takeoff weight in grams and the final CG offsets in millimeters.

Finish any unsigned fastener groups before you plant defects for Build Session A.

### Sources

- [PX4 build guide for the Holybro X500 V2 with Pixhawk 6C](https://docs.px4.io/main/en/frames_multicopter/holybro_x500v2_pixhawk6c.html). Read in the PX4 documentation source on GitHub. Lists the fasteners (M3 x 38 socket cap screws with M3 flange locknuts for the arms) and gives no torque value. Written for PX4 firmware, used here only for the frame hardware.
- [Holybro X500 V2 documentation](https://docs.holybro.com/drone-development-kit/px4-development-kit-x500v2). Opened 2026-12-06: the overview, build guide, propeller retainer and download pages. None gives a torque value or a thread locker instruction. The build guide page is a set of videos, which were not watched. See [TO-VERIFY.md](TO-VERIFY.md) items 1 to 3.
- [FAA AC 43.13-1B, chapter 7, Aircraft Hardware, Control Cables, and Turnbuckles](https://www.faa.gov/sites/faa.gov/files/2023-08/AC_43.13-1B_Ch7.pdf). Opened 2026-12-06. Paragraph 7-40 is "Torques" and table 7-1 gives recommended torque values in inch-pounds. It also says a bolt or stud should show at least one thread past a self-locking nut. Its torque table is for aircraft steel bolts and nuts and does not apply to M3 screws in carbon plate or aluminum motor bases.
- [Henkel Loctite 243 technical data sheet](https://datasheets.tdx.henkel.com/LOCTITE-243-SG-en_GL.pdf). Caution on plastics known from a search snippet. See TO-VERIFY.md item 8.
- [ArduPilot Copter: Connect ESCs and Motors](https://ardupilot.org/copter/docs/connect-escs-and-motors.html). Motor numbering and rotation for Quad X.
