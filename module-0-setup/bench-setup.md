# Bench setup

**Time: 20 minutes in the setup session, then a second pass when the parts arrive.**

You lay out four zones today and measure them. The battery station cannot be finished until the metal battery box, the sand bucket and the charger arrive, so the checklist at the end has a "today" part and a "before the first charge" part.

Nothing is powered in this session.

## The layout

![Plan of the bench with a clean zone, an assembly zone, a soldering zone, and a separate battery station with a clear path to an outside door](diagrams/bench-layout.svg)

| Zone | What happens there | What never happens there |
| --- | --- | --- |
| A. Clean zone | Laptop, drawings, the build record, reading | Soldering, cutting, resin, drinks next to the laptop |
| B. Assembly zone | The aircraft sits here on a work mat. Wiring, fitting, measuring | Charging a battery |
| C. Soldering zone | Soldering iron in its stand on a heat-proof surface, fan, solder, flux | Anything that burns within reach of the iron. Loose parts bags |
| D. Battery station | Charging and storing the lithium packs, in the metal box | Anything else. Nothing is stored on or around it |

Keep the zones in this order so that fumes and hot tools are farthest from the laptop and nearest the window.

## Step 1. Choose and clear the bench (5 min)

1. Pick a table or bench with a clear top of **120 cm x 60 cm or more**. Measure it and write the size in the checklist. The aircraft is about 500 mm motor to motor, and it needs space around it for tools and a meter.
2. The top must be hard and must not hold a static charge easily. Bare wood or a laminate top is fine. A tablecloth, carpet offcut or plastic sheet is not.
3. Mark the three bench zones with masking tape and write A, B and C on the tape.
4. Put a lamp over zone B. You will inspect solder joints and crimps (metal contacts squeezed onto wire) under it, and photograph them for the tutor.
5. Check there is a mains outlet you can reach without a cable crossing the floor path to the door.

## Step 2. Place the battery station (8 min)

The rules come from the lithium battery procedure in [SAFETY.md](../SAFETY.md). Read that section now. This step turns each rule into a place and a measurement.

A lithium polymer (LiPo) pack that is damaged, overcharged or shorted can vent hot gas and burn. The station exists so that if that happens, nothing nearby catches, and you can leave.

1. **Surface that does not burn.** Choose a spot on a concrete floor, or put a ceramic tile or concrete paver of 30 cm x 30 cm or more on the floor. Not on the bench, not on carpet, not on a wooden shelf.
2. **Clear space.** Measure 1 m out from the spot in every direction. Move anything that burns out of that circle: cardboard, curtains, solvent, paper, the parts bins. The 1 m figure is this course's working number, chosen so that it can be measured. SAFETY.md says "away from anything that burns". More is better.
3. **Path to an outside door.** Walk from the station to an outside door. The path must be 80 cm wide or more and have nothing stored on it. You should be able to carry the metal box out without putting it down to move something. Count the steps and time the walk. Write both in the checklist.
4. **Temperature.** Put the thermometer at the station. SAFETY.md asks for storage between about 5 and 25 degrees C. An unheated garage in winter or a room in direct sun can fall outside that. Write today's reading. If the spot can go outside the range, pick another spot now.
5. **Sand bucket position.** Mark where the bucket of dry sand will stand: within one step of the box, not on the path.
6. **Charger position.** Mark where the charger will sit: on the hard floor or the tile beside the box, close enough that the charge lead and the balance lead (the small multi-pin plug that lets the charger read every cell) reach into the box without strain.
7. **Smoke alarm.** Press the test button on the smoke alarm in the room. If the room has none, add one to your order.
8. **You stay.** SAFETY.md says never charge unattended. Decide where you will sit during a charge so that you can see the box. If you cannot see the station from the bench, move one of them.

When the parts arrive, finish the station:

9. Put the metal battery box on the surface. The lid rests on top during a charge. It is not latched, so that gas can escape.
10. Fill the bucket with dry sand and put a scoop in it.
11. Label the two packs A and B with a marker on the wrap. The build record tracks each pack's cycles by that letter.
12. Tape a card to the wall above the station with the limits from [AIRCRAFT.md](../AIRCRAFT.md): 4S, 16.8 V full, 15.2 V storage, 14.0 V land-now, never below 3.30 V per cell, charge at 5.0 A or less.

Module 1 teaches the first charge. Do not charge a pack before that lesson.

## Step 3. Static electricity basics (3 min)

Electrostatic discharge (ESD) is the small spark you feel after walking on carpet. A spark far too small to feel can damage a bare circuit board. On this aircraft the bare boards are the Raspberry Pi, the camera module, and the Pixhawk's open connectors.

Set the bench up so the habit is easy:

1. Keep every board in its anti-static bag (the grey or pink bag it ships in) until the moment you fit it. Mark a spot in zone A for bagged boards.
2. Before you pick up a board, touch a large bare metal object, such as the metal battery box or an unpainted part of the bench frame. This brings you and the bench closer to the same charge.
3. Hold boards by the edges. Do not touch the gold contacts or the camera's ribbon connector.
4. Do not work on boards on carpet, on a plastic sheet or wearing a fleece or wool sweater.
5. No board is plugged in or unplugged while the battery is connected.

An anti-static mat and wrist strap are a cheap improvement. If [PARTS.md](../PARTS.md) includes them, the mat goes in zone B. Industry controls static with a written program. The common reference is ANSI/ESD S20.20 from the ESD Association. You are not building to that standard. You are borrowing its first habit: discharge yourself before you touch a board.

## Step 4. Soldering ventilation basics (4 min)

Solder wire has a core of flux, a chemical that cleans the metal so the solder sticks. When it is heated it gives off smoke. Flux smoke irritates the eyes and lungs, and repeated exposure to smoke from rosin flux (flux made from pine resin, also called colophony) is a known cause of occupational asthma. SAFETY.md says soldering needs moving air.

1. Put zone C at the end of the bench nearest the window.
2. Place a small fan so that it pulls air **across the work and away from your face**, toward the open window. Do not point it at the joint from in front of you. That blows the smoke around your head and cools the joint.
3. Sit down in your soldering position. Hold a strip of tissue where the joint will be. With the fan on, the tissue must lean away from your face. That is the check.
4. A benchtop fume extractor (a fan with a carbon filter) is the usual upgrade. It still needs the window open.
5. Put a heat-proof surface under the iron's stand: a ceramic tile or a silicone mat.
6. Safety glasses live in zone C. Solder can spit.
7. No food or drink in zone C. Wash your hands after soldering.

## Checklist

Copy this into `build-record/inspections/bench-inspection.md` and fill in the measured values. A line is done only when its number or observation is written in.

**Today**

- [ ] Bench top is clear and measures ______ cm x ______ cm (done: 120 x 60 or more).
- [ ] Zones A, B and C are marked with labeled tape. Photo taken.
- [ ] Lamp over zone B is on, and small print on a part label can be read under it at arm's length.
- [ ] Battery station surface is ____________ (done: concrete, tile or paver, 30 cm x 30 cm or more).
- [ ] Nearest object that burns is ______ cm from the station (done: 100 cm or more, measured in every direction).
- [ ] Path from station to outside door: narrowest point ______ cm (done: 80 or more), ______ steps, ______ seconds, nothing moved on the way.
- [ ] Temperature at the station today: ______ degrees C (done: between 5 and 25, and you have a reason to expect it stays there).
- [ ] Sand bucket and charger positions are marked on the floor with tape.
- [ ] Smoke alarm test button pressed and the alarm sounded. Date: ______
- [ ] From your seat, you can see the battery station. Yes or no: ______
- [ ] Fan test in zone C: tissue leans away from your face. Yes or no: ______
- [ ] Heat-proof surface is under the place for the iron stand.
- [ ] A spot in zone A is marked for bagged boards.

**Before the first charge (after parts arrive, checked again at the start of Module 1)**

- [ ] Metal battery box is on the station surface, lid resting and not latched.
- [ ] Bucket holds dry sand to within 5 cm of the rim, with a scoop.
- [ ] Packs are labeled A and B.
- [ ] Limits card is on the wall above the station, and its numbers match AIRCRAFT.md.
- [ ] Charger leads reach into the box without pulling.
- [ ] Cell checker is at the station.
- [ ] Each new pack inspected on arrival: not swollen, not dented, wrap intact. Pack voltage A: ______ V, B: ______ V, written in `build-record/parts/`.
- [ ] Safety glasses are in zone C.
- [ ] Battery recycling drop-off found for retired packs. Name and distance: ______________

### Sources

- Lithium battery procedure and fire kit: [SAFETY.md](../SAFETY.md), which governs this course.
- Battery limits: [AIRCRAFT.md](../AIRCRAFT.md).
- ESD Association, ANSI/ESD S20.20 (the industry standard for static control programs): https://www.esda.org/
- The statements on flux smoke and on bench distances were not checked against a linked source in this writing session. See [TO-VERIFY.md](TO-VERIFY.md).
