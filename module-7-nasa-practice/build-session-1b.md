# Module 7, Build Session 1B: The verification review

**Goal:** put your requirements and verification matrix in front of a review board that did not write them, and leave with a list of actions.

**Mission requirements served:** all of MR-1 to MR-12.

**You need**

- `build-record/verification/` with the requirements file, the matrix and the Session 1A results
- The aircraft and the printed or open build record on the bench. The board will ask to see things
- `templates/review-agenda.md`
- An AI assistant, with [tutor/review-board.md](tutor/review-board.md) ready to paste
- A phone or camera for evidence photos

No battery is connected in this session. If the board asks for a powered check, write it down as an action. Do not improvise it.

## 1. On the job (3 min)

At a design review for a survey aircraft, the builder presents twenty requirements, all green. A reviewer from another team picks one row at random and says "show me the file." The file is a flight log from an earlier airframe. Nineteen rows may be fine, but the board now has to check every one, and the review is rescheduled. Reviews exist to find that row before a client or an accident does.

## 2. Build task (70 min)

NASA's handbook (section 6.7, Technical Assessment) and NPR 7123.1 describe a series of technical reviews, each with **entrance criteria** (what must exist before the review may start) and **success criteria** (what the board must be able to say at the end). This session is a one-person version. An AI assistant plays the board. It has not seen your build, which is the point.

### Step 1. Entrance check (10 min)

1. Copy `templates/review-agenda.md` to `build-record/reviews/verification-review-YYYY-MM-DD.md`.
2. Go through the entrance checklist with the files open. Tick only what is true.
3. If a box cannot be ticked, either fix it in five minutes or postpone the review to the next session and use this one to fix it. A review held without its entrance criteria produces actions you already knew about.

### Step 2. Brief the board (5 min)

1. Paste `tutor/review-board.md` into the assistant.
2. Paste the full text of `requirements.csv` and `verification-matrix.csv`.
3. Give it the mission in three sentences and the aircraft in three sentences. Nothing else. Do not explain your rows in advance.

### Step 3. Requirements walk (15 min)

The board picks requirements and challenges the wording. For each challenge:

1. Read the "shall" statement aloud exactly as written.
2. Answer the question asked. If the answer is "it is in my head, not in the text", that is a finding. Say so.
3. The board writes a request for action (RFA) or moves on. Copy each RFA into the agenda file as it is issued.

### Step 4. Verification walk (25 min)

The board picks rows. Expect it to pick rows marked pass. For each:

1. State the method and why it fits.
2. **Produce the evidence.** Open the file. Read the number from it. If the evidence is a physical thing (the registration mark for MR-11, a label, the scale), go to the aircraft, photograph it now and describe the photo to the board.
3. State the limitation, if the row has one.
4. If you cannot produce the evidence in two minutes, the row goes back to `open`. Change it in the CSV on the spot.

### Step 5. Open, failed and waived rows (10 min)

For each: who owns it (you, for every row, including the wildlife limits in MR-3.2 and MR-10), by what date, and what happens to the next survey flight if it is still open then.

### Step 6. Board findings and close (5 min)

1. Ask the board for its answer to each of the five success criteria in the agenda: yes, no, or yes with actions.
2. Mark the outcome box. Sign and date.
3. Run `check_matrix.py` once more. Rows you reopened during the review must not have broken the file.

**Definition of done**

- The review record exists in `build-record/reviews/` with the entrance checklist, every RFA, an outcome and your signature.
- **Every RFA has an owner and a due date.** Count them and write the count in PROGRESS.md.
- Every row the board could not get evidence for within two minutes is `open` in the matrix.
- `check_matrix.py` prints 0 errors.

A review that produces zero RFAs has not passed. It has not been held. Ask the board to sample five more rows.

## 3. Predict and explain (10 min)

Before Step 2, write in the review record: **which three rows do you expect the board to challenge hardest, and how many RFAs will it issue?** After Step 6, compare. The rows you did not expect are the ones your own reading can no longer see.

Then explain to the board, in your own words and without the file, how a single requirement of your choice traces from the mission need down to the evidence. The board prompt will ask for this.

## 4. Industry note (5 min)

NASA life-cycle reviews are held by a Standing Review Board, which the handbook's glossary defines as the board that conducts independent reviews of a program or project. The handbook (section 3.11.4.3) points to appendix G of NPR 7123.1 for suggested entrance and success criteria for each review type, and expects each project to adapt them. On a large project a review uses a formal Request for Action (RFA) process and can run over several weeks. The handbook says a small project might do the same review "in a few hours across a tabletop". A five-person company cannot convene an independent board, and so most hold no review at all, or hold one where the designer presents to people who helped design it.

**One improvement.** Independence is the part worth paying for, and it is cheap in small doses. Two small operators can review each other's packages for an afternoon each. A volunteer engineer from a local group can do it. An AI assistant, used as here, cannot inspect hardware and will accept a confident wrong answer, but it has two real properties of a good reviewer: it has not seen the build, and it has no reason to be kind. Treat its RFAs as questions to answer with evidence, not as verdicts.

## 5. Log entry (5 min)

- **BUILD_LOG.md:** one line. The RFA that stung most, and what you will do about it. Photo: one piece of physical evidence you photographed for the board.
- **PROGRESS.md:** outcome (pass, pass with actions, not passed), number of RFAs, number of rows reopened.

### Sources

Opened and read on 2026-12-06, see [TO-VERIFY.md](TO-VERIFY.md):

- NASA Systems Engineering Handbook, NASA/SP-2016-6105 Rev 2, sections 3.11.4.3 and 6.7 and the glossary in Appendix B: <https://ntrs.nasa.gov/citations/20170001761>. Section 6.7 on the web: <https://www.nasa.gov/reference/6-7-technical-assessment/>

Not opened, the host could not be reached:

- NPR 7123.1, NASA Systems Engineering Processes and Requirements. The handbook says its appendix G holds the entrance and success criteria. That appendix letter is from the handbook, which was written against an earlier revision than the current one. The five success criteria in this session's agenda are this course's own and are not copied from the NPR. Revision D copy hosted by NASA Langley: <https://explorers.larc.nasa.gov/APSMEX25/SMEX/pdf_files/NASA02_NPR_7123_1D.pdf>
