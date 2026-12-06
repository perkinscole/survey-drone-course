# Module 7, Build Session 1A: Closing the gaps

**Goal:** run the missing tests and analyses your verification matrix exposed, and close those rows with evidence.

**Mission requirements served:** whichever rows are in your `gap-list.txt`. This plan works MR-5, MR-3.3, MR-6 and MR-7.2, which are the usual gaps.

**You need**

- `build-record/verification/` from Lesson 1, with `gap-list.txt`
- Laptop with SITL and your Module 4 survey mission
- A photo log (CSV) and a flight log from any Module 4, 5 or 6 flight
- The aircraft, one battery, a 30 m or longer tape, two ground stakes or cones
- `code/tools/check_matrix.py` and `code/tools/compare_logs.py`

> **Safety check.** Do the power check in [SAFETY.md](../SAFETY.md) before connecting a battery. Props off.

Nothing flies in this session. The aircraft is carried.

## 1. On the job (3 min)

Two weeks before a client demo, a small team's matrix shows six open rows. They do not start with the most interesting one. They sort by cost: rows that close with data already on disk, rows that close with a simulator run, rows that need the aircraft powered, rows that need a flight. They close four in a day and know exactly which two need good weather.

## 2. Build task (70 min)

### Step 1. Finish and sort (10 min)

1. If any matrix row from Lesson 1 still has no method, finish it now.
2. Open `gap-list.txt`. Beside each open row write one letter:
   - **D**: closes with data already on disk (a log, a photo set, a document)
   - **S**: closes with a SITL run
   - **B**: needs the aircraft powered on the bench or carried, props off
   - **F**: needs a flight
3. Work them in that order. Rows marked F are not for today. Give each a planned date and leave it open.

### Step 2. A row that closes from data: MR-5 forward overlap (15 min)

Method: analysis, from a real photo log.

1. Write the success number first. The along-track footprint at 60 m is 46 m (AIRCRAFT.md gives about 82 m x 46 m, and the Module 2 camera mount puts the short side along the line). 75% overlap means the next photo is taken no more than 25% of 46 m later: **11.5 m or less between photos**.
2. Predict the largest spacing in your log. Write it down.
3. Run the spacing summary on one photo log, giving the same file twice:

```bash
python3 module-7-nasa-practice/code/tools/compare_logs.py flight.csv flight.csv
```

4. Read the `max` spacing. Overlap at the worst spot = 1 - max spacing / 46. Turn-around gaps between lines are not along-line spacing: if the max is tens of meters, find the largest spacing within a line by reading the CSV.
5. Fill the row. Evidence is the log file path and the command. If the worst spacing is over 11.5 m, the status is `fail`. Write it as a fail. A failed row with a cause is worth more than an open one.

### Step 3. A row that closes in the simulator: MR-3.3 height ceiling (15 min)

Method: analysis by simulation, to be backed later by the flight log.

1. Start SITL with the fence settings your aircraft uses (Module 4).
2. Predict: at what height does the fence act, and what does the aircraft do?
3. Take off in SITL, climb in a manual height-hold mode toward 120 m and keep pushing up.
4. Record the height at which the mode changes and the highest height reached, from the SITL log.
5. Fill the row: the fence ceiling setting, the height where it acted, the peak height. The success number is a peak of 120 m or less. Save the SITL log into `build-record/verification/` and cite it.

### Step 4. A row that needs the aircraft: MR-6 position error (25 min)

Method: test. This is the hardest row to do honestly, because you have no surveyed reference point. Say so in the notes column and do the test that is possible.

1. Outdoors, on open ground with clear sky, lay the tape out straight. Put a stake at 0 m and one at 30.0 m.
2. Predict two numbers: the distance between the two logged positions, and how far the 0 m position moves between your first and last visit.
3. Power check, props off. Start the payload logger with a short trigger distance so it logs continuously (the Module 2 command line option).
4. Hold the aircraft over the 0 m stake for 30 seconds, carry it along the tape to the 30 m stake, hold 30 seconds, carry it back, hold 30 seconds.
5. Indoors, average the logged positions for each hold. Compute the distance between the 0 m and 30 m averages, and the distance between the first and last 0 m averages. `compare_logs.py` has the `distance_m` function.
6. Results: baseline error = measured distance minus 30.0 m. Repeatability = how far the 0 m average moved.

What this proves: relative position error over 30 m and repeatability over a few minutes. What it does not prove: absolute error against a known coordinate. Write both sentences in the notes. If both numbers are far inside 5 m, set the status to `pass` with that limitation stated, and add a row to your open items: "MR-6 absolute check against a published survey mark or orthophoto, if one is near the site."

### Step 5. Re-run the check (5 min)

```bash
python3 module-7-nasa-practice/code/tools/check_matrix.py \
    build-record/verification/verification-matrix.csv \
    --requirements build-record/verification/requirements.csv
```

If time remains, take the next D or S row from your list. MR-7.2 usually closes from a flight log: capacity used in mAh divided by 5000 mAh, subtracted from 100%.

**Definition of done**

- `check_matrix.py` prints **0 errors**.
- Every row marked D, S or B in `gap-list.txt` is now `pass` or `fail` with a file as evidence and a number as the result.
- Every row still open is marked F and has a planned date in the notes column.
- At least one row carries a written limitation. If none does, you have overstated something. Find it.

## 3. Predict and explain (10 min)

You wrote four predictions above: the largest photo spacing, the fence height, the 30 m baseline and the repeatability. Put the predictions and the measured values side by side in `build-record/verification/session-1a-predictions.md`.

Use [tutor/lesson-1.md](tutor/lesson-1.md) again and explain the row you are least sure of: what the evidence shows, and what a skeptical reader would say it does not show.

## 4. Industry note (5 min)

Space projects plan verification years ahead and book test facilities for it. The handbook's verification section describes planning the activity, the success criteria and the facility before the hardware exists. A small team verifies late, with what is to hand, and the common failure is not a bad test. It is marking a row "pass" on evidence that covers less than the requirement says, as your MR-6 test covers less than "position error".

**One improvement.** Add a "limitations" column to the matrix and require it to be filled for every pass. It costs one sentence per row and it is where a reviewer finds the real risk. Few published matrix templates have one.

## 5. Log entry (5 min)

- **BUILD_LOG.md:** one line. Which row failed or surprised you, and what you changed. Photo: the tape, the stakes and the aircraft at the 0 m mark.
- **PROGRESS.md:** rows closed today, rows still open, and the date of the next flight that closes the F rows.

### Sources

Opened and read on 2026-12-06, see [TO-VERIFY.md](TO-VERIFY.md):

- NASA Systems Engineering Handbook, NASA/SP-2016-6105 Rev 2, section 5.3, Product Verification: <https://www.nasa.gov/reference/5-3-product-verification/>

Used directly:

- [AIRCRAFT.md](../AIRCRAFT.md) for the footprint numbers. The Module 2 payload logger source for the camera orientation.
