# Space 2, Lesson 3: Design your own

**Goal:** turn a short list of requirements into a complete rocket design on paper: tube, nose, fins, motor, parachute and mass budget, with a predicted stability margin, peak altitude and descent rate, and every check passing.

**Serves:** SR-1 to SR-8. This lesson is where each requirement gets its number.

**You need:**

- The altimeter and its instructions, the 0.1 g scale, ruler
- The kit's parachute, or the parachute from [parts.md](parts.md)
- A test mass you can tie on: coins or washers in a small bag, weighed
- A stair landing or balcony with **3 m or more** of clear drop over ground that is yours to use, a tape measure, a stopwatch
- The scratch-build parts from [parts.md](parts.md), **unglued**: you weigh and measure them today
- Laptop with this module's [code/](code/README.md) folder. OpenRocket is installed in the build task

> **Safety check.** No motor is handled in this session. The drop test uses a parachute and a bag of coins: check that nobody is below, every drop.

## 1. On the job (3 min)

A small satellite team is told the launch vehicle allows them 12 kilograms. Every subsystem lead wants more than their share. The systems engineer keeps one spreadsheet: every part, its mass, where it sits, and a margin held back for what nobody has thought of yet. When the structure comes in 300 grams heavy, the sheet shows in a minute who pays for it. A rocket you design yourself needs the same sheet, and the discipline of writing the requirements before choosing a single part.

## 2. Concept (12 min)

![Descent: drag equals weight](diagrams/l3-concept-descent-balance.svg)

**Requirements first.** A kit starts from parts. A design starts from what the rocket must do, each item with a number: carry this altimeter, reach this altitude, stay this stable, land this gently, come down inside this field. Then you choose parts to meet them, and check.

**The mass budget** is a table: every part, its mass in grams, and its position from the nose tip. It gives you liftoff mass and, by the Lesson 1 formula, the CG. Hold back **10% for glue and paint**. That is this course's allowance, and Lesson 4 tests it.

**Recovery sizing.** Under a parachute the rocket speeds up until drag equals weight, then falls at a steady **descent rate**. Set the drag equation from Build Session A equal to weight and solve for speed. Read it aloud:

**v = √(2 × m × g / (ρ × Cd × A))**

- **v** is the descent rate, in m/s.
- **m** is everything that comes down, with the burned-out motor, in kg.
- **g** is 9.81 m/s².
- **ρ** is air density, 1.225 kg/m³.
- **Cd** is the parachute's drag coefficient. Start with 0.8. Today's drop test gives you your own.
- **A** is the canopy's flat area, in m²: π × D² / 4 for a round one.

Everything is under a square root. **Double the mass and the rate rises by 1.41, not 2. Double the diameter and the area is four times, so the rate halves.** **Sanity check:** 50 g under a 300 mm canopy: √(2 × 0.050 × 9.81 / (1.225 × 0.8 × 0.0707)) = **3.8 m/s**.

**What a rate means.** Landing at v is like falling from a height of v² / (2g) with no parachute. 3.8 m/s is a fall from 0.72 m. 5.5 m/s is a fall from 1.5 m, and is this course's limit.

**The trade.** A slower descent lands softer but stays up longer, and the wind carries it: **drift = wind speed × height / descent rate**. From 170 m at 3.8 m/s in a 4 m/s wind, that is about 180 m. Your target altitude, your parachute and your field's size are one decision, not three.

**Picture it.** Drop a flat sheet of paper and the same sheet crumpled into a ball. Same weight, so the same **m × g** pulling down. The flat sheet shows the air a large **A** and settles at a slow steady speed. The ball shows a small one and has to fall much faster before the air pushes back as hard as gravity pulls. A parachute is the flat sheet, sized on purpose: you choose **A** to get the **v** you want. Where the picture breaks: a loose sheet slides and flutters, so its drag keeps changing, while a parachute's lines hold its shape and its Cd stays about the same all the way down.

## 3. Bench demo (20 min)

### Measure your parachute's drag coefficient

![Drop test](diagrams/l3-bench-drop-test.svg)

1. Lay the parachute flat. Measure across it. For a hexagon or octagon, measure across the flats and across the corners and take the middle. Write the diameter in mm.
2. Make the test mass: what your design will weigh coming down. If you do not know yet, use 50 g. Weigh it and tie it to the lines where the rocket would hang.
3. Tape-measure the drop height, from the hand that releases to the ground. **3 m or more.**
4. **Predict** (part 5, Prediction 1) with Cd 0.8.
5. Check that nobody is below. Hold the canopy open by its top with the mass hanging and the lines straight. Release without a push. Time from release until the mass touches down.
6. Do **5 drops**. Cross out the fastest and the slowest and average the other three.
7. Fit Cd:

```
cd space-2-model-rockets/code
python3 tools/recovery_report.py --mass-g 50 --diameter-mm 300 --drop-m 4.0 --drop-s 1.5
```

   Use your own four numbers. The mass starts from rest and needs a few tenths of a second to reach steady speed, so height divided by time is slower than the steady rate. The tool steps through the fall in small time steps, as your simulator does, and finds the Cd whose fall takes your measured time. With the numbers shown it prints Cd 0.70 and a steady descent of 3.13 m/s, although 4.0 m / 1.5 s is only 2.67 m/s.

8. Write your Cd down with the three times it came from. If the three times differ by more than 0.2 s, your Cd is uncertain by a quarter or more. Say so.

Then write the sizing functions yourself in `exercises/my_recovery.py`:

```
LEARNER=1 python3 -m pytest -q tests/test_learner_exercises.py -k recovery
```

## 4. Build task (35 min, and probably a second sitting)

![The design loop](diagrams/l3-build-design-loop.svg)

Copy [templates/design-sheet.md](templates/design-sheet.md) to `build-record/drawings/s2-own-design.md` and fill it in as you go.

### Step 1: requirements (5 min)

Write your own numbers for SR-1 to SR-8 from [README.md](README.md). Four are yours to choose:

- **Payload.** Weigh the altimeter and measure its width and length. Read its instructions for how it must be mounted and whether the tube needs a vent hole.
- **Field.** The shortest side of the club's field, in meters, from the club's page or a map.
- **Wind limit.** The course suggests 4 m/s. The safety code's limit of 20 miles per hour (8.9 m/s) is a ceiling, not a target.
- **Target altitude.** Work backward: drift may be half the field's shortest side. At a descent rate of 4.5 m/s and your wind limit, what height gives that drift? **height = drift × rate / wind.** For a 300 m field: 150 × 4.5 / 4 = 169 m. Choose a round number at or under it.

### Step 2: choose the parts (10 min)

These starting points are this course's suggestions. The checks decide, not the suggestions.

1. **Body tube.** Its inside diameter must be at least 2 mm more than the altimeter's widest dimension. Measure the tube you bought. Start with a rocket 10 to 15 diameters long overall.
2. **Nose cone.** A plastic or balsa cone that fits the tube. Note its shape and the length you can see when it is seated.
3. **Fins.** Three, cut from 2.5 mm (3/32 inch) balsa with the wood grain running along the leading edge. Start with root chord 2 diameters, tip chord 1 diameter, span 1.5 diameters, sweep 1 diameter, with the back of the root chord at the back of the tube.
4. **Motor mount.** An 18 mm mount kit: a motor tube, two centering rings, a thrust ring that stops the motor sliding forward, and a hook that stops the ejection charge blowing it out the back. Lesson 4 builds it.
5. **Launch lug**: the small tube that rides on the launch rod, at the loaded CG or just behind it.
6. **Recovery.** A shock cord anchored inside the body, tied to the nose cone, with the parachute on the nose cone end. Size the canopy for 4 to 5 m/s with your measured Cd:

```
python3 tools/recovery_report.py --mass-g YOUR-DESCENT-MASS --want-rate 4.5 --cd YOUR-CD
```

   A streamer comes down faster and drifts less, and suits a very light rocket. There is no tidy formula for one. If you use a streamer, drop test it exactly as above and use the Cd and area that fit.

7. **Motor.** One class A, B or C motor, 18 mm. Start with the B6-4.

### Step 3: the mass budget and the design file (10 min)

1. Weigh every part. For each, write its mass and where its middle will sit, in mm from the nose tip. Add one line, "glue and paint", of 10% of the total, placed at the middle of the body.
2. Copy `code/data/example_rocket.json` to `code/data/my_design.json` and replace every number with yours. Put your fitted Cd from Build Session A in `"cd"` as a starting value, your parachute's Cd in `"recovery"`, your rod length, wind limit and field side. In `"motor"`, set `"weighed_mass_g"` and **`"maker_max_liftoff_g"`** from your Lesson 1 table, and list the delays that motor is sold in.

### Step 4: predict, check, change (10 min, then as long as it takes)

```
python3 tools/design_sheet.py data/my_design.json
```

The tool prints the sheet and then every check that fails. Read the sheet before the checks. Then change **one thing**, write down what and why in the iteration table on your design sheet, and run it again. What usually moves what:

| The check that fails | Change |
| --- | --- |
| `stability`: margin under 1.0 | More fin span first. Then mass in the nose. Both are in Lesson 2 |
| `overstable`: margin over 2.5 | Less span, or a shorter body |
| `slow-off-rod` or `too-heavy-for-motor` | Less mass, or the next motor class up if the altitude target allows |
| `ejection-speed` | The delay closest to "burnout to peak" |
| `descent-fast` | A larger canopy |
| `drift` | A smaller canopy within the descent limit, or a lower target altitude |
| Altitude off target by more than 10% | Motor class first. Then mass. Then diameter |

Stop when the tool prints **`Checks failed: 0`** and the peak altitude is within 10% of your target.

### Step 5: a second opinion from OpenRocket

OpenRocket is a free, open source model rocket simulator, written in Java, for Windows, macOS and Linux. Its repository describes it as a "fully featured model rocket simulator" and lists six-degree-of-freedom flight simulation among its features, with motor data from ThrustCurve.org. On 2026-12-08 its release notes showed 24.12 as the latest stable line and a first beta of 26.11 dated 2026-11-18.

1. Download the **stable** installer from the link in the [OpenRocket repository's README](https://github.com/openrocket/openrocket) and install it.
2. Open one of its built-in example designs first, as its README suggests, to learn where things are.
3. Enter your design: nose cone, body tube, fin set, inner tube as the motor mount, parachute, and a mass component for the altimeter. Pick the same motor.
4. Read OpenRocket's CG, CP and stability margin, and run a simulation for peak altitude.
5. Write both tools' numbers side by side on your design sheet. **If the CP differs by more than 10 mm, or the altitude by more than 15%, find out why and write the reason.** Usual causes: a dimension typed differently, a mass OpenRocket computed from material while you weighed it, and drag: OpenRocket works out a drag coefficient from the shape, and yours is one number from one kit.

### Definition of done

- Your descent rate functions pass their test, and your parachute has a **measured Cd** from 3 timed drops.
- `design_sheet.py` on your design prints **`Checks failed: 0`**.
- Predicted peak altitude is **within 10% of your target**. Margin is **between 1.0 and 2.5 calibers**. Descent rate is **5.5 m/s or less**.
- The design sheet has every requirement with its number, the mass budget, the iteration table, and the OpenRocket comparison with a written reason for any difference over 10 mm or 15%.

## 5. Predict and explain (10 min)

**Prediction 1, before the first drop.** The time for your test mass to fall your drop height under your canopy, with Cd 0.8. Use `recovery_report.py` for the steady rate, divide the height by it, and add what you think the slow start costs.

**Prediction 2, before your first `design_sheet.py` run.** Which check will fail first? Write it down.

After:

1. Was your measured Cd above or below 0.8? What about the canopy or the way you held it could explain it?
2. Which requirement was hardest to meet, and which other requirement did fixing it hurt?
3. Double your design's mass in the file. Which numbers on the sheet change by a lot and which barely move?

Then explain aloud why the target altitude, the parachute size and the field size cannot be chosen separately. Use the tutor prompt in [tutor/lesson-3.md](tutor/lesson-3.md).

## 6. Industry note (5 min)

Spacecraft and launch vehicle programs write requirements with an ID, a number and a stated way of checking each one, and keep mass budgets with a margin that shrinks as the design firms up. NASA's systems engineering handbook describes the general practice. Two independent tools for the same prediction is normal too: when they disagree, the disagreement is a finding to be closed, not an average to be taken.

One way it could be better: a budget that tracks only total mass misses where the mass is. Your sheet tracks position as well, so it shows a stability problem at the moment a part is added. Keeping CG in the budget from day one is cheap, and it is often left until late.

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): target altitude, predicted altitude, margin, descent rate, liftoff mass, and how many times you went round the loop. One photo: the drop test setup with the tape measure visible.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [OpenRocket repository README](https://github.com/openrocket/openrocket) and [release notes](https://github.com/openrocket/openrocket/blob/unstable/ReleaseNotes.md), read on 2026-12-08 (what it is, license badge, features, where the installers are, release 26.11.beta.01 of 2026-11-18 "covers all changes since 24.12")
- [14 CFR 101.22](https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-101/subpart-C/section-101.22) (the two mass limits the design sheet checks)
- NAR Model Rocket Safety Code, revision of August 2012, rules 9 and 10 (wind limit, recovery system and wadding), read in a reprint. Details in [TO-VERIFY.md](TO-VERIFY.md)
- [NASA Systems Engineering Handbook](https://www.nasa.gov/reference/systems-engineering-handbook/) (NASA/SP-2016-6105 Rev 2, named as the general reference for requirements, margins and verification. Its web page loaded on 2026-12-08. Its sections were not read for this module. Module 7 of the aircraft track reads it in detail)

The descent rate equation is the drag equation set equal to weight. The starting proportions for the fins and body, the 0.8 starting Cd, the 10% allowance and the 5.5 m/s limit are this course's choices, not standards. They are listed in [TO-VERIFY.md](TO-VERIFY.md).
