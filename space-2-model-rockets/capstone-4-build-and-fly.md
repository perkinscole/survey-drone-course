# Space 2, Capstone 4: Build and fly, pathfinder then ten

**Capstone, gates 4 and 5.** You build and fly the pathfinder twice. Only then do you build the ten motor rocket, qualify it with eight ground tests, put a review packet in front of the club, and fly it once.

**Goal:** finish with a ten motor, staged rocket of your own design that flew as a model rocket at a club launch, with every motor's ignition logged, every piece recovered, and a flight report that sets the prediction against the measurement.

**Serves:** CR-1 to CR-10 in [README.md](README.md). It closes gates 4 and 5.

**Gate check.** Run `python3 tools/progression.py` in `code/`. Gates 1, 2 and 3 must read CLOSED. The trade study from [Capstone 3](capstone-3-design-ten-motor.md) is written and your mentor has read it. **Part 3 stays shut until gate 4 closes.**

**You need:**

- The pathfinder design at `Checks failed: 0`, and the chosen ten motor design at `Checks failed: 0`
- Parts from the capstone section of [parts.md](parts.md), bought only after the design they belong to passes
- Motors of exactly the types on each design sheet, in their packages, with the maker's instructions
- The 0.1 g scale, ruler, string, and a dead weight for test H5 (bags of rice or water bottles, weighed on a kitchen or bathroom scale)
- [templates/capstone-flight-card.md](templates/capstone-flight-card.md), [templates/capstone-review-packet.md](templates/capstone-review-packet.md), [templates/build-record.md](templates/build-record.md) and [templates/flight-report.md](templates/flight-report.md)
- Your mentor's name and a way to reach them, and the club's page for dates and rules

> **Safety check.** Motors are handled in Parts 1, 3 and 4, for weighing and balancing only, **with no starter anywhere near them**. Nothing is ignited on the ground: no motor, no starter, no ejection charge. You build no ignition equipment and alter none. **Every flight in this session is a club launch, and the range safety officer approves the design before it goes to a pad.** If they say no, the answer is no, and the rocket goes home.

**Launch gate.** A flight in Part 2 or Part 5 needs: the club's page confirming date and place, the club told in advance what you are bringing, H1 to H8 passed with nothing changed since, the design sheet at `Checks failed: 0` with as-built numbers, and the flight card's top half written. If no launch is scheduled, finish the bench parts and mark the flights "waiting on launch date".

## 1. On the job (3 min)

Before a new vehicle flies, a smaller one usually has. A pathfinder is built to answer the questions that paper cannot: does the staging joint part cleanly, does the booster's recovery come out, does the cluster light together on real range equipment? It is cheap enough to lose and close enough to the real thing to teach. Then the real vehicle goes through a flight readiness review, where people who did not build it read the test results and may say no. Today you run both, in that order, and you do not skip to the second.

**The idea in this session.** A flight with many steps succeeds only if every step does.

**Picture it.** A chain holding a load. Each link is one thing that must happen: a motor lights, a stage lights, a joint parts, a parachute comes out. The chance the chain holds is the chance of the first link times the chance of the second, and so on: the product in **P = p × p × p ...** from Capstone 2. A ten motor, staged flight has about twenty links. Adding a link never makes a chain stronger. Where the picture breaks: a chain with one broken link drops its whole load, while a rocket with one motor out still flies, lower and tilted. That is why you computed the one-out case, and why some links (a stage that does not light) matter far more than others.

## 2. Build task (several evenings and two or more launch days)

![The five gates](diagrams/c4-gates.svg)

### Part 1: build and qualify the pathfinder

1. Buy the pathfinder's parts. Start a build record from [templates/build-record.md](templates/build-record.md): every part weighed before assembly, as in Lesson 4.
2. Build it with Lesson 4's methods. Three things are new:
   - **The cluster mount.** As in Capstone 2: every gap between the motor tubes sealed, a thrust ring and a retainer for each motor.
   - **The stage joint.** Build it as your Capstone 1 kit's instructions showed for that kit's joint, in your sizes. It must hold when the stack is lifted and part with a light pull.
   - **The booster's own recovery.** Its streamer or parachute, its wadding, and a path for the ejection gas from the delay motors to push it out.
3. Run ground tests H1 to H8 (Part 4 below has the table). Record them in `build-record/inspections/s2-capstone-pathfinder-tests.md`.
4. Put the as-built masses and CGs in `my-pathfinder.json`. It must still print `Checks failed: 0`.

### Part 2: fly the pathfinder twice (gate 4)

1. **A week or more before the launch, tell the club what you are bringing**: "my own two-stage design with a three motor clustered booster, model rocket limits, first flight". Ask what they want to see, whether their equipment lights the cluster, and which rail to expect.
2. Fill in [templates/capstone-review-packet.md](templates/capstone-review-packet.md) and the top half of the flight card.
3. At the field: the launch day check, then the packet to the range safety officer. **Ask the standoff distance for a staged, clustered rocket and stand where they say.** The course does not give that number.
4. Prepare motors only as their maker's instructions say. Your mentor watches the preparation.
5. Fly. Call out what you see: how many trails off the pad, staging, the booster's recovery, the upper stage's ejection.
6. Recover every piece. **Check every motor: one that did not light is still live.** Follow the range safety officer's instruction for it.
7. Inspect before a second flight: the joint, the motor mount rings, scorching, fins. Write the findings on the card.
8. Log each flight under gate 4 in `rocketlab/my_capstone.py`, honestly. A flight with a motor out or a stage that did not light does not count toward the gate, and it is the flight you will learn most from.

**Gate 4 closes on two flights that went as planned.** Then re-run your ten motor design with what you learned: the fitted drag coefficients, your real ignition record, the as-built mass growth. If it no longer prints `Checks failed: 0`, fix the design before buying a part.

### Part 3: build the ten

1. Buy the parts. Before any glue, **weigh every motor you will fly and sum the propellant from the packages**. Write the sum and the headroom under 125 g in the build record.
2. Build stage by stage, upper stage first. Weigh each stage as it is finished and compare with the sheet. **Mass growth at the tail is the main risk**: if a stage comes out more than 5% heavy, stop and re-run the sheet before building the next.
3. Fit rail buttons or lugs to match the club's rail. Ask your mentor which.
4. Mark each motor position with its number and the motor type that goes there, on the mount and on the design sheet. A -0 motor in the wrong hole is a failed staging plan.

### Part 4: ground tests H1 to H8

![Ground tests H1 to H8](diagrams/c4-ground-tests.svg)

Record in `build-record/inspections/s2-capstone-ground-tests.md`. **No starter is fitted for any test.**

| ID | Test | How | Pass |
| --- | --- | --- | --- |
| H1 | Mass | Each stage and the full stack, flight ready, on the scale | Each within **5%** of the sheet, or the sheet re-run with as-built numbers at `Checks failed: 0` |
| H2 | Balance, every configuration | Balance the full stack with all motors in. Then each upper configuration with its motors in | Margin **1.0 caliber or more** in every one, using the widest tube in that configuration |
| H3 | Motor retention | Push and pull each motor by hand | No movement either way, every position |
| H4 | Joint fit | Lift the stack by the top stage. Then pull the stages apart along the axis | Holds the full weight below it. Parts with a light, straight pull, without twisting |
| H5 | Joint strength | Stand the stack on the bench, **no motors in**. Rest a dead weight equal to the sheet's peak joint load on the nose for 10 seconds | Nothing creases, slips or stays compressed. The weight in kg is the load in newtons divided by 9.81 |
| H6 | Swing test, every configuration | As in Lesson 2, motors in, outdoors, clear by 5 m plus the string length | Nose first **3 of 3**, each configuration. A stack too heavy to swing safely: say so, and show the range safety officer the computed margins |
| H7 | Recovery, every piece | Pack each piece as for flight and draw it out by hand | Slides out without force, opens, lines straight, for **every piece that has a recovery device** |
| H8 | Rail fit | Slide the stack onto the club's rail, or a matching length, by its buttons or lugs | Slides the full length under its own weight, no binding |

One fail stops the list. Fix it, record the fix, and start again at H1.

### Part 5: the review packet, and the flight (gate 5)

1. Fill in a fresh review packet for the ten: the design sheet, the trade study's one page, the margins in every configuration, the one-out line, the stage-fails-to-light line, the propellant sum from the packages, the installed total impulse, the site dimension from the code's table, H1 to H8, and the gate record. **Send it to your mentor and the club before launch day.** Change what they ask you to change.
2. At the field: the launch day check, then the packet to the range safety officer. Their decision is final. So is the launch control officer's on how the cluster is connected.
3. Check the wind against your limit. **A ten motor rocket that waits for a calmer day loses nothing.**
4. Fill in the flight card's top half, with the time. Fly.
5. Recover every piece, check every motor, read the altimeter, inspect, log under gate 5.

### Part 6: the flight report

Use [templates/flight-report.md](templates/flight-report.md), one page, with three additions: the ignition record (how many of how many, pad and staging), predicted against measured for the staging height if you could judge it, and what you would change in the design. Save it as `build-record/test-cards/s2-capstone-flight-report.md`.

### Definition of done

- Pathfinder: H1 to H8 passed with numbers, **two flights** that went as planned, `tools/progression.py` shows **gate 4 CLOSED**.
- The ten motor design re-run after the pathfinder flights, at **`Checks failed: 0`** with as-built numbers.
- Propellant summed from the packages: **125 g or less, with your headroom written down**. Liftoff mass **1,500 g or less**. Installed total impulse **320 N s or less**.
- H1 to H8 passed in order for the ten: every stage **within 5%**, every configuration **1.0 caliber or more**, **3 of 3** swings, the joint held its dead weight for **10 seconds**.
- A review packet seen by a named mentor **before** launch day, and approved by the range safety officer on the day.
- **One flight** of the ten, logged with every motor's ignition, every piece recovered, a card written first. `tools/progression.py` shows **gate 5 CLOSED**.
- A one page flight report.

```
LEARNER=1 python3 -m pytest -q tests/test_learner_capstone.py
```

Flight items may read "waiting on launch date". A flight that did not go as planned is recorded as flown and the gate stays open. **The gate closing is not the grade. The record is.**

## 3. Predict and explain (10 min)

**Prediction 1, before H1 on the ten.** The as-built mass of the full stack, and how far the full stack's CG moved from the sheet, in mm and in which direction.

**Prediction 2, on the review packet.** From your own ignition record, the chance that every motor lights. Write it as a percentage and say how many flights it rests on.

**Prediction 3, on the flight card.** Staging heights, peak altitude with a range, and the order in which the pieces land.

After:

1. Your pathfinder flew twice. What did the second flight tell you that the first could not?
2. Which of H1 to H8 came closest to failing on the ten, and what would the flight have looked like if it had failed unnoticed?
3. Your measured peak differed from the prediction. Name two causes that a single motor rocket does not have.

Then explain aloud why you flew a four motor rocket twice before the ten motor one, to someone who thinks it was a waste of motors. Use the tutor prompt in [tutor/capstone-4.md](tutor/capstone-4.md).

## 4. Industry note (5 min)

Flying a smaller or simpler article first, and holding a readiness review before the real flight, are ordinary practice in aerospace test programs in general terms. So is the rule you followed in Part 2: after a test, the design is re-run with what was learned before more hardware is bought.

One way it could be better: your gates close on small counts. Two clean pathfinder flights do not show that the third would be clean. From Capstone 2, zero failures in two trials still allows a large failure rate. A real program states that openly as a residual risk and decides who accepts it. Write one sentence in your report saying what your flight count does and does not show.

**What comes next is not in this course.** A bigger version of this rocket, with D motors or larger, or electronics that light upper stages, is high power rocketry or close to it. That path runs through the club: NAR or Tripoli certification, commercial certified electronics used to their maker's instructions, and a mentor. Ask them.

## 5. Log entry (5 min)

- One line per launch day in [BUILD_LOG.md](../BUILD_LOG.md): which gate, motors lit out of motors installed, predicted and measured peak, pieces recovered, damage. One photo each day.
- Fill in the row in [PROGRESS.md](../PROGRESS.md).

### Sources

- NAR Model Rocket Safety Code, revision of August 2012, rules 2, 4, 5 and 7 and the launch site table, read in a reprint. Details in [TO-VERIFY.md](TO-VERIFY.md)
- [14 CFR 101.22](https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-101/subpart-C/section-101.22), read through the eCFR API on 2026-12-08
- The standoff distance for a staged or clustered rocket was **not** found in the model rocket code's text. A search summary of NAR's high power code gave a figure for "complex" high power rockets, which does not apply to a model rocket. Ask the range safety officer. See [TO-VERIFY.md](TO-VERIFY.md)

The ground tests H1 to H8, the 5% mass allowance and the 10 second dead weight test are this course's own choices, extended from Lesson 4. They are not from a standard, and no rocket was built to try them. The joint load comes from [code/](code/README.md).
