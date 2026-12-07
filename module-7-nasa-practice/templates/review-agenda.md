# Verification review agenda

A one-person version of a technical review. The tutor prompt in `tutor/review-board.md` plays the board. Copy this file to `build-record/reviews/verification-review-YYYY-MM-DD.md`.

Time: 70 minutes.

## Entrance check (10 min, before the board starts)

The review does not start until every box is ticked. An unticked box is a reason to postpone, not to explain.

- [ ] `requirements.csv` has a "shall" statement for every row and no TODO left.
- [ ] `verification-matrix.csv` passes `check_matrix.py` with no errors, or each remaining gap is on the open items list below with a date.
- [ ] Every evidence entry is a file that exists in `build-record/`.
- [ ] The weight statement, the thrust test result and one survey flight log are open on the screen.
- [ ] MR-3 and MR-10 show the date of your last site walk and what you saw.

## Agenda

| Min | Item | What the board gets |
| --- | --- | --- |
| 5 | Mission and changes since Module 0 | The research question and what changed |
| 15 | Requirements walk | Each mission requirement and its children, read aloud |
| 25 | Verification walk | For each requirement: method, evidence, result against the number |
| 10 | Failed, waived and open items | Each with an owner, a date and a reason |
| 5 | Board caucus | The board states its findings |

## Success criteria

The board answers each with yes, no, or yes with actions.

1. Every requirement can be verified as written.
2. Every child requirement traces to a parent, and every parent has what it needs below it.
3. Each verification method fits the requirement, and no requirement is verified only by assertion.
4. Each result marked pass has evidence a stranger could find and read.
5. Open items are few enough, and understood well enough, to fly the next survey.

## Requests for action

The board writes these. You do not argue them in the review. You answer them afterward.

| RFA | Requirement | What the board asked | Owner | Due | Answer | Closed on |
| --- | --- | --- | --- | --- | --- | --- |
| RFA-1 |  |  |  |  |  |  |

## Outcome

- [ ] Pass
- [ ] Pass with actions (list the RFA numbers)
- [ ] Not passed. Date of the next review:

Signed (you):

Date:
