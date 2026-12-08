# Space 2, Build Session B: design review, first flight, flight report

**This is the module's fault hunt.** You review five rocket designs, four of which carry one planted fault that would lose or damage the rocket, and find each by calculation. Then you fly your own design at a club launch and write a one page flight report.

**Goal:** know what each common design fault looks like in the numbers, and finish with your own rocket's predicted altitude set against its measured altitude, with an account of the difference.

**Serves:** SR-3, SR-4, SR-5 and SR-6 in the review. SR-8 and SR-9 in the flight.

**You need:**

- Laptop with this module's [code/](code/README.md) folder, your passing `exercises/` code, and your Lesson 1 table of maker's maximum liftoff weights
- Five slips of paper
- For the flight: your rocket with G1 to G7 passed, its flight card with the prediction filled in, motors of the type you designed for, wadding, the altimeter, the inclinometer, the launch set, a helper if you can bring one
- [templates/flight-report.md](templates/flight-report.md)

> **Safety check.** Parts 1 and 2 are at the desk and no motor is handled. Part 3 is a flight day: do the launch day check in [README.md](README.md) at the field. **This is the first flight of a rocket nobody has flown before.** Safety code rule 5 applies in full: tell the range safety officer it is an untested design, show them your margin and your swing test result, and fly it only after they have agreed and spectators have been warned and cleared.

**Launch gate.** Part 3 needs: the club's own page confirming date and place, G1 to G7 passed with nothing changed since, the design sheet at `Checks failed: 0` with as-built numbers, and the flight card's prediction written. If no launch is scheduled, finish Parts 1 and 2 and mark Parts 3 and 4 "waiting on launch date".

## 1. On the job (3 min)

A design review is held before metal is cut. Five people who did not draw the vehicle read its numbers and try to break it on paper. The reviewer who earns their seat is the one who has a short list of questions that every vehicle must answer, asks all of them every time, and can say "this one is fine" as firmly as "this one will tumble". After the flight, the same people meet again with two columns: what was predicted and what happened. Both meetings are today.

**The idea in this session.** A prediction and a measurement differ for two kinds of reason, and they need different cures.

**Picture it.** A bathroom scale that reads 2 kg heavy. Every weighing is off by the same amount in the same direction: step on it ten times and the average is still wrong. That is a **systematic** error, and in your simulator it is a wrong input such as Cd, the motor's mass or the motor's impulse, which pushes every prediction the same way. Now a good scale on a soft carpet, where the reading wobbles each time you step on: that is **scatter**, and in your flights it is gusts, a slightly different motor, a slightly tilted launch. Averaging helps with the wobble and does nothing for the offset. Where the picture breaks: the scale's offset is the same 2 kg at every weight, while a wrong Cd makes an error that grows with speed, so it is larger on a C motor than on an A.

## 2. Build task (70 min at the desk, plus the launch day)

### Part 1: design review (35 min)

![Review map](diagrams/bsb-review-map.svg)

The five files are `code/data/faulty/design-1.json` to `design-5.json`. Each describes a variant of the example rocket. **Four have one planted fault. One has none.** Do not open `rocketlab/faults.py`.

**Rules of the review.** No design in this folder is ever built. You judge each on its numbers alone, with the limits in SR-1 to SR-6.

1. Open each file and fill in `"maker_max_liftoff_g"` for its motor from your Lesson 1 table or the maker's engine chart.
2. For **design 3 and one other of your choice, use only your own code**: the CG formula, your `my_barrowman` functions, your `my_sim.fly` and your `my_recovery` functions. For the other three you may print the numbers with

```
cd space-2-model-rockets/code
python3 tools/design_sheet.py data/faulty/design-1.json --no-checks
```

   The `--no-checks` option prints the sheet and hides the verdict.

3. Ask the same four questions of every design, in this order:
   - **Will it fly straight?** Margin with the motor loaded, in calibers.
   - **Can the motor lift it?** Liftoff mass against the maker's maximum. Speed leaving the rod against 3 times the wind limit.
   - **Does it eject near the peak?** Speed at ejection, and whether it is still climbing or already falling.
   - **Does it land gently and nearby?** Descent rate, and drift against half the field.
4. **Write one slip per design before you look at any verdict:**
   - fault or no fault,
   - the one number that shows it, and the limit it breaks,
   - what would happen in flight,
   - the smallest change that fixes it.
5. Now check yourself. Run `design_sheet.py` on each file without `--no-checks`, then:

```
python3 tools/review_key.py --i-have-written-my-five-slips
```

6. Record in `build-record/test-cards/s2-design-review.md`:

| Design | Your call | Your number | The key | Did you get it, and if not, which question would have found it |
| --- | --- | --- | --- | --- |

A design with a fault may trip more than one check. Find the cause, not the list of symptoms: one of the five has three symptoms and one cause.

### Part 2: what moves your own prediction (15 min)

![Predicted against measured](diagrams/bsb-predicted-vs-measured.svg)

Before you fly, find out which input your predicted altitude is most sensitive to. Run `tools/simulate.py` on your as-built numbers, then five more times, changing one thing each time:

| Change | Option | For the example rocket on a B6-4 (base 170 m) | Yours, m |
| --- | --- | --- | --- |
| Motor delivers 10% more impulse than the average curve | `--thrust-scale 1.1` | +21 m | |
| Mass without motor 10% higher | `--mass-g` | -11 m | |
| Motor weighs 18.5 g, not the file's 15.6 g | `--motor-mass-g 18.5` | -8 m | |
| Cd 10% higher | `--cd` | -6 m | |
| Air at 0 °C, not 15 °C | `--temperature-c 0` | -3.5 m | |

Write your five numbers on the flight card. Add the largest two together: that is a fair width for your prediction. **State your prediction as a range**, for example "150 m, between 125 and 175".

### Part 3: the flight (at the field)

1. Do the launch day check in [README.md](README.md). Tell the range safety officer this is the **first flight of your own design**, and show the margin, the swing test result and the design sheet.
2. Weigh the rocket if you can. Note the air pressure, temperature and wind.
3. Prepare it as you did in G7: wadding, parachute, nose cone, altimeter armed. Fit the motor and starter as the motor's instructions and the club's procedure say.
4. Check the card: prediction, range and chosen delay are already written. Fly.
5. Say aloud what you see: straight or tilted, spin, where ejection came against the peak. Your helper tracks the angle and times the descent from ejection to landing.
6. After recovery, in this order: read the altimeter, write it down, then inspect. Fins, fillets, body tube front edge, shock cord and its anchor, nose cone shoulder, scorching, the motor hook. Write each finding.
7. **Descent rate measured** = altimeter peak / time from ejection to landing. Compare with the design sheet.
8. Fly it a second time only if the inspection finds nothing, on the same motor type. Two flights of the same configuration show you the scatter.

### Part 4: the flight report (20 min)

Copy [templates/flight-report.md](templates/flight-report.md) to `build-record/test-cards/s2-flight-report.md`. **One page.** It has five parts:

1. **The vehicle**: as-built mass, CG, CP, margin, motor.
2. **Predicted**: altitude and its range, speed off the rod, burnout speed, delay and speed at ejection, descent rate, drift. With the date they were written.
3. **Measured**: altitude by each method, time to peak, descent time, measured descent rate, where it landed, what was seen.
4. **The difference**: in meters and in percent. The Cd that would have matched (`tools/fit_cd.py`). Was the measurement inside your stated range?
5. **What the simulator got wrong and why.** Go through this list and say, for each, whether it could explain a difference of the size and sign you saw:
   - Cd carried over from a different rocket (the kit).
   - The motor differed from the average curve.
   - The flight was not vertical: the rod was tilted, or the rocket turned into the wind. Height is lost and the model has no way to know.
   - Mass burned by the delay charge, which the model ignores.
   - Air density taken from a forecast.
   - The measurement itself: altimeter error, a tracker's angle.
   
   Finish with one sentence: the single change you would make to the model, or to the rocket, before the next flight.

### Definition of done

- Five slips, written before the key was opened, and the review table filled in. **The planted fault found in 3 or more of the 4 faulty designs, and the sound design called sound.** A miss is recorded as a miss, with the question that would have caught it.
- Design 3 and one other were worked with your own code, and your numbers agree with `design_sheet.py` **within 1 mm for CP and 1% for altitude**.
- Your own design's prediction is stated as **a number with a range**, with the five sensitivity results.
- The flight card is complete: predicted, measured, and inspection findings.
- The flight report is **one page** and its last section names at least **two** candidate causes with the direction each would push the altitude.

If no launch has happened yet, the first three items are done and the last two read "waiting on launch date".

## 3. Predict and explain (10 min)

**Prediction 1, before Part 1.** Of the four fault types (stability, motor too weak, wrong delay, wrong parachute), which do you expect to be hardest to see in the raw design file, before any calculation? Write it down.

**Prediction 2, before Part 2.** Rank the five changes by how much you think each will move your altitude.

**Prediction 3, on the flight card.** The altitude and its range.

After:

1. Which fault did you find fastest, and from which single number?
2. Was the measured altitude inside your range? If it was outside, was it high or low, and which items in the report's list push that way?
3. Your kit's fitted Cd and your own design's fitted Cd: how different are they, and what about the two rockets could explain it?

Then explain aloud the difference between an error that averaging more flights will shrink and one it will not, with one example of each from your own flights. Use the tutor prompt in [tutor/lesson-4.md](tutor/lesson-4.md), which covers this session.

## 4. Industry note (5 min)

Aerospace programs hold design reviews before build and a post-flight review after, and both are written down. A finding from the flight becomes a change to the model, to the vehicle or to the procedure, with a name against it. Predictions are stated with their uncertainty, because a single number cannot be right or wrong in a useful way: a range can.

One way it could be better: reviews find the faults the reviewers think to look for. The control design in today's set is there for a reason. A review process should include, now and then, a design known to be sound and one with a known fault, to measure the reviewers and not only the designs.

## 5. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): faults found out of 4, predicted altitude and range, measured altitude, fitted Cd, and the one change you would make. One photo: your rocket on the pad, or in your hand after recovery with the flight card.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- NAR Model Rocket Safety Code, revision of August 2012, rule 5 (an untested rocket is checked for stability and flown only after warning spectators and clearing them to a safe distance), read in a reprint. Details in [TO-VERIFY.md](TO-VERIFY.md)
- [14 CFR 101.22 and 101.23](https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-101/subpart-C), read through the eCFR API on 2026-12-08
- [openrocket/motor-database](https://github.com/openrocket/motor-database) (thrust curves)

The five review designs are made up. Every number quoted for them and every sensitivity figure on this page was produced by the code in [code/](code/README.md) and is pinned by a test.
