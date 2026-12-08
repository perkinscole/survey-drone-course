# Space 2: Model rockets as engineering

Two weeks of bench work. Six sessions of 90 minutes, plus glue drying time and two launch days. Take it after [Space 1: physics and orbits](../space-1-physics-orbits/README.md), which gives you force, momentum, impulse and the rocket equation. The first two lessons need no launch at all. After the six sessions there is an optional, hard **capstone** of four more sessions: a staged progression, one flown and logged step at a time, to a ten motor, two or three stage rocket of your own design. It takes a flying season, not two weeks.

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

1. **Motors.** Only commercially made, certified model rocket motors, used exactly as the maker's instructions say. You never make, mix, open, alter or refill a motor. **In sessions 1 to 6 you never use more than one motor at a time.** More than one motor, and motors that light other motors, are allowed only in the capstone, only under "Capstone rules" below, and only with the maker's own booster motors and instructions. This module says nothing about propellant chemistry beyond one paragraph in Lesson 1, on purpose.
2. **Low power only.** Everything here is a model rocket: FAA Class 1 (limits below), motors of class A to C. That holds for the capstone too: its ten motors together stay inside the model rocket limits. High power rocketry exists. It needs certification through a national rocketry organization and FAA authorization. It is not taught here. "Capstone rules" says exactly where the line is.
3. **The NAR Model Rocket Safety Code** governs every flight. The summary is below. Read the code itself before your first flight.
4. **Launch equipment** is a commercial launch pad and a commercial electrical launch controller, or the club's own range equipment. Nothing home made carries current to a motor. That includes anything for lighting several motors at once.
5. **Nothing is ignited on the ground for a test.** No motor, no ejection charge, no starter. You never make an ejection charge or any other pyrotechnic device. Every ground check in this module is done by hand, scale, ruler, string or stopwatch.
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
| 7 | [**Capstone 1:** Staging](capstone-1-staging.md) | **Capstone, gate 2.** Why staging helps: the rocket equation stage by stage. Booster motors, separation, a stability margin for every configuration, recovery of a dropped booster. Build a commercial two-stage kit to its instructions, simulate it, fly it twice |
| 8 | [**Capstone 2:** Clusters](capstone-2-clusters.md) | **Capstone, gate 3.** Thrust and impulse add. The chance that all N motors light. What one dead motor does: moment, lean, speed off the rail. Build a three motor cluster, fly it twice |
| 9 | [**Capstone 3:** Design the ten motor rocket](capstone-3-design-ten-motor.md) | **Capstone, design.** Where a model rocket ends and high power begins, and what ten motors can be. Loads on joints. Design a pathfinder. Simulate three or more ten motor configurations and choose one with a written trade study |
| 10 | [**Capstone 4:** Build and fly](capstone-4-build-and-fly.md) | **Capstone, gates 4 and 5.** Fly the pathfinder (your own two-stage with a clustered booster) twice. Then build the ten, pass ground tests H1 to H8, put a review packet in front of the range safety officer, fly it, and report |

Each lesson has a tutor prompt in [tutor/](tutor/). Paste it into an AI assistant for the Predict and explain step. The Lesson 2 prompt also covers Build Session A, and the Lesson 4 prompt covers Build Session B. Each capstone session has its own.

**Sessions 7 to 10 are the capstone. They are optional, they are hard, and they have their own rules, in "Capstone rules" below. Read that section before you open Capstone 1.**

## Capstone rules

The capstone is a ten motor, two or three stage rocket of your own design, reached in five steps. It is difficult on purpose. The difficulty is in the engineering: every configuration stable, every failure case computed, every piece recovered, every claim reviewed by someone else. **None of the difficulty is in the motors.** They are the same certified 18 mm motors as before, used exactly as their maker says.

### The five gates

| Gate | Rocket | Flights that must go as planned | Session |
| --- | --- | --- | --- |
| 1 | Your own single motor design | 1 | Build Session B |
| 2 | A commercial two-stage kit, built and flown to its instructions | 2 | Capstone 1 |
| 3 | A three motor cluster, a commercial kit or your own design | 2 | Capstone 2 |
| 4 | The pathfinder: your own two-stage design with a clustered booster | 2 | Capstones 3 and 4 |
| 5 | The ten motor rocket | 1 | Capstones 3 and 4 |

**A gate opens only when the one before it is closed.** A flight counts only if the range safety officer approved it, every motor lit, every stage lit, every piece came back, and a prediction was written first. Every flight is logged in `code/rocketlab/my_capstone.py`, whether it counts or not. `python3 tools/progression.py` shows where you are.

### Limits that do not bend

1. **Commercial and certified, to the maker's instructions.** Motors, starters, launch controllers, kits. You make, modify or improvise none of them. No home made ejection charge, igniter, cluster wiring or staging device, and no opening or altering a motor for any reason.
2. **Staging is direct staging with the maker's booster motors**, done the way a commercial two-stage kit's instructions show. This course does not describe how motors are joined or prepared: the kit's and the motor maker's instructions do. A design whose upper motors cannot be lit that way is not built.
3. **Electronics that light a motor or fire a charge are outside this capstone.** They exist as commercial, certified products. If you ever use one, it is that product, used to its maker's instructions, under a club mentor who has flown it. Nothing here teaches it.
4. **Every rocket is a model rocket by every limit**, with the propellant mass read from the motor packages. See the next section.
5. **Clusters and staged rockets fly only at a NAR or Tripoli club launch, and only after the range safety officer has approved the design.** You bring the design sheet, the simulation results and the stability margin of every configuration, as the [review packet](templates/capstone-review-packet.md). Send it to the club before launch day. If the answer is no, the rocket does not fly.
6. **Standoff distance.** The model rocket safety code's rule 5 gives 15 feet for D motors or smaller and 30 feet for larger. Clubs commonly put clustered and staged rockets further away. **Distance the range safety officer set for yours: ______ .** Ask before every flight and stand where they say. The course found no number in the model rocket code for this and does not supply one.
7. **A named mentor** at the club, who has flown clusters and staged rockets, sees the design before parts are bought.
8. **A motor that did not light is still live.** After every flight every motor is checked, and an unlit one is handled as the range safety officer says.
9. **A passed check in this course's code is not an approval.** The code is simplified and has never been compared with a flight.

### Model rocket or high power: where ten motors stand

**What was read at its source** (eCFR API, 2026-12-08, Title 14 current as of 2026-12-04): 14 CFR 101.22 defines a Class 1 model rocket as above, and a **Class 2 high power rocket** as an amateur rocket "other than a model rocket" whose motors have a combined total impulse of 40,960 N s or less. So there is no gap between them: **a rocket that misses any one Class 1 condition is a Class 2 high power rocket in federal law.** Sections 101.25 to 101.29 then apply. Among other things: no flight into cloud, at night, in controlled airspace or within 5 nautical miles of an airport without FAA authorization, everyone not involved kept back at least one quarter of the expected altitude or 1,500 feet, whichever is greater, and notice to air traffic control. A club's high power launch runs under an FAA authorization the club has obtained.

**What was read in a reprint:** the NAR Model Rocket Safety Code, rule 7, adds a third number: no more than **320 N s of total impulse**, all motors counted. Its launch site table is by installed total impulse:

| Installed total impulse | Equivalent motor type | Minimum site dimension |
| --- | --- | --- |
| 10.01 to 20.00 N s | D | 500 ft (152 m) |
| 20.01 to 40.00 N s | E | 1,000 ft (305 m) |
| 40.01 to 80.00 N s | F | 1,000 ft (305 m) |
| 80.01 to 160.00 N s | G | 1,000 ft (305 m) |
| 160.01 to 320.00 N s | Two Gs | 1,500 ft (457 m) |

**What could only be read as search summaries**, so treat it as a pointer and read the source: NAR's pages describe a rocket as high power if any one motor has more than 160 N s of total impulse or more than 80 N of average thrust, or the motors together exceed 320 N s or 125 g of propellant, or the rocket exceeds 1,500 g. Flying one takes high power certification through NAR or Tripoli (Level 1 is the first level), at a launch run under the high power code, NFPA 1127. The code for model rocketry is NFPA 1122. **The course could not open either NFPA code and quotes no number from them.** Details in [TO-VERIFY.md](TO-VERIFY.md).

**The arithmetic for ten motors**, from published curve files (sources in [code/data/motors/SOURCE.md](code/data/motors/SOURCE.md)):

| Ten of | Propellant | Total impulse | Verdict |
| --- | --- | --- | --- |
| B6 (18 mm) | 56 g | 43 N s | Model rocket |
| C6 (18 mm) | **108 g by one file, 124.8 g by another** | 88 N s | Model rocket, with as little as 0.2 g to spare |
| D12 (24 mm) | **211 g** | 168 N s | **Not a model rocket.** Over 125 g of propellant, although under 320 N s |

So:

- **A ten motor rocket can be a model rocket only with 18 mm motors of class C or smaller.** The limit that binds is propellant mass, not impulse and not liftoff mass.
- Ten C motors sit on the line, and the published figures disagree by more than the margin. **The capstone therefore mixes B and C motors, keeps about 10 g of headroom, and sums the propellant mass printed by the maker.** The course's example is seven C6 and three B6: 92 g and 75 N s by the files.
- By the code's table, that much installed impulse needs a field of at least 1,000 ft. The club's field and the range safety officer decide.
- **Ten D motors, or anything larger, is a high power rocket.** That needs certification, a club launch with FAA authorization, and the high power code. It is a legitimate next step and it is not this course. Do not build toward it by "nearly" meeting a limit.

**Massachusetts.** Everything in "Law and where to fly" above applies unchanged, including what the course could not read. The capstone adds one thing: you will store more motors than before, still far below the storage quantity named there. Every capstone flight is a club launch.

### Capstone requirements

The capstone sessions refer to these by ID. `tools/stack_sheet.py` checks the ones a computer can check.

| ID | Requirement | Where it comes from |
| --- | --- | --- |
| CR-1 | A model rocket by every limit: **125 g or less of propellant summed from the motor packages, with about 10 g of headroom**, 1,500 g or less at liftoff, 320 N s or less installed, and the materials of SR-1 | 14 CFR 101.22(a), safety code rule 7. The headroom is this course's choice |
| CR-2 | Certified commercial 18 mm motors of class A, B or C, to their instructions. Liftoff mass at or under the maker's maximum liftoff weight for one motor times the number lit together | Safety code rule 2, the maker's chart. The multiplication is this course's assumption: ask your mentor |
| CR-3 | Stability margin of **1.0 caliber or more in every flight configuration**, at ignition and at burnout, using the widest tube in that configuration | The one caliber rule of thumb, applied to each configuration |
| CR-4 | Speed leaving the rod or rail at least **3 times your wind limit, with all motors lit and with any one motor out** | This course's choice |
| CR-5 | Tilt of **20 degrees or less** at staging in your design wind, and **30 degrees or less** at booster burnout with one motor out | This course's choice, from its own simplified model |
| CR-6 | A staging plan: every upper stage motor is lit by a booster motor (code ending -0) directly beneath it. Every other booster position holds a motor with a delay. No booster motor has nothing above it | Capstone rule 2 |
| CR-7 | Recovery for every piece: the last stage as SR-5 and SR-6. A dropped stage comes down by parachute or streamer pushed out by its own delay motors, or tumbles in at **1.0 J or less**. The case of an upper stage that does not light is computed and shown to the range safety officer | Safety code rule 10. The energy figure is this course's choice |
| CR-8 | A club launch, a field at least the size the code's table gives for the installed impulse, a named mentor, and the range safety officer's approval of the review packet. Standoff as they set it | Capstone rules 5 to 7 |
| CR-9 | Structure: every motor held both ways, and every joint carries the peak load **F = m above × (a + g) + drag** as dead weight for 10 seconds | This course's choice (Capstone 3, ground tests H3 to H5) |
| CR-10 | Records: a design sheet, a flight card written before each flight, every flight logged, gates closed in order | Capstone rules, SR-9 |

CR-3 to CR-5, the numbers in CR-7 and CR-9, and the headroom in CR-1 are this course's choices. A club's range safety officer may ask for more, and their word is final.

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

Parts are in [parts.md](parts.md): **a beginner launch set, three packs of motors, an altimeter, tubes, nose cones, balsa and a small scale, about $213 in total, every price an estimate.** The capstone is a separate section there: **about $383 more, also an estimate**, bought gate by gate.

Also:

- A laptop with Python 3.9 or newer and `pytest`.
- A ruler of 300 mm or longer, a tape measure, a pencil, scissors, stiff cardboard, string, masking tape, a stopwatch (a phone).
- A place to drop a parachute 3 m or more with nobody below: a stair landing or a balcony over your own ground.
- A door frame.

## Code in this module

| Folder | What | Tests |
| --- | --- | --- |
| [code/rocketlab/](code/README.md) | Motor codes and thrust curves, center of gravity and Barrowman center of pressure, the flight simulator, drag fit, parachute sizing, angle tracking, the design sheet and its checks | `python3 -m pytest -q` in `code/`: 125 pass, 13 skipped (the 13 are your exercises and records) |
| [code/exercises/](code/README.md) | **Your code.** Four stubs: impulse, Barrowman, the simulator, descent rate | `LEARNER=1 python3 -m pytest -q tests/test_learner_exercises.py` |
| [code/tools/](code/README.md) | Command line tools for each session | Covered by the same run |
| [code/rocketlab/](code/README.md), capstone part | Clusters and ignition odds, the staged simulator with a margin for every configuration, one motor out, the model rocket limits, the capstone design sheet, the five gates | In the same run |
| [code/exercises/](code/README.md), capstone part | **Your code.** Three more stubs: staging, ignition odds, cluster sums and moment | `LEARNER=1 python3 -m pytest -q tests/test_learner_capstone.py` |
| [code/data/stacks/](code/README.md) | Seven made-up stack files for the capstone's worked examples. None is a design to build | Checked by the tests |
| [code/data/motors/](code/data/motors/SOURCE.md) | Published thrust curves for the Estes A8, B6 and C6, and the D12 for one comparison | Checked by the tests |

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

**The capstone is graded separately, and the module is complete without it.** It is done when these are in `build-record/`:

1. **Gate record.** `tools/progression.py` shows gates 1 to 5 closed in order, from honestly logged flights.
2. **Design sheets** for the two-stage kit, the cluster, the pathfinder and the ten, each at zero failed checks with as-built numbers.
3. **Ignition record** with the planning probability it supports.
4. **Trade study.** One page, criteria timed before the first run, a sensitivity check, read by a named mentor.
5. **Ground tests** H1 to H8 for the pathfinder and for the ten.
6. **Review packets** with the range safety officer's decision on each.
7. **Flight report** for the ten.

A capstone that stops at gate 3 or 4 with complete records is a good result. A ten motor flight without them is not.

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
- [templates/](templates/): the flight card, the design sheet, the build record and the flight report. For the capstone: its own [design sheet](templates/capstone-design-sheet.md), [flight card](templates/capstone-flight-card.md), [trade study](templates/capstone-trade-study.md) and [review packet](templates/capstone-review-packet.md).
- [quiz-area.json](quiz-area.json): the placement questions for this module, for the course site.
