# Space 2: Model rockets as engineering

Two weeks of bench work. Six sessions of 90 minutes, plus glue drying time and two launch days. Take it after [Space 1: physics and orbits](../space-1-physics-orbits/README.md), which gives you force, momentum, impulse and the rocket equation. The first two lessons need no launch at all.

**The gap this module closes:** you can buy a model rocket kit, build it and fly it. You cannot yet say why it flies straight, how high it will go, which motor and delay it needs, or how to design one of your own. This module takes you from following a kit's instructions to **designing, predicting, building and flying a rocket of your own design**, and explaining its flight with physics: thrust, impulse, drag, stability and recovery.

## Outcome

At the end you can:

- Read a motor code character by character, read a published thrust curve, and compute total impulse, burn time and specific impulse from it.
- Find a rocket's center of gravity by measurement and its center of pressure by calculation, and state its stability margin in calibers.
- Write a flight simulator that predicts burnout speed, peak altitude and the right ejection delay, and say what it leaves out.
- Measure a flight's altitude, compare it with the prediction, and fit a drag coefficient to the measurement.
- Turn requirements into a design: body, nose, fins, motor, parachute, with a mass budget and a design sheet where every check passes.
- Build that design from standard parts, qualify it with ground tests, fly it, and write a one page flight report.
- Review somebody else's design and find the fault that would have lost the rocket.

## What gets built

- **A beginner kit**, built to its instructions, weighed, balanced and flown. It is your test article: a rocket somebody else designed, which you measure.
- **A stability calculator and a flight simulator** in Python, written by you, with tests.
- **A fitted drag coefficient** for the kit, from your own measured flights.
- **A rocket of your own design** that carries an altimeter, with a design sheet, a build record and a flight card for every flight.
- **A one page flight report**: predicted against measured altitude, and what the simulator got wrong and why.

## Safety rules for the whole module

These are limits, not advice. They apply to every session, to the tutor prompts and to anything you add yourself.

1. **Motors.** Only commercially made, certified model rocket motors, used exactly as the maker's instructions say. You never make, mix, open, alter or refill a motor. You never use more than one motor at a time unless a kit's own instructions say so, and nothing in this module does. This module says nothing about propellant chemistry beyond one paragraph in Lesson 1, on purpose.
2. **Low power only.** Everything here is a model rocket: FAA Class 1 (limits below), motors of class A to C. High power rocketry exists. It needs certification through a national rocketry organization and FAA authorization. It is not taught here.
3. **The NAR Model Rocket Safety Code** governs every flight. The summary is below. Read the code itself before your first flight.
4. **Launch equipment** is a commercial launch pad and a commercial electrical launch controller, or the club's own range equipment. Nothing home made carries current to a motor.
5. **Nothing is ignited on the ground for a test.** No motor, no ejection charge, no starter. Every ground check in this module is done by hand, scale, ruler, string or stopwatch.
6. **Where you fly.** Every flight in this module is at a launch run by a local rocketry club that already has the site and the permissions. See "Law and where to fly" below.
7. **Payload.** The only payload is a small altimeter. Nothing alive, nothing hazardous, nothing flammable, and no camera aimed at people.
8. **Storage.** Motors stay in their package, in a cool dry place away from heat and flame, until the day they fly.

Every lesson starts with a safety check line that says whether a motor is handled in that session.

### The NAR Model Rocket Safety Code, summarized

The National Association of Rocketry (NAR) publishes the code. **nar.org could not be opened from the network this module was written on.** The text below was read on 2026-12-08 in a reprint of the code marked "Revision of August 2012" (source in [TO-VERIFY.md](TO-VERIFY.md)). **Before your first flight, open [nar.org](https://www.nar.org/safety-information/model-rocket-safety-code/) and read the current code yourself.** If it differs from this summary, the code is right.

| # | Rule | What it says, in short |
| --- | --- | --- |
| 1 | Materials | Only lightweight, non-metal parts for the nose, body and fins |
| 2 | Motors | Only certified, commercially made motors. No tampering, no use other than the maker recommends |
| 3 | Ignition system | Electrical launch system and electrical starters. A safety interlock in series with a launch switch that returns to off when released |
| 4 | Misfires | Remove the interlock or disconnect the battery, then **wait 60 seconds** after the last attempt before anyone approaches |
| 5 | Launch safety | A countdown. Everyone at least **15 feet (4.6 m)** away for D motors or smaller, 30 feet (9.1 m) for larger. An untested rocket whose stability is uncertain is checked before flight and flown only after warning and clearing spectators |
| 6 | Launcher | A rod, tower or rail within **30 degrees of vertical**, with a blast deflector. The rod end above eye level, or capped when not in use |
| 7 | Size | No more than **1,500 g (53 oz)** at liftoff, **125 g (4.4 oz)** of propellant, 320 N s of total impulse |
| 8 | Flight safety | Not at targets, not into clouds, not near airplanes. No flammable or explosive payload |
| 9 | Launch site | Outdoors, in an open area at least as large as the table below, wind **no more than 20 miles per hour (32 km/h, 8.9 m/s)**, no dry grass near the pad, no risk of grass fire |
| 10 | Recovery system | A streamer or parachute so the rocket returns safely and can fly again. Only flame-resistant or fireproof recovery wadding |
| 11 | Recovery safety | No attempt to recover a rocket from power lines, tall trees or other dangerous places |

Launch site dimensions from the same reprint, for the motors in this module:

| Installed total impulse | Motor type | Minimum site dimension |
| --- | --- | --- |
| 1.26 to 2.50 N s | A | 100 ft (30 m) |
| 2.51 to 5.00 N s | B | 200 ft (61 m) |
| 5.01 to 10.00 N s | C | 400 ft (122 m) |

### Launch day check

Say each line aloud at the field, before a motor goes into a rocket.

1. This is a club launch. I checked the club's own page for today's date, place and rules, and I have checked in.
2. I have read the NAR Model Rocket Safety Code at its source. The club's range safety officer decides what flies. If they say no, the answer is no.
3. The rocket passed its ground checks, and nothing has changed since: same mass, same balance point.
4. The motor is one the rocket's instructions or design sheet allows. It is undamaged. Its code is written on the flight card.
5. Liftoff mass is under the maker's maximum liftoff weight for this motor.
6. Flame-resistant wadding is in. The parachute is packed loosely and slides freely. The nose cone holds the rocket's weight and comes off with one shake.
7. The predicted altitude is on the flight card, **written before the flight**.
8. Wind is inside the limit I set on the design sheet and inside the code's limit.
9. I know what I will do after a misfire: disconnect, wait 60 seconds.
10. I will not climb, wade or reach near wires for a rocket.

## Law and where to fly

**Federal.** The FAA rule for amateur rockets is 14 CFR Part 101, Subpart C. It was read through the eCFR API on 2026-12-08 (text current as of 2026-11-23). Section 101.22(a) defines a **Class 1 model rocket** as an amateur rocket that:

1. uses no more than **125 grams (4.4 ounces) of propellant**,
2. uses a **slow-burning propellant**,
3. is made of **paper, wood, or breakable plastic**,
4. contains **no substantial metal parts**, and
5. weighs no more than **1,500 grams (53 ounces), including the propellant**.

Section 101.23 applies to every amateur rocket, Class 1 included: it must fly a suborbital path, be unmanned, and **not create a hazard to persons, property or other aircraft**. Section 101.27 requires notice to air traffic control for every rocket **other than** a Class 1 model rocket, and section 101.25 sets further limits for Class 2 (high power) and Class 3. So a rocket inside the five limits above needs no FAA notice, and a rocket outside any one of them is a different legal object. Your design sheet checks the two mass limits for you. The other three are yours to keep.

**Massachusetts.** The state has its own rules. What could be supported on 2026-12-08, all from search summaries only because the state's sites could not be opened:

- Massachusetts General Laws chapter 148, section 9A directs the state Board of Fire Prevention Regulations to make rules for model rocket engines and for launching model rockets.
- The old stand-alone rule, 527 CMR 16.00 (Model Rockets), is listed as repealed. Model rocketry now sits in **Chapter 65 of 527 CMR 1.00, the Massachusetts Comprehensive Fire Safety Code**.
- Permit tables for that code list a permit from the head of the local fire department for storing more than 50 lb (23 kg) of model rocket motors at a residence, and for storing high power motors. You will store a few hundred grams.
- At least one Massachusetts town lists its own "model rocket firing" permit.

**The course could not read the text of Chapter 65 and does not know whether your town requires a permit to launch.** Do not treat this module as legal advice. The step that covers it: fly only at club launches during this module, and if you ever want to fly anywhere else, get the landowner's permission and **call your town's fire department on its business line first**.

**The simplest lawful path: a club launch.** The Central Massachusetts Spacemodeling Society (CMASS) is NAR section 464. Search summaries of its site and of NAR's section listing, read on 2026-12-08, say that it launches at least monthly from spring through fall at fields in Massachusetts, that launches are almost always open to the public as spectators and flyers, and that most launches charge a fee toward the field. A club launch gives you a site that is large enough, permission that is already arranged, range equipment, and experienced people who will look at your rocket before it flies.

**Before you go, open [cmass.org](https://www.cmass.org) yourself** and read: the date and place of the next launch, the fee, what a first-time flyer must bring, and any limits on motors. The course could not open the club's site. Launch schedules change with weather and field conditions.

**Winter.** This module was written in December. If no launch is scheduled, do Lessons 1 and 2 and the bench parts of both build sessions now, and mark the flight parts "waiting on launch date". Every prediction is still written before the flight, whenever the flight is.

## Session order

| Session | File | What you do |
| --- | --- | --- |
| 1 | [Lesson 1: How a model rocket flies](lesson-1-how-rockets-fly.md) | Phases of flight, the forces, the motor code read character by character, thrust curves, impulse as the area under the curve. Build the kit, weigh it, find its center of gravity, read real thrust curve data |
| 2 | [Lesson 2: Stability](lesson-2-stability.md) | Center of gravity against center of pressure, the one caliber rule, the cardboard cutout method and its limits, the Barrowman equations term by term. Compute your kit's center of pressure in code with tests, then swing test it |
| 3 | [Build Session A](build-session-a.md) | Write a flight simulator with small time steps. Predict the kit's flights, choose the delay, fly it at a club launch, measure altitude, **fit the drag coefficient** |
| 4 | [Lesson 3: Design your own](lesson-3-design-your-own.md) | Requirements first. Parachute sizing from a drop test. Mass budget. A design sheet where every check passes, compared with OpenRocket |
| 5 | [Lesson 4: Build and qualify it](lesson-4-build-and-qualify.md) | Scratch build from standard parts, fin alignment, motor retention, and seven ground tests. A build record and a flight card |
| 6 | [Build Session B](build-session-b.md) | **Fault hunt** on five review designs, then the flight of your own design and a one page flight report |

Each lesson has a tutor prompt in [tutor/](tutor/). Paste it into an AI assistant for the Predict and explain step. The Lesson 2 prompt also covers Build Session A, and the Lesson 4 prompt covers Build Session B.

## Requirements for your own design

Lessons 3 and 4 and Build Session B refer to these by ID.

| ID | Requirement | Where it comes from |
| --- | --- | --- |
| SR-1 | A Class 1 model rocket: 1,500 g or less at liftoff, 125 g or less of propellant, paper, wood or breakable plastic, no substantial metal parts | 14 CFR 101.22(a) |
| SR-2 | One certified commercial motor of class A, B or C, used to its instructions. Liftoff mass at or under the maker's maximum liftoff weight for that motor | Safety code rule 2, the maker's engine chart |
| SR-3 | Stability margin of **1.0 caliber or more** with the heaviest motor loaded, and no more than 2.5 | The one caliber rule of thumb (Lesson 2) |
| SR-4 | Speed leaving the launch rod at least **3 times the wind limit** you set. The course suggests a wind limit of 4 m/s, so 12 m/s | This course's own conservative choice (Lesson 3) |
| SR-5 | The ejection charge fires within about 1 second of the peak: **speed at ejection 10 m/s or less** | This course's own choice (Build Session A) |
| SR-6 | Descent rate **5.5 m/s or less**, and drift at the wind limit no more than half the field's shortest side | This course's own choice (Lesson 3) |
| SR-7 | Payload: one altimeter. Nothing alive, hazardous or flammable. No camera aimed at people | Safety code rule 8, module safety rule 7 |
| SR-8 | A target peak altitude that you choose and state before you design. Predicted altitude within 10% of the target | Lesson 3 |
| SR-9 | Every flight has a flight card with the prediction written before the flight | Lesson 4 |

SR-4, SR-5 and SR-6 are numbers this course chose and explains. They are not from a standard. A club's range safety officer may ask for more.

## You need

Parts are in [parts.md](parts.md): **a beginner launch set, three packs of motors, an altimeter, tubes, nose cones, balsa and a small scale, about $213 in total, every price an estimate.**

Also:

- A laptop with Python 3.9 or newer and `pytest`.
- A ruler of 300 mm or longer, a tape measure, a pencil, scissors, stiff cardboard, string, masking tape, a stopwatch (a phone).
- A place to drop a parachute 3 m or more with nobody below: a stair landing or a balcony over your own ground.
- A door frame.

## Code in this module

| Folder | What | Tests |
| --- | --- | --- |
| [code/rocketlab/](code/README.md) | Motor codes and thrust curves, center of gravity and Barrowman center of pressure, the flight simulator, drag fit, parachute sizing, angle tracking, the design sheet and its checks | `python3 -m pytest -q` in `code/`: 76 pass, 7 skipped (the 7 are your exercises) |
| [code/exercises/](code/README.md) | **Your code.** Four stubs: impulse, Barrowman, the simulator, descent rate | `LEARNER=1 python3 -m pytest -q tests/test_learner_exercises.py` |
| [code/tools/](code/README.md) | Command line tools for each session | Covered by the same run |
| [code/data/motors/](code/data/motors/SOURCE.md) | Published thrust curves for the Estes A8, B6 and C6 | Checked by the tests |

Standard library Python only. **None of it has been compared with a real flight.** [code/README.md](code/README.md) says what was and was not tested.

## How this module is graded

No scores. The module is done when all of these are in `build-record/`, each with its evidence:

1. **Kit measured.** `build-record/test-cards/s2-kit-data.md`: mass to 0.1 g, balance point with no motor and with the heaviest motor, each motor's weighed mass, class, total impulse from the file, and the maker's maximum liftoff weight.
2. **Stability shown.** `build-record/test-cards/s2-kit-stability.md`: your Barrowman center of pressure, the cutout center of pressure, the margin in calibers (1.0 or more), and a swing test result of 3 of 3.
3. **Simulator proven.** Your own `fly` function passes its tests: within 1% of the reference on four cases.
4. **Flights measured.** Two or more kit flights, each with a prediction written first, and a fitted drag coefficient with its range.
5. **Design sheet.** `build-record/drawings/s2-own-design.md`: zero failed checks, predicted altitude within 10% of your target, and the comparison with OpenRocket.
6. **Qualified.** `build-record/inspections/s2-ground-tests.md`: G1 to G7 passed, as-built mass within 5% of the design sheet or the sheet re-run with the as-built numbers.
7. **Faults found.** `build-record/test-cards/s2-design-review.md`: five slips, written before the key was opened.
8. **Flight report.** `build-record/test-cards/s2-flight-report.md`: one page, predicted against measured, and what the simulator got wrong and why.

Items 4 and 8 may read "waiting on launch date". Nothing else may.

## Why this matters for the work you want

**The same physics, at any size.** A 60 g rocket and an orbital launcher are both described by thrust, total impulse, specific impulse, mass ratio, drag, stability margin and recovery loads. In Lesson 1 you compute a specific impulse of about 83 s from a published curve. In Build Session A you see the rocket equation from Space 1 give a speed that the real flight cannot reach, and you can say where the difference went: gravity and drag. Solid and liquid engines at full scale differ in hardware and in the size of the numbers, not in which equations apply. That is the level at which this module connects to them, and it claims no more.

**A&P study.** The FAA's Aviation Mechanic Airman Certification Standards (FAA-S-ACS-1, read on faa.gov on 2026-12-08) list what a mechanic applicant must know and do. Four of its General subjects overlap with what you do here:

- **Subject C, Weight and Balance:** arm, moment, center of gravity, ballast placement, "calculate the change needed to correct an out of balance condition", and "create a maintenance record for a weight and balance change". Lessons 1, 2 and 4 are the same arithmetic on a smaller airframe.
- **Subject J, Physics for Aviation:** work, power, force and motion, Newton's laws, theory of flight, and "calculate force, area, or pressure in a specific application". The simulator is those ideas in running code.
- **Subject I, Regulations, Maintenance Forms, Records, and Publications.** The build record and flight cards are practice at the habit, not at the forms.
- Under Airframe, **Subject B, Non-Metallic Structures**, includes wood structures and the effect of moisture on wood. Balsa fins and glue joints are a first, small contact with that.

This module is not A&P training and earns no credit toward the certificate. Check the FAA's page for the current edition of the standards.

**Rocket and satellite jobs.** What transfers is the method: requirements with numbers, a mass budget, a prediction written before the test, a measured result, and an honest account of the difference. Lesson 4's industry note says how that habit is practiced in aerospace shops in general terms. This module makes no claim about any named company.

## Other files

- [parts.md](parts.md): what to buy, with every price marked as an estimate.
- [PHOTOS-NEEDED.md](PHOTOS-NEEDED.md): the photos to take for the build record.
- [TO-VERIFY.md](TO-VERIFY.md): what was read at its source on 2026-12-08 and what is still open, with the lesson step that covers each open item.
- [templates/](templates/): the flight card, the design sheet, the build record and the flight report.
- [quiz-area.json](quiz-area.json): the placement questions for this module, for the course site.
