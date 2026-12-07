# Module 11: Autonomous systems in South American forests

Two weeks. Six sessions of 90 minutes.

**The gap this module closes:** you can build and fly a survey aircraft. You do not yet know who uses aircraft like it in the Amazon basin and the forests around it, for what, under whose rules, and where your own skills would fit.

## What kind of module this is

This is the one module that is mostly analysis, not hardware. It is a sourced survey of a field, written for an engineer who may one day be asked to work in it.

Three things follow from that:

- **Every claim about a state, a force or an organization names its source.** Most of those sources could only be read as search summaries when this module was written (see [TO-VERIFY.md](TO-VERIFY.md)). So every build task includes the step "open the source and confirm". You are the checker.
- **Security and military uses are described, never taught.** Lesson 2 says who is publicly reported to do what. Nothing in this module explains how to conduct a military or police operation, how to target anything, how to carry or release a payload other than a camera, how to avoid being detected, or how to watch people. The hands-on work stays civil and environmental.
- **Bench time is data, code and one ground measurement.** The "bench demo" in each lesson is a guided reading or a data exercise with a result you can count. Lesson 3 has one measurement with the aircraft on the ground, props off. There is no flight in this module.

## Outcome

At the end you can:

- Describe, from public sources, how uncrewed and autonomous systems are used in South American forests for environmental, security and military purposes, and say how sure you are of each statement.
- Place each use on the monitoring stack (satellite, aircraft, ground sensor, patrol) and say what each layer can and cannot see.
- Turn one environmental use into numbered engineering requirements and check each one against what you have built and measured in this course.
- Name the ways a jungle site defeats equipment that works on the Charles River, and which module addresses each.
- State the questions about dual use, consent, data and law that you would have to answer before taking work in this area, and who can answer each one.

## What gets built

**A sourced field file and one realistic proposal**, kept in `build-record/mission/jungle/`:

1. A one page map of who monitors what, every source opened and dated (Lesson 1).
2. A three country comparison table of publicly reported programs, with a confidence mark on every row (Lesson 2).
3. A requirements table (JR-1 to JR-12) for one environmental use, with a compliance matrix against your own aircraft, your Module 8 design, your Module 9 mesh and your Module 10 autonomy (Build Session A).
4. A failure mode table for that concept, with one row measured by you (Lesson 3).
5. A written position on one real dilemma, a personal checklist, and an export control reading sheet (Lesson 4).
6. A fault hunt record, and the module capstone: a two page brief proposing one small pilot (Build Session B).

## State at the start

Modules 0 to 7 are done: the aircraft has flown the reed survey and the build record holds your measured hover time, GPS scatter, coverage report and field report. Modules 8, 9 and 10 are done or in progress: you have a fixed wing design sheet (Module 8), mesh range measurements (Module 9) and simulator results for navigation without GPS (Module 10). If one of those modules is not finished, mark its column "not yet measured" in Build Session A. Do not fill it with guesses.

## Session order

| Session | File | What you do |
| --- | --- | --- |
| 1 | [Lesson 1: Who watches the forest](lesson-1-monitoring-stack.md) | The monitoring stack from satellite to aircraft to ground sensor. Pixel arithmetic for a clearing. A sourced one page map of who monitors what |
| 2 | [Lesson 2: Security, military and non-state uses](lesson-2-security-and-military.md) | What is publicly reported, and how sure anyone can be. Reconcile four published counts. A three country table with confidence marks |
| 3 | [Build Session A](build-session-a.md) | Turn "check a satellite alert along a river reach with no network" into requirements JR-1 to JR-12 and test each against what you have built |
| 4 | [Lesson 3: Why jungle breaks things](lesson-3-why-jungle-breaks-things.md) | Canopy, water and heat, distance, no network. GPS under trees against open sky, measured. A failure mode table |
| 5 | [Lesson 4: Dual use, consent, data and law](lesson-4-dual-use-consent-law.md) | Who else can use the same aircraft and the same data. Export control read at the source. A written position and a personal checklist |
| 6 | [Build Session B](build-session-b.md) | **Fault hunt** on a briefing with planted errors, then the capstone: a two page brief for one small pilot |

Each lesson has a tutor prompt in [tutor/](tutor/). Paste it into an AI assistant for the Predict and explain step.

## Mission requirements this module uses

No requirement in MISSION.md changes. This module reuses them as the yardstick.

| ID | How |
| --- | --- |
| MR-2, MR-3, MR-5 | Build Session A: ground sample distance, height and overlap set how much river one flight covers |
| MR-4, MR-7 | Build Session A: the area and time limits decide how many flights a reach takes |
| MR-6 | Lesson 3: you repeat the Module 2 GPS scatter test under trees and compare |
| MR-9, MR-11 | Build Session A and Lesson 4: aircraft in sight at all times, and the law of the place you fly |
| MR-10 | Lesson 4: wildlife limits become wildlife, people and consent limits |
| MR-12 | Build Session B: your Charles River map, patch table and report are the evidence in the brief |

## You need

- A laptop with Python 3 and `pytest`, and a web browser. A translation tool in the browser helps: many sources are in Portuguese or Spanish.
- Your build record from Modules 2 to 7, and your design sheet, range log and simulator results from Modules 8, 9 and 10.
- For Lesson 3 only: the aircraft, props off, one charged battery, the laptop with the ground station, and two places you may stand it on the ground for ten minutes: one with open sky and one under dense evergreen trees. Use ground you have permission to be on.
- A printer or a PDF viewer for the two page brief.

## Parts and cost

**Nothing new to buy. New spending for this module: $0.** See [parts.md](parts.md).

## Code in this module

| Folder | What | Tests |
| --- | --- | --- |
| [code/jungle_reqs/](code/README.md) | `coverage.py` (river corridor coverage and endurance arithmetic), `detect.py` (pixels across a clearing), `rates.py` (put published counts on one scale), `reveal.py` (fault hunt answer key) | `python3 -m pytest -q` in `code/`. 33 pass, 1 learner exercise skipped |

Standard library only. Everything runs on a laptop.

## How it is graded

There are no scores. The module is done when all of these exist in `build-record/mission/jungle/`, each meeting the definition of done in its session:

1. **Monitoring map.** One page, at least 10 rows, every row with a source you opened, its publication date and the date you opened it. No row without a date.
2. **Three country table.** At least 4 rows per country, a confidence mark on every row from the stated rubric, at least 2 rows marked contested with both accounts cited.
3. **Requirements and compliance.** JR-1 to JR-12, each with a number or a yes or no test. A compliance matrix in which every cell points to a file in your build record or says "unproven". `LEARNER=1 python3 -m pytest -q` passes.
4. **Failure modes.** At least 12 rows covering all four stress groups, and your own measured ratio of GPS scatter under trees to GPS scatter in the open.
5. **Position and checklist.** A position of 300 to 400 words citing at least 3 sources, one of which disagrees with you. A checklist of at least 12 questions, each with who can answer it. The export control sheet with six phrases copied from the regulations.
6. **Fault hunt.** At least 6 of the 8 planted faults found before the reveal, each with the check that exposes it.
7. **Capstone brief.** Two pages. Every capability claim is tagged "demonstrated" with a build record file, or "unproven".

## Other files

- [parts.md](parts.md): new parts for this module (none) and what you reuse.
- [PHOTOS-NEEDED.md](PHOTOS-NEEDED.md): the photos and screenshots to take.
- [TO-VERIFY.md](TO-VERIFY.md): what was read at its source on 2026-12-07, and what was read only as a search summary.
- [quiz-area.json](quiz-area.json): the placement quiz area for this module.
- [fault-hunt/briefing.md](fault-hunt/briefing.md): the briefing with planted errors for Build Session B.
