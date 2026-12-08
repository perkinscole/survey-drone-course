# Module 8, Lesson 2: Sizing a fixed wing

**Goal:** size a hand-launched fixed wing mapping aircraft that carries your Raspberry Pi camera payload: wing area from a stall speed, span and chord from an aspect ratio, and cruise power from a drag polar.

**Serves:** MR-2 (image detail), MR-5 (overlap limits ground speed), MR-7 (flight time and reserve), MR-8 (2.0 kg or less), MR-9 (headway in an 8 m/s wind).

**You need:**

- The paper dart from Lesson 1, ten sheets of the same paper, ten coins of one kind, the 1 g scale
- Masking tape, the 5 m tape measure, a ruler, a phone that records video
- Your payload weight from `build-record/parts/payload-weight.md` and the weight budget from Module 3
- Laptop with this module's [`code/`](code/README.md) folder, and `my_numbers.json` from Lesson 1
- Paper and pencil for a three view sketch

> **Battery handling.** No battery is connected in this lesson.

## 1. On the job (3 min)

A team buys a foam mapping wing and bolts their own camera pod under it. It is 300 g over the maker's weight. It still flies, but the hand launch now needs a sprint and a hard throw, and on the third launch it sinks into the ground in front of the pilot. Nothing was broken on the aircraft before that. The extra weight had raised the stall speed above what an arm can give. A designer finds that with one line of arithmetic before the pod is built.

## 2. Concept (12 min)

![Lift, wing loading and aspect ratio](diagrams/l2-concept-lift-wing-loading.svg)

**The lift equation:**

> lift = 1/2 x air density x speed x speed x wing area x CL

Air density is 1.225 kg per cubic meter at sea level. **CL**, the lift coefficient, is a number that grows as the wing is tilted more steeply to the air (its angle of attack). Double the speed and the same wing at the same angle makes four times the lift.

**Stall.** CL cannot grow forever. At **CL max** the air stops following the top of the wing and lift falls away. The **stall speed** is the speed at which CL max only just carries the weight. Below it the aircraft sinks.

**Wing loading** is weight divided by wing area. Rearranged, the lift equation says:

> stall speed = square root of (2 x wing loading / (air density x CL max))

A 1.2 kg aircraft (11.8 N) with 0.30 square meters of wing and a CL max of 1.0 has a wing loading of 39 N per square meter and stalls at 8.0 m/s. Wing loading alone sets how fast it must fly.

**Aspect ratio** is span divided by chord (the wing's front to back width). A wing loses some lift around its tips, and that loss shows up as **induced drag**. A long narrow wing has less of it.

**The drag polar** adds the two kinds of drag:

> CD = CD0 + CL x CL / (3.14 x e x aspect ratio)

CD0 is the drag of everything the air has to pass: skin, fuselage, camera pod. The second part is induced drag. e is about 0.8. **L/D is CL / CD**, and in a glide it equals the glide ratio.

**Small wings are different.** The **Reynolds number**, speed x chord / 0.0000146, says how the air behaves near the surface. A light aircraft flies at several million. Your design will be near 180,000, and a chuck glider near 20,000. Below about 200,000 the smooth layer of air over the wing tends to separate from the surface, and at the lowest values it does not reattach. Thick sections suffer most, so small aircraft use thin sections with a little curve (camber), and CL max is lower than textbook figures for full size wings. The course uses **CL max 1.0** as a careful starting guess.

**Picture it.** Think of holding your flat hand out of a car window as a passenger. Tilt the front edge up a little and the air pushes your hand up: the tilt is the angle of attack that sets CL, your palm is the wing area, and the road speed is the speed in the lift equation. At twice the speed the same hand at the same tilt is pushed four times as hard, which is the speed x speed term, and a heavier hand on the same palm (more wing loading) needs more speed before the air will carry it. Tilt too far and the push turns from mostly up to mostly backward, which is the hand's version of going past CL max. Where the picture breaks: a flat hand is a poor wing, with far more drag for its lift than any wing section and no sharp stall, so it shows the trends in the equation and none of the numbers.

## 3. Bench demo (20 min)

The paper dart shows the one fact this lesson rests on: wing loading sets speed.

![Timing a paper glider](diagrams/l2-bench-speed-weight.svg)

### Stage 1: wing loading of a sheet of paper (6 min)

1. Weigh ten sheets of the paper together and divide by ten. Weigh ten coins together and divide by ten. A 1 g scale cannot weigh one sheet, but it can weigh ten.
2. Lay the dart flat, top view. It is close to a triangle: wing area = 1/2 x greatest width x length. Measure in meters.
3. Weight in newtons = grams x 0.00981. Wing loading = weight / area.

### Stage 2: measure its speed (7 min)

1. Tape two marks on the floor 3.00 m apart. Stand the phone on its side, square to the path, far enough back to see both marks. Use slow motion if it has it, and note the frames per second.
2. Throw gently from 2 m before mark A so the dart is in a steady glide between the marks.
3. Step through the video and count frames from A to B. Speed = 3.00 x frames per second / frames counted.
4. Three throws. Take the middle speed.
5. Work out the dart's CL from the lift equation: CL = weight / (0.5 x 1.225 x speed x speed x area). Or:

```
cd module-8-aircraft-design/code
python3 -c "from sizing import wing; print(wing.cl_required(WEIGHT_N, SPEED, AREA))"
```

### Stage 3: add weight, predict, measure (7 min)

1. Balance the dart on a finger to find its balance point. Tape one coin flat on top at that point, so the balance does not move.
2. **Predict** (part 5, prediction 1) the new speed before you throw.
3. Three throws through the marks, same as before. Middle speed.
4. Compare with your prediction. Also compare how far it glided from the same release height.

The glide distance should be about the same and the speed higher. The FAA's Glider Flying Handbook says the same of a glider carrying water ballast: the best glide ratio stays the same, but it occurs at a higher speed.

## 4. Build task (35 min)

Size a hand-launched fixed wing that carries the same payload as the quadcopter: the Pi 4, the Camera Module 3 pointing down, the BEC and the pod.

![The sizing chain](diagrams/l2-build-sizing-flow.svg)

**Requirements for this design.** Write them at the top of your sketch before you size anything.

| Requirement | Value | From |
| --- | --- | --- |
| Payload | Your weighed payload and pod | Module 2 and 3 build record |
| Takeoff mass | 2000 g or less | MR-8 |
| Launch | Thrown by hand, so stall speed **8 m/s or less** | Course starting value. See TO-VERIFY.md |
| Cruise speed | 1.3 x stall or more, and above the 8 m/s wind limit | Stall margin, MR-9 |
| Speed over the ground | No more than distance between photos / your capture time | MR-5 |
| Image detail and height | 3 cm per pixel or less, 50 m to 120 m | MR-2, MR-3 |
| Flight time | Ends with 30% of the battery left | MR-7 |

1. Do the prediction in part 5 (predictions 2 and 3) now.
2. Copy the template:

```
cp designs/templates/fixed_wing.json designs/my_fixed_wing.json
```

3. **Mass.** In `mass_items_g`, replace the payload, avionics, harness and battery lines with your weighed values from the Module 3 budget. The airframe, motor and servo lines stay as guesses. Add the lines up and put the sum in `takeoff_mass_g`. The template reuses your 4S 5000 mAh pack. If you would rather design for a smaller pack, change both the battery line and `battery_wh`, and say in your notes that its weight is a guess.
4. **Wing.** Run the sizer with your mass, then try aspect ratios 5, 7 and 9:

```
python3 tools/size_wing.py --mass-g YOUR_MASS --stall 8 --cl-max 1.0 --aspect 7 --cruise 12 --tail-arm 0.65
```

   Read span, chord, Reynolds number and L/D for each. A higher aspect ratio glides better but the chord shrinks, the Reynolds number falls, and a 2 m wing is harder to carry to a marsh. Choose one and say why in one line.
5. **Check one number by hand.** Wing area = weight / (0.5 x 1.225 x 8 x 8 x 1.0). It must match the tool within 2%.
6. **Airfoil.** Write down your cruise Reynolds number. NASA's survey of low Reynolds number airfoils (Carmichael, 1981) puts small radio controlled models between 70,000 and 200,000 and notes that at the upper end sections as thick as 12% work without help. Choose a section 8% to 12% thick with a little camber and a flat or nearly flat underside, which is easy to cut in foam. Keep CL max at 1.0 until you have wind tunnel data for your section at your Reynolds number.
7. **Camera.** Choose the survey height and which way the camera's long side lies. Turned `along` the flight line, the photos are spaced further apart, so the camera keeps up at a higher speed, but the lines must be closer together. Try both:

```
python3 -c "from sizing import survey; print(survey.max_ground_speed_ms(90, CAPTURE_S, long_side='along'), survey.line_spacing_m(90, long_side='along'))"
```

8. **Fill in the sheet.** Wing: span, area, CL max. Tail and center of gravity: the sizer's first-pass values (Lesson 3 revisits them). Speeds: stall and cruise. Mission: height, camera side, capture time, one site of your choice in hectares with its line length, the farthest point from where you would stand, and your sight limit.
9. Run the checker:

```
python3 tools/check_sheet.py designs/my_fixed_wing.json
```

   C8 will fail the first time, because `cruise_w` is still empty or wrong. Work it out by hand from the table the checker prints: power the air takes / 0.5 + electronics watts. Type it in and run again.
10. Read C11. If it warns that a tailwind takes the ground speed past the camera's limit, decide what you would do and write it on the sketch: fly the lines across the wind, fly higher, or set a lower wind limit for this aircraft.
11. Draw a three view sketch (top, side, front) on paper with span, chord, tail arm and the center of gravity marked in millimeters. It goes in `build-record/drawings/`.

### Definition of done

- `python3 tools/check_sheet.py designs/my_fixed_wing.json` shows **PASS on C1 to C5 and C8 to C10**, and no FAIL anywhere. A WARN on C11 has a written answer.
- Your hand value for wing area is **within 2%** of the tool's.
- Stall speed is **8 m/s or less** and cruise is **1.3 x stall or more**.
- The cruise Reynolds number and your aspect ratio choice, with its reason, are on the sketch.
- `LEARNER=1 python3 -m pytest -q tests/test_learner_exercises.py -k lesson_2` passes.

## 5. Predict and explain (10 min)

Write these down before the step that answers them:

1. The paper dart's speed with one coin taped on (before bench demo stage 3).
2. The wing area, in square meters, that your design needs to stall at 8 m/s (before build task step 4).
3. If you keep the wing area and double the aspect ratio, what happens to the stall speed, and what happens to the glide ratio?
4. Battery power in cruise, in watts. Your quadcopter's hover power is the number to compare it with.

Compare each with the result. Then explain the sizing chain aloud, from payload weight to minutes in the air. Use [tutor/lesson-2.md](tutor/lesson-2.md).

## 6. Industry note (5 min)

Conceptual design teams size a wing and a power plant together on one chart, often called a constraint diagram or matching chart: wing loading along the bottom, power per unit of weight up the side, and one line for each requirement (stall, climb, cruise, takeoff). The design point is picked from the region that meets every line. Aircraft design textbooks teach it as the first step after the requirements are written.

One way it could be better: each line on the chart is usually drawn from a single assumed value, such as one CL max. At small scale CL max is the least certain number on the sheet, because it depends on Reynolds number and surface finish. Drawing each line as a band, for example CL max from 0.9 to 1.2, shows at once whether the design point survives a bad guess. You can do the same in one minute: run the sizer again with `--cl-max 0.9` and see how far the stall speed moves.

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): takeoff mass, wing area, span, stall and cruise speed, cruise watts. One photo: your three view sketch.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [FAA Pilot's Handbook of Aeronautical Knowledge, chapter 5](https://www.faa.gov/sites/faa.gov/files/07_phak_ch5_0.pdf) (the lift equation and "doubling of the airspeed will result in four times the lift", stall at a fixed angle of attack, aspect ratio and drag, L/D). Read 2026-12-07.
- [FAA Glider Flying Handbook, chapter 3](https://www.faa.gov/regulations_policies/handbooks_manuals/aviation/glider_handbook/gfh_chapter_3.pdf) (aspect ratio as span over average chord, glide ratio) and [chapter 5](https://www.faa.gov/regulations_policies/handbooks_manuals/aviation/glider_handbook/gfh_chapter_5.pdf) (with ballast "the best glide ratio remains the same, but it occurs at a higher speed"). Read 2026-12-07.
- [Carmichael, Low Reynolds Number Airfoil Survey, Volume 1, NASA CR-165803, 1981](https://ntrs.nasa.gov/citations/19820006186) (Reynolds number bands for model aircraft, the laminar separation bubble, section thickness at 70,000 to 200,000). Read 2026-12-07.
- [Koning, Romander and Johnson, Low Reynolds Number Airfoil Evaluation for the Mars Helicopter Rotor, NASA Ames, 2018](https://ntrs.nasa.gov/citations/20180008702) (at low Reynolds numbers flat and cambered plates can outperform conventional airfoils). Read 2026-12-07.
- [FAA Airplane Flying Handbook, chapter 9](https://www.faa.gov/sites/faa.gov/files/regulations_policies/handbooks_manuals/aviation/airplane_handbook/10_afh_ch9.pdf) (approach at 1.3 x stall speed when the maker gives no figure, the origin of the 1.3 margin used here). Read 2026-12-07.
- [ArduPilot Plane: tips for safe QuadPlane operation](https://ardupilot.org/plane/docs/quadplane-reliability.html) (`AIRSPEED_MIN` should be 25% above stall speed). Read 2026-12-07.
- [MISSION.md](../MISSION.md) and [AIRCRAFT.md](../AIRCRAFT.md) for the requirements and camera numbers.

What was confirmed on 2026-12-07 and what is still open are in [TO-VERIFY.md](TO-VERIFY.md). Still open and used in this lesson: the 8 m/s hand launch value, CL max 1.0, CD0 0.04, e 0.8 and the propulsion efficiency of 0.5 are course starting values, not figures from a source.
