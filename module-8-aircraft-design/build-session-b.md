# Module 8, Build Session B: fault hunt and design review

**Goal:** find three planted errors in a design sheet by hand calculation, then hold a design review of your own two sheets.

**Serves:** MR-7, MR-8, MR-9 and MR-10. A design sheet with an error in it fails those requirements on paper, where the repair costs nothing.

**You need:**

- Laptop with this module's [`code/`](code/README.md) folder
- Paper, pencil and a calculator. Not the checker, until step 4
- Your `designs/my_fixed_wing.json` and `designs/my_hybrid.json`, your sketches, and your Module 3 weight budget
- A second person for ten minutes, if you can get one

> **Battery handling.** No battery is connected in this session. Nothing is powered and nothing flies.

## 1. On the job (3 min)

A design sheet arrives from a contractor, neat and complete. The reviewer does not read it for neatness. She recomputes the stall speed from the weight and wing area, adds up the mass column, and checks where the balance point sits against the tail. Twenty minutes with a calculator finds a wing area entered in the wrong unit. Every number downstream of it was wrong and looked right. Had the review been a read-through, the first sign would have been a prototype that would not leave the ground.

## 2. Build task (70 min)

### Part 1: the fault hunt (40 min)

![One cause, many symptoms](diagrams/bsb-review-flow.svg)

A script takes the course's reviewed fixed wing sheet and plants **three errors: one in units, one in stability, one in performance**. It does not tell you which.

1. Plant them, in a scratch folder so your own sheets are not touched:

```
mkdir -p ~/m8-fault-hunt && cd ~/m8-fault-hunt
python3 ~/survey-drone-course/module-8-aircraft-design/code/tools/plant_sheet_fault.py plant
```

   It writes `faulted_sheet.json` and `fault_answer.sealed`. Do not open the sealed file. If you have a helper, have them run it with `--seed` and a number they choose.
2. Print the sheet as its author stated it, with nothing worked out for you:

```
python3 ~/survey-drone-course/module-8-aircraft-design/code/tools/check_sheet.py faulted_sheet.json --stated-only
```

3. **Review it by hand, in this order.** Write each result beside the stated value.

   | Order | Recompute | From |
   | --- | --- | --- |
   | 1. Units and sizes | Chord = area / span. Aspect ratio = span x span / area. Is each length in meters, each area in square meters, energy in watt-hours? Does a 1.6 m aircraft plausibly have this chord, this tail arm, this battery? | Lesson 2 |
   | 2. Mass | Add the mass column. Compare with the stated takeoff mass and the limit | MR-8 |
   | 3. Speeds | Weight in newtons = grams x 0.00981. Stall speed from weight, area and CL max. Cruise / stall | Lesson 2 |
   | 4. Tail and balance | Both tail volumes. CG as a fraction of the chord. Is it ahead of a neutral point near 45% to 50% of the chord? | Lesson 3 |
   | 5. Power, energy, mission | Reserve fraction against MR-7. Height against MR-3. Usable energy = battery x (1 - reserve) | Lessons 1 and 2 |

4. When you have named three causes, and only then, run the checker without `--stated-only`. Each planted error makes one or more checks fail.
5. Fill in a fault table. **A cause is the entry you would correct. A symptom is what a check or a hand calculation showed.** One cause often has several symptoms: a wrong wing area moves the stall speed, the tail volumes and the cruise power together.

   | Cause (the wrong entry, and what it should be) | Kind | Symptoms (which numbers looked wrong, which checks failed) | How you found it |
   | --- | --- | --- | --- |
   | | | | |

6. Reveal the answer and compare:

```
python3 ~/survey-drone-course/module-8-aircraft-design/code/tools/plant_sheet_fault.py reveal
```

7. If you missed one, do not correct your table. Add a line saying which step of the review order would have caught it, and run a second round with a new plant.
8. Correct the three entries in `faulted_sheet.json` by hand and run the checker again. The only line that is not PASS should be the C11 wind warning, which the reviewed sheet also carries.

### Part 2: design review of your own sheets (30 min)

Now review your own work the same way. The checker covers the arithmetic. This list covers what code cannot see. For each sheet, mark every line **closed** (with the evidence), or **open** (with what you will do and by what date).

| # | Question | Fixed wing | Hybrid |
| --- | --- | --- | --- |
| 1 | Does `check_sheet.py` end without a FAIL, run today on the file as it now is? | | |
| 2 | Which masses were weighed and which are guesses? What is the total of the guesses, in grams? | | |
| 3 | If every guessed mass is 20% high, does the sheet still pass? Run it | | |
| 4 | If CL max is 0.9 and not 1.0, is the stall speed still acceptable for the launch method? | | |
| 5 | Is the CG inside its limits with the payload removed, and with the battery pushed to each end of its bay? | | |
| 6 | Can the battery, payload and autopilot physically fit where the moment table puts them? Check against the real parts with a ruler | | |
| 7 | Is each rotor disc clear above and below (hybrid)? Is the camera's view clear of the fuselage, booms and landing gear? | | |
| 8 | Where does the GPS go, and is it as far from the motors, the Pi and the camera cable as on the quadcopter (Module 2, Lesson 3)? | | |
| 9 | How is it launched and where does it land at the marsh? Who stands where? | | |
| 10 | Is the farthest point of every flight within your sight limit, and is the aircraft big enough to see its attitude at that distance? | | |
| 11 | What happens when one motor stops, and when the autopilot stops? Write one line each (MR-10) | | |
| 12 | Which flight behavior would have to be flown in the simulator first, and with which ArduPilot frame? | | |
| 13 | Does the design need anything the course rules forbid: flight out of sight, over people, above 120 m (400 ft)? If so it is not finished | | |

If you have a second person, give them the sheet printed with `--markdown` and steps 1 to 5 of the review order. Ten minutes. Log what they found.

Save both the fault table and the checklist as `build-record/inspections/m8-design-review.md`.

### Definition of done

- **Three causes named by hand before the checker was run**, and the reveal agrees with all three. If the first round missed one, a second round found all three.
- The fault table lists every symptom under its cause, and the corrected sheet shows no FAIL.
- The review checklist is filled in for both of your sheets. **Every open line has an action and a date. No line is blank.**
- Line 3 has been run, with the checker's result for the heavier sheet written in.
- `LEARNER=1 python3 -m pytest -q tests/test_learner_exercises.py` reports **8 passed**.

## 3. Predict and explain (10 min)

Before step 1, write down:

1. Which of the three kinds of error (units, stability, performance) you expect to find first, and which last.
2. How many checks one wrong wing area will make fail.
3. Before part 2: which line of the checklist you expect to leave open on your hybrid sheet.

After the reveal, compare. Then explain to the tutor how you told a cause from its symptoms, using one of your three faults. Use [tutor/lesson-4.md](tutor/lesson-4.md) and tell the tutor you are reporting Build Session B.

## 4. Industry note (5 min)

Aerospace projects hold formal design reviews at set points, and NASA's Systems Engineering Handbook describes them as checks against entrance and success criteria written before the review. The reviewers are people who did not do the design. Findings become actions with an owner and a closing date, and the design does not move on until they are closed or accepted.

One way it could be better: a review of a neat document tends to check that every section is present, not that each number is right. Independent recomputation of a few key values, as you did in part 1, is the stronger check and is often skipped for lack of time. A short list of numbers that must be recomputed by a second person at every review, stall speed, mass sum and static margin for an aircraft, would catch the errors this session planted.

## 5. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): the three faults, which you found first and last, minutes taken, and the number of open lines on each of your sheets. One photo: your hand calculation page from part 1.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [NASA Systems Engineering Handbook](https://www.nasa.gov/reference/systems-engineering-handbook/) (technical reviews with entrance and success criteria). Link opened 2026-12-07. The description here is from general knowledge of the handbook, not from a section read today.
- [FAA Pilot's Handbook of Aeronautical Knowledge, chapter 10, Weight and Balance](https://www.faa.gov/sites/faa.gov/files/12_phak_ch10.pdf) (CG limits and stability). Read 2026-12-07.
- [14 CFR 107.31, visual line of sight](https://www.ecfr.gov/current/title-14/section-107.31) and [14 CFR 107.51, operating limitations](https://www.ecfr.gov/current/title-14/section-107.51) (400 ft above ground level).
- [MISSION.md](../MISSION.md) and [SAFETY.md](../SAFETY.md).

What was confirmed on 2026-12-07 and what is still open are in [TO-VERIFY.md](TO-VERIFY.md).
