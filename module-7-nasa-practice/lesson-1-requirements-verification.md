# Module 7, Lesson 1: Requirements and the verification matrix

**Goal:** turn MR-1 to MR-12 into requirements that can each be proved true or false, and build the table that says how each one is proved.

**Mission requirements served:** all of MR-1 to MR-12. The bench demo works MR-8 and MR-2.

**You need**

- Laptop with this repository and your `build-record/` folder
- The flight-ready aircraft, the bench scale from Module 3, one battery (not connected)
- The payload pod with Pi and camera, a steel ruler, a tape measure, masking tape
- `templates/requirements.csv` and `templates/verification-matrix.csv`
- `code/tools/check_matrix.py`

> **Safety check.** Do the power check in [SAFETY.md](../SAFETY.md) before connecting a battery. Props off.

The battery is only connected in Stage 2 of the bench demo, and only if you power the pod from W2 instead of a bench supply.

**About the NASA sources in this module.** The document numbers, revisions, section numbers and definitions in this module were checked against the documents themselves on 2026-12-06. [TO-VERIFY.md](TO-VERIFY.md) lists each check with its link, and the few items that could not be opened.

## 1. On the job (3 min)

A survey team loses a contract because its report says the aircraft "meets the client's image quality needs" and the client's reviewer asks one question: at what height, and how do you know? A builder who wrote "3 cm per pixel or smaller at 60 m, shown by analysis and a ruler photo, see file X" answers in one line. The first team has an opinion. The second has a requirement and its evidence.

## 2. Concept (12 min)

A **requirement** is one statement of what the system must do or be, written so that someone other than you can check it. NASA's Systems Engineering Handbook (NASA/SP-2016-6105 Rev 2) has a checklist for writing them, Appendix C. The habits that matter here:

- **"Shall" marks a requirement.** "The aircraft shall..." is binding. "Will" states a fact, "should" states a goal. Only "shall" statements get verified.
- **One thing each.** MR-3 in MISSION.md holds three limits. A flight that keeps two of them cannot be marked pass or fail. Split it.
- **A number and a condition.** "3 cm or smaller" is the number. "At 60 m above ground" is the condition. Without the condition the number means nothing.
- **Verifiable as written.** If you cannot describe the check, rewrite the requirement. If a number is not known yet, write TBD and treat it as a debt.

Requirements form a tree. A **parent** is the higher statement, for example MR-8, takeoff weight 2.0 kg or less. A **child**, also called a derived requirement, is what a part of the system must do so the parent holds, for example the thrust the motors must make. Every child names its parent. A child with no parent is someone's preference. A parent with no children has not been designed yet.

**Verification** is proving the built system meets a requirement. The handbook names four methods:

- **Test:** operate the real product and take detailed measurements. The thrust stand run.
- **Analysis:** calculation, models or simulation that predict whether the design is suitable. Generally used when a prototype or the built product is not available. The ground sample distance arithmetic. A SITL run.
- **Inspection:** visual examination of the built product. It can include its drawings and records. Is the registration number on the airframe?
- **Demonstration:** operate the product and watch it do the job, pass or fail, without detailed measurement. The aircraft flies the survey and the tarp is found in the map.

The **verification matrix** is a table with one row per requirement: the method, the activity, the number that counts as success, where the evidence is, the result and the status. Its job is to show the gaps.

![A mission requirement, two levels of the tree, and one matrix row](diagrams/requirement-tree.svg)

**Picture it.** Think of a building inspector signing off a new house. Each line on the checklist is a requirement: one feature, a number and a condition, such as the handrail height measured from the stair tread, and that line is a child of the parent rule that the stairs shall be safe to climb. The inspector checks in four ways, which are your four methods: hanging a weight on the rail and measuring how far it moves is test, reading the engineer's beam calculation is analysis, looking at the wiring before the wall is closed is inspection, and running the tap to see that the sink drains is demonstration. The clipboard with one signature box per line is the verification matrix, and the empty boxes are the gap list. Where the picture breaks: the inspector works from a code that other people wrote and refined over many houses, but you wrote these requirements yourself, so a full sheet of passes is only as good as the requirements.

## 3. Bench demo (20 min)

Verify two requirements end to end, each by a different method, and write both matrix rows.

### Stage 1: MR-8 by test (8 min)

![Weighing the flight-ready aircraft](diagrams/demo-stage-1-weigh.svg)

1. Write the requirement first, as in the template: "The aircraft shall have a takeoff weight of 2.0 kg or less with the payload pod and one battery installed."
2. Write the success number before you weigh: 2.00 kg or less on the scale.
3. Zero the scale. Put the aircraft on it exactly as it flies: props on, pod on, one battery in its strap with the lead **not connected**, Remote ID module attached.
4. Read the scale to 0.01 kg. Photograph the display with the aircraft in the frame.
5. Fill the MR-8 row: method `test`, the activity, the success number, the photo's file path as evidence, the reading as the result, status `pass` or `fail`.

The condition in the requirement told you what had to be on the scale. Without "with the payload pod and one battery installed" you could have weighed anything.

### Stage 2: MR-2 by analysis, with a test of the analysis (12 min)

You cannot hold a ruler under the aircraft at 60 m. So MR-2 is verified by analysis: ground sample distance (GSD, the ground width one pixel covers) = height x pixel size / focal length = 60 m x 1.4 micrometers / 4.74 mm = 1.8 cm. That is less than 3 cm.

An analysis is only as good as its inputs. Check them where you can reach.

![Photographing a ruler from 2.00 m](diagrams/demo-stage-2-ruler.svg)

1. Tape the steel ruler flat to a wall. Mark a 100 mm length with two strips of tape.
2. Set the pod so the lens is 2.00 m from the wall, measured with the tape, camera square to the wall.
3. Predict: at 2.00 m one pixel covers 2.00 m x 1.4 micrometers / 4.74 mm = 0.59 mm. So 100 mm should span about 169 pixels. Write 169 down.
4. Power the Pi (bench 5 V supply, or W2 after the power check). Take one full-resolution photo with the Module 2 logger's camera settings.
5. Open the photo on the laptop. Read the pixel column of each tape edge in an image viewer and subtract.
6. Fill the MR-2 row: method `analysis`, the arithmetic as the activity, "1.8 cm, which is 3 cm or smaller" as the result, and this photo and pixel count as supporting evidence.

If you count between 160 and 178 pixels, the lens and pixel numbers in AIRCRAFT.md hold and the analysis stands. Outside that range, the analysis has a wrong input and MR-2 stays open.

## 4. Build task (35 min)

Build the requirements set and the verification matrix for your aircraft.

1. Make `build-record/verification/`. Copy `templates/requirements.csv` and `templates/verification-matrix.csv` into it.
2. **Rewrite the mission requirements** (15 min). Fill `shall_text` for every MR row. MR-2, MR-3, MR-7 and MR-8 are worked. For each of the others:
   - Start with the thing that must comply: "The aircraft shall", "The payload shall", "The pilot shall", "The survey data set shall".
   - Split any line that holds more than one limit. MR-5, MR-6, MR-9, MR-10 and MR-11 all do. Number the pieces MR-9.1, MR-9.2 and so on, and mark the original `SPLIT`, as MR-3 is.
   - Give each a number and a condition. Where you have no number, write TBD and say in `rationale` who owes it. For the wildlife limits in MR-3.2 and MR-10 that is you, from MISSION.md and what you see on site. The handbook's checklist (C.3) prefers a best estimate marked TBR, "to be resolved", with who resolves it and by when. Use TBR where you can make an estimate.
   - The checklist (C.2) also warns that "The operator shall" sentences are usually descriptions of operations and not product requirements. MISSION.md sets rules for the pilot as well as the aircraft, so keep the "The pilot shall" rows, and say in `rationale` that they are operating rules.
3. **Write five derived requirements** (8 min), one per area: propulsion, power, payload, software, operations. `SYS-PROP-1` is worked. Each names its parent. Take the numbers from your build record: the Module 3 thrust and weight results, the Module 2 trigger distance, the Module 4 failsafe settings.
4. **Fill the matrix** (10 min). One row per requirement that is not marked `SPLIT`. For each row choose the method, write the activity and the success number, then look in `build-record/` for evidence you already have: a Module 5 test card, a Module 3 measurement, a flight log, a document. If it exists, write its file path and the result, and set the status. If it does not, leave the row `open`. Do not write evidence from memory.
5. Run the check (2 min):

```bash
python3 module-7-nasa-practice/code/tools/check_matrix.py \
    build-record/verification/verification-matrix.csv \
    --requirements build-record/verification/requirements.csv
```

If you run out of time in step 4, stop at the end of the MR rows. Build Session 1A starts by finishing the rest.

**Definition of done**

- `check_matrix.py` prints **0 errors**.
- No `shall_text` cell is empty and none holds "TODO".
- The MR-8 and MR-2 rows are closed with the evidence from the bench demo.
- The script's list of OPEN rows is saved as `build-record/verification/gap-list.txt`. That list is the work plan for Build Session 1A.

## 5. Predict and explain (10 min)

Before step 4 of the build task, write down one number: **how many matrix rows can you close today with evidence that is already in the build record?** After step 5, count the closed rows the script reports and compare.

Then paste [tutor/lesson-1.md](tutor/lesson-1.md) into an AI assistant and explain aloud: why you chose the method you did for MR-6, what the parent of your software requirement is, and what would make MR-1 fail.

## 6. Industry note (5 min)

On a NASA project the requirements sit in a database with a link from every child to its parent, and the matrix is reviewed at formal milestones. The handbook describes the process and gives a matrix example in Appendix D (Table D-1). Its columns include the shall statement, the success criteria, the method and the results, as yours do. The agency's rules for it are in NPR 7123.1. A full-time systems engineer keeps it current.

A small aircraft company or a field team has no such person. What they can afford is what you just built: a spreadsheet, kept in the same repository as the design, checked by a script. That is enough to answer a client's or an insurer's "how do you know".

**One improvement.** The weak point of every matrix, large or small, is that the evidence column is typed by hand and goes stale. A team could make the test produce the row: each test script writes the requirement ID, the measured value and the log file name, and a job rebuilds the matrix from those files after every test. Your `log_summary.py` from Module 5 already extracts numbers from flight logs. Printing a matrix row from it is a small step. Larger teams reach for model-based tools, where requirements and design share one model (SysML, an Object Management Group standard, is the usual language). For one aircraft, files and a script do the same job.

## 7. Log entry (5 min)

- **BUILD_LOG.md:** one line. Which requirement turned out to be unverifiable as written, and how you rewrote it. Photo: the scale display with the aircraft on it.
- **PROGRESS.md:** the row for this session. In the result column write the three numbers: rows total, rows closed, rows open.

### Sources

Opened and read on 2026-12-06, see [TO-VERIFY.md](TO-VERIFY.md):

- NASA Systems Engineering Handbook, NASA/SP-2016-6105 Rev 2. NTRS record: <https://ntrs.nasa.gov/citations/20170001761>. PDF: <https://ntrs.nasa.gov/api/citations/20170001761/downloads/20170001761.pdf>. The four verification methods are defined in section 5.3, in the box "Methods of Verification", also on the web: <https://www.nasa.gov/reference/5-3-product-verification/>. Appendix C, "How to Write a Good Requirement": <https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/>. All appendices, including Appendix D, "Requirements Verification Matrix": <https://www.nasa.gov/reference/system-engineering-handbook-appendix/>

Not opened, the host could not be reached:

- NPR 7123.1, NASA Systems Engineering Processes and Requirements. The handbook names it throughout as the document it supports. Its revision letter was seen only in a search result, which showed revision D, effective 2023-07-05. A copy hosted by NASA Langley: <https://explorers.larc.nasa.gov/APSMEX25/SMEX/pdf_files/NASA02_NPR_7123_1D.pdf>. Nothing in this lesson depends on the revision.

Used directly:

- [MISSION.md](../MISSION.md) and [AIRCRAFT.md](../AIRCRAFT.md) for every requirement and camera number.
