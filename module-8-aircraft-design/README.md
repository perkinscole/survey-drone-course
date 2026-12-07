# Module 8: Aircraft design

Weeks 17 to 18. Six sessions of 90 minutes.

**The gap this module closes:** you have built one aircraft from a kit that someone else designed. This module teaches the step before the kit: going from a mission requirement to the size, shape and power of an aircraft, and choosing between a multirotor, a fixed wing and a hybrid of the two.

## Outcome

You can take a mission requirement and design an aircraft for it on paper and in code, for three families: multirotor, fixed wing and VTOL (vertical takeoff and landing) hybrid. You can say which family fits which mission and why. Concretely, at the end you can:

- Work out hover power from weight and rotor size, and cruise power from weight, speed and glide ratio, and compare the two with your own measured numbers.
- Size a wing from a stall speed, and say what wing loading, aspect ratio and Reynolds number each do to the result.
- Place the center of gravity ahead of the neutral point by a chosen margin, and size a tail to put the neutral point where you need it.
- Match motors, propellers and a battery to a design from thrust stand data.
- Find the errors in someone else's design sheet by calculation, and review your own against a checklist.

## What gets built

- **A trade study** that re-derives, from your own Module 2 and Module 3 measurements, why the reed survey uses a quadcopter, and the site size at which that stops being the right answer.
- **A design sheet for a hand-launched fixed wing** that carries the same Raspberry Pi camera payload, with its stability worked out in code you wrote and tested.
- **A small balsa chuck glider** (a glider thrown by hand) built to your own sizing numbers, with its glide ratio measured and the effect of moving its center of gravity recorded.
- **A one page design for a quadplane** that would survey a 30 hectare marsh, with a weight budget and a power budget, built around parts you already own.

The two larger designs are **paper designs**. You do not build or fly them in this course. The only thing that leaves your hand in this module is the unpowered glider.

## State at the start

Modules 0 to 6 are done: the quadcopter is built, weighed and measured, and you have flown it. Module 7 is optional and is not needed here. You need these numbers from your build record:

| Number | Where it came from |
| --- | --- |
| Takeoff weight in grams | Module 3 Build Session B, final weigh-in |
| Thrust table for one motor, and grams per watt at hover thrust | Module 3 Lesson 2 thrust stand test card |
| Idle power of the aircraft in watts | Module 3 Lesson 2, the throttle 0 row |
| Loaded payload weight | Module 2 Build Session A, `build-record/parts/payload-weight.md`, plus the pod from Module 3 |
| Longest capture time of one photo | Module 2 Build Session A |
| How far away you could still tell which way the aircraft pointed | Your Module 5 and 6 flights. See "Prepare ahead" |

## Session order

| Session | File | What you do |
| --- | --- | --- |
| 1 | [Lesson 1: Choosing the family from the mission](lesson-1-choosing-the-family.md) | Hover power against cruise power, disc loading and wing loading, the range idea for battery aircraft. Trade study from your own numbers |
| 2 | [Lesson 2: Sizing a fixed wing](lesson-2-fixed-wing-sizing.md) | Lift equation, stall speed, aspect ratio, small-scale airfoils, drag polar. Size a hand-launched mapping wing for the Pi camera payload |
| 3 | [Build Session A](build-session-a.md) | Build a balsa chuck glider to your own numbers. Measure its glide ratio and what moving the center of gravity does |
| 4 | [Lesson 3: Stability and control](lesson-3-stability-control.md) | Center of gravity against neutral point, static margin, tail volumes, dihedral, control surfaces, and why a multirotor needs its autopilot. Code and tests for your wing |
| 5 | [Lesson 4: Multirotor and VTOL design](lesson-4-multirotor-vtol.md) | Motor, propeller and battery matching from your thrust table, frame layouts, quadplanes and tailsitters in ArduPilot Plane. One page hybrid design for a 30 hectare marsh |
| 6 | [Build Session B](build-session-b.md) | **Fault hunt** on a design sheet with planted errors, then a design review of your own sheets |

Each lesson has a tutor prompt in [tutor/](tutor/). Paste it into an AI assistant for the Predict and explain step.

## Mission requirements this module serves

The designs here are for missions the quadcopter cannot do, so some requirements are re-derived. The ones that stay fixed are the ones about image quality, safety, wildlife and law.

| ID | How |
| --- | --- |
| MR-2, MR-3 | Every design keeps 3 cm per pixel or better and stays between 50 m and 120 m. Check C10 |
| MR-4 | Lesson 1 finds how many hectares one flight really covers, and Lesson 4 designs for 30 hectares |
| MR-5 | The camera's capture time caps the speed over the ground. Check C11 |
| MR-7 | Every energy budget keeps the 30% reserve. Check C9 |
| MR-8 | The fixed wing and the quadplane are both held to 2.0 kg. Check C14 |
| MR-9 | Cruise speed must beat the 8 m/s wind limit, and the whole flight stays in sight. Checks C11 and C12 |
| MR-10 | Launch and landing ground is a design input: it is the main reason the reed survey uses a quadcopter |
| MR-11 | Nothing in this module flies under Part 107 except aircraft you already fly. See "Safety and law" |

## Prepare ahead

- **Before Lesson 1: your sight limit.** If you did not note it during your flights, measure it on the ground. Stand the quadcopter on a box in an open field, props off, no battery. Walk away along a tape or count paces you have calibrated, and stop when you can no longer tell which way its nose points. Write that distance down. It is an upper bound: in the air, against a bright sky, it is usually less.
- **Before Build Session A:** buy the glider materials in [parts.md](parts.md). If you glue with white or wood glue, cut and glue the glider the evening before, because that glue needs hours to harden. Pick a calm morning, or get permission to use a hall or gym.
- **Before Lesson 4:** type your Module 3 thrust table into `code/my_thrust_table.csv` with the columns `thrust_g,watts` (the `thrust_g` and `motor_W` columns of the Module 3 table).

## You need

From earlier modules: the quadcopter (props off, no battery, for measuring only), one loose kit propeller, the 1 g kitchen scale, the 5 m tape and the 30 m tape, the build record, a laptop with Python 3 and pytest.

From around the house: printer paper, ten coins of one kind, masking tape, a steel ruler, a hobby knife and cutting mat, a pencil, a phone that records video (slow motion helps), a calculator.

To buy: see the next section.

## Parts and cost for this module

Everything new is for the glider in Build Session A. The full list is in [parts.md](parts.md).

| Item | Expected cost |
| --- | --- |
| Balsa sheet, two pieces | $7.00 |
| Balsa or basswood stick | $1.50 |
| Glue | $4.00 |
| Modelling clay | $3.00 |
| Sandpaper | $2.00 |
| **Total** | **$17.50** |

All five prices are **estimates**. No seller's page for these items could be opened on 2026-12-07. Read the shelf price before you buy. The ceiling for the session is $20.

## Code in this module

| Folder | What | Tests |
| --- | --- | --- |
| [code/sizing/](code/README.md) | The sizing library: lift, stall speed, wing loading, drag polar, hover power by momentum theory, endurance and range, tail volumes, neutral point, static margin, survey coverage | `python3 -m pytest -q` in `code/`. 60 pass, 8 learner exercises skipped |
| [code/tools/](code/README.md) | The trade study, the wing sizer, the glide test reducer, the hover matcher, the design sheet checker and the fault planter | Same run |
| [code/learner_exercises.py](code/learner_exercises.py) | Four functions you write | `LEARNER=1 python3 -m pytest -q tests/test_learner_exercises.py` |

Standard library only. Nothing to install beyond pytest. No simulator is downloaded or run in this module.

## Safety and law

- **No battery is connected in this module.** When the quadcopter is on the bench it is there to be measured. Lesson 4 fits one propeller by hand for an alignment measurement, with the battery out of the aircraft and in its box.
- **The glider** is unpowered, has no radio and no electronics, weighs a few tens of grams and is thrown by hand over grass. The course treats it as a toy and not as a flight under Part 107, so the SAFETY.md flight check does not apply to it. No FAA page was found that names hand-thrown toy gliders either way. What was read, and a free step that removes the doubt, are in Build Session A and in [TO-VERIFY.md](TO-VERIFY.md).
- **Throwing rules,** which do apply: nobody in front of you, no road, water or parked car within 30 m downwind, not at the marsh (MR-10 keeps you out of it), safety glasses for anyone standing down range, and a fresh blade with a steel ruler for all cutting.
- **The quadplane and the fixed wing are not built.** If you ever build one, every rule in SAFETY.md and MISSION.md applies to it from its first hover, and every flight behavior runs in the simulator first.

## How this module is graded

No scores. The module is done when all of these are in `build-record/`, each with its evidence:

1. **Hover check.** Your quadcopter's disc loading, ideal hover power and hover efficiency, with the efficiency between 0.20 and 0.80. `build-record/test-cards/m8-hover-check.md`.
2. **Trade study.** A one page study with the flights-needed table from your own numbers, a decision for the 3 hectare reed site, and the site size in hectares at which the decision changes. `build-record/mission/m8-trade-study.md`.
3. **Fixed wing sheet.** `code/designs/my_fixed_wing.json` passes `tools/check_sheet.py` with no FAIL, static margin between 10% and 15%, and a dimensioned three view sketch in `build-record/drawings/`.
4. **Glider.** Built within 2 mm of your sheet. Ten or more good throws at the design balance point, a median glide ratio with its range, and a center of gravity sweep of four stations with the last stable station named in millimeters. `build-record/test-cards/m8-glide-test.md`.
5. **Neutral point compared.** The computed neutral point of your glider next to the measured last stable station, with the difference in percent of chord and one sentence on why they differ.
6. **Hybrid sheet.** `code/designs/my_hybrid.json` passes `tools/check_sheet.py` with no FAIL, and the one page printout with weight and power budgets is in `build-record/mission/m8-hybrid-design.md`.
7. **Your code.** `LEARNER=1 python3 -m pytest -q tests/test_learner_exercises.py` reports 8 passed.
8. **Faults found.** Three planted errors found by hand calculation before the checker was run, each written up as cause and symptoms.
9. **Design review.** The checklist in Build Session B filled in for both of your sheets, with every open item given an owner (you) and a date.

## Other files

- [parts.md](parts.md): what to buy, and what you already own.
- [PHOTOS-NEEDED.md](PHOTOS-NEEDED.md): the photos to take for the build record.
- [TO-VERIFY.md](TO-VERIFY.md): what was checked at its source on 2026-12-07 and what is still open.
- [quiz-area.json](quiz-area.json): this module's placement quiz area, for the course website.
