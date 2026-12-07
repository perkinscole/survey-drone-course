# Module 11, Build Session B: fault hunt on a briefing, and the capstone brief

**This is the module's fault hunt.** The faults are in a document, not in a harness. You find each one by checking it against a source, a file in your build record or a calculation. Then you write the module capstone: a two page brief that proposes one small pilot and says honestly what you have and have not demonstrated.

**Goal:** catch an unsourced claim, a misattributed program and a requirement that breaks physics before they reach a reader, and produce a brief that would survive the same check.

**Serves:** MR-12 (your Charles River results are the evidence), and JR-1 to JR-12.

**You need:**

- Laptop with Python 3 and a web browser
- [fault-hunt/briefing.md](fault-hunt/briefing.md) and `code/jungle_reqs/reveal.py`
- Everything in `build-record/mission/jungle/` from Lessons 1 to 4 and Build Session A
- Your Module 6 field report, stitched map and patch table, and your Module 7 verification matrix

> **No power and no flight in this session.** Nothing is connected to a battery.

**Rule for the hunt.** Do not run `reveal.py --reveal` until your findings table is complete. Do not skim for things that "sound wrong". A fault counts only if you can name the check that exposes it.

## 1. On the job (3 min)

A two page brief reaches a foundation's technical reviewer. It has one number with no source and one flight plan that cannot be flown. The reviewer finds both in ten minutes and assumes the other twenty statements are no better. Proposals in this field are read by people who have been to the forest and by people who know the law. One planted error of your own, left in, costs the whole document.

## 2. Build task (70 min)

![Three kinds of check](diagrams/bsb-fault-map.svg)

### Part 1: the fault hunt (35 min)

1. Run `python3 code/jungle_reqs/reveal.py` from the module folder. It tells you how many faults are planted and nothing else.
2. **Predict**, in writing: of the planted faults, how many will be errors of fact, how many will break arithmetic from earlier modules, and how many will break a course rule or a legal point?
3. Open `fault-hunt/briefing.md`. It has 12 numbered paragraphs. Keep a table in `build-record/test-cards/briefing-fault-hunt.md`:

| Paragraph | Statement in doubt | Kind of check | What I checked it against | Verdict | Minutes |
| --- | --- | --- | --- | --- | --- |

4. Work through every paragraph, sound or not, with the check that fits:

   - **Source check.** Does the statement appear in your monitoring map or your three country table? Does it name the right organization? Does it carry a date? If the statement has a number, is there a source for that number at all?
   - **Arithmetic check.** Redo the number by hand, then with `coverage.py`. Use the camera and speed values in AIRCRAFT.md and the limits in MISSION.md.
   - **Rule check.** Hold the statement against MR-9, MR-10, MR-11, JR-9 and your Lesson 4 reading sheet.

5. For a paragraph you judge sound, write "sound" and the check that passed. A sound verdict needs a check too.
6. When the table has a verdict for all 12 paragraphs, reveal:

```
python3 code/jungle_reqs/reveal.py --reveal
```

7. Mark each planted fault found or missed. For each one you missed, write which check would have caught it and why you did not run it. For any paragraph you flagged that is not in the key, decide whether you found a real weakness the author missed. If so, write it at the end of your table: the course builder wants to know.

### Part 2: the capstone brief (35 min)

Write `build-record/mission/jungle/pilot-brief.md`. Two pages when printed, no more.

**Choose the reader.** Pick one type of environmental organization from your monitoring map and write for it. Do not name a real organization as if it had asked you. Good choices: a river or watershed group that already receives satellite alerts, a protected area manager, a university field station. Say in the first line which type you chose and why.

**Choose the pilot.** One small, realistic pilot. Small means it could be done by you, with the aircraft you have, in a place you may legally fly. The strongest choice is a pilot **at home** that proves a method a forest group could later adopt: for example, checking a list of "alert" points along a reach of the Charles within a set number of days and reporting what is there, with the network turned off. A pilot abroad is allowed as a later phase, and only with every item of your Lesson 4 checklist shown as open.

**Use this structure:**

| Section | Content | Length |
| --- | --- | --- |
| 1. The need | What the reader does now, at which layer of the stack, and the gap. Two sources from your monitoring map, with dates | 5 lines |
| 2. The pilot | One sentence that a stranger could repeat. Site, duration, number of flights, what is delivered | 6 lines |
| 3. Requirements | Four to six rows taken from JR-1 to JR-12, with values | Table |
| 4. What is demonstrated | Each claim with the file in your build record that proves it and the measured number: your Charles River coverage, GSD, position error, flight time, patch table and ground check | Table |
| 5. What is unproven | Taken from "What this concept still needs" and your top three failure modes. At least four items. Include heat and humidity, operation with no network, and anything outside your sight | List |
| 6. People, data and law | Who decides, who holds the data, which rules apply, and the questions from your checklist that are still open. One line stating that a qualified person will check export rules before anything leaves the United States | 6 lines |
| 7. Cost and time | Hours and dollars for the pilot. New parts: none, unless you can justify one | 3 lines |
| 8. Sources | Every source cited, with the date you opened it | List |

**Then hunt your own brief.** Run the three checks from Part 1 on every sentence of it. Tag each capability claim in the margin: **D** (demonstrated, with a file), **C** (calculated) or **U** (unproven). Any sentence with a number and no source or file is rewritten or removed.

### Definition of done

- `briefing-fault-hunt.md` has **12 rows**, one per paragraph, each with a check and a verdict, written before the reveal.
- You found **at least 6 of the 8** planted faults before the reveal. Every missed fault has a line on which check would have caught it.
- `pilot-brief.md` is **two pages or less** and has all eight sections.
- **Every capability claim carries a D, C or U tag**, and every D names a file that exists in your build record. Section 5 has **at least 4** unproven items.
- The brief contains **no number without a source or a file**, names no real organization as a customer, proposes no flight out of your sight, over people or among trees, and says nothing about weapons, targeting or watching people.
- `python3 -m pytest -q` in `code/` still passes.

## 3. Predict and explain (10 min)

Compare your prediction of the three kinds of fault with the key. Which kind did you find fastest, and which did you miss? Write one sentence on what that says about how you read.

Then give the tutor your brief and let it play the reviewer. It will pick the three weakest sentences. For each, either show the file that supports it or change the tag to U. Use [tutor/lesson-4.md](tutor/lesson-4.md), and tell the tutor you are reporting Build Session B.

## 4. Industry note (5 min)

Proposals and technical reports go through an independent check before they leave: a "red team" review for a proposal, a technical review board for a report. NASA's Systems Engineering Handbook describes technical reviews in which people outside the team test the claims against the evidence. Newsrooms have a similar role, the fact checker, who marks every checkable statement in a draft and finds its source.

One way it could be better: reviewers are usually given the finished text, and they check what is there. They seldom get the list of what the author is unsure about. Sending your D, C and U tags with the brief tells the reviewer where to push, and tells the reader you already know your weak points.

## 5. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): faults found out of 8, the one you missed and why, and the one sentence that describes your pilot. One image: the first page of the brief.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).
- This closes Module 11. Check the seven items under "How it is graded" in the [module README](README.md).

### Sources

- [MISSION.md](../MISSION.md) and [AIRCRAFT.md](../AIRCRAFT.md) (the requirements and camera numbers the arithmetic checks use)
- Lessons 1 to 4 of this module and their source lists (every factual statement in the briefing is taken from them, or is a planted error)
- [NASA Systems Engineering Handbook](https://www.nasa.gov/reference/systems-engineering-handbook/) (technical reviews)

The briefing's sound paragraphs repeat statements that were read as search summaries on 2026-12-07. They are sound against the lessons. They are confirmed only when you have opened the sources, as in Lessons 1 and 2. See [TO-VERIFY.md](TO-VERIFY.md).
