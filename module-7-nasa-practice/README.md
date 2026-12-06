# Module 7. Stretch: NASA practice

Weeks 13 to 16. Optional. Take it after the survey is flown and the field report is written.

**Outcome:** you can apply space-grade engineering methods to a small aircraft, and say honestly where they fit and where they do not.

**What gets built:** a verification package for the aircraft, and the payload software rebuilt on NASA's open-source F Prime framework, running on the Raspberry Pi 4.

The verification package is five things in `build-record/`:

1. Requirements as "shall" statements, with derived system requirements (Week 13)
2. A verification matrix with evidence, and a review record (Week 13)
3. A failure analysis table and a fault tree, with tested mitigations (Week 14)
4. A harness inspection record with findings, rework and pull-test evidence (Week 15)
5. Unit test output and a comparison of the F Prime payload against the Python logger (Week 16)

## Where you start

The course is done. The aircraft has flown, the survey is complete, the build record is complete. The payload logger is the Python package in `module-2-sensing-payloads/code/payload_logger/`. The learner-built harness is W2, W3 and W8. W5 is retired: the Remote ID module is stand-alone.

## Session order

This module is four weeks, 12 sessions. Each week is one lesson followed by two build sessions.

| Week | Session | File | Special |
| --- | --- | --- | --- |
| 13 | Lesson 1: Requirements and the verification matrix | [lesson-1-requirements-verification.md](lesson-1-requirements-verification.md) | |
| 13 | Build Session 1A: Closing the gaps | [build-session-1a.md](build-session-1a.md) | Uses SITL for one row |
| 13 | Build Session 1B: The verification review | [build-session-1b.md](build-session-1b.md) | Tutor plays the review board |
| 14 | Lesson 2: Failure analysis | [lesson-2-failure-analysis.md](lesson-2-failure-analysis.md) | |
| 14 | Build Session 2A: Proving the mitigations in SITL | [build-session-2a.md](build-session-2a.md) | **Simulator session** |
| 14 | Build Session 2B: Fault hunt | [build-session-2b.md](build-session-2b.md) | **Fault hunt** |
| 15 | Lesson 3: Inspecting your harness against a workmanship standard | [lesson-3-workmanship-inspection.md](lesson-3-workmanship-inspection.md) | |
| 15 | Build Session 3A: Inspecting W2 and W8, and pull-test evidence | [build-session-3a.md](build-session-3a.md) | |
| 15 | Build Session 3B: Rework, reinspection and return to service | [build-session-3b.md](build-session-3b.md) | |
| 16 | Lesson 4: Flight software on F Prime | [lesson-4-flight-software-fprime.md](lesson-4-flight-software-fprime.md) | |
| 16 | Build Session 4A: A deployment against the simulator | [build-session-4a.md](build-session-4a.md) | **Simulator session** |
| 16 | Build Session 4B: On the Pi, with the camera, against the Python logger | [build-session-4b.md](build-session-4b.md) | |

Nothing flies in this module. Every powered session is props off.

Week 16 is the heaviest. Sessions 4A and 4B each ask for new components that were designed but not built by the course author. Plan for one or two extra sessions.

## Tutor prompts

| Prompt | Use it in |
| --- | --- |
| [tutor/lesson-1.md](tutor/lesson-1.md) | Lesson 1, Session 1A |
| [tutor/review-board.md](tutor/review-board.md) | Session 1B. It plays the review board |
| [tutor/lesson-2.md](tutor/lesson-2.md) | Lesson 2, Sessions 2A and 2B |
| [tutor/lesson-3.md](tutor/lesson-3.md) | Lesson 3, Sessions 3A and 3B |
| [tutor/lesson-4.md](tutor/lesson-4.md) | Lesson 4, Sessions 4A and 4B |

## Templates

Copy these into `build-record/`. Do not fill them in here.

| File | Used in |
| --- | --- |
| [templates/requirements.csv](templates/requirements.csv) | Lesson 1. MR-1 to MR-12 pre-filled, a few worked "shall" rewrites |
| [templates/verification-matrix.csv](templates/verification-matrix.csv) | Lesson 1. Proposed methods for the MR rows, evidence columns blank |
| [templates/review-agenda.md](templates/review-agenda.md) | Session 1B |
| [templates/fmea.csv](templates/fmea.csv) | Lesson 2. Six worked rows |
| [templates/harness-inspection-findings.md](templates/harness-inspection-findings.md) | Lesson 3, Sessions 3A and 3B |

## Code

See [code/README.md](code/README.md). In short:

- `code/fprime/`: one F Prime component, `DistanceTrigger`, with model, implementation and 7 unit tests. **Built and tested** against F Prime v4.4.2 on a Linux laptop-class machine. Not run on a Raspberry Pi.
- `code/tools/`: `check_matrix.py`, `fault_draw.py`, `compare_logs.py`, `camera_helper.py`, each with tests.

## Tools and parts needed

Nothing new to buy if Modules 1 to 6 are complete, except a loupe and locking pliers if you cannot borrow them (about $20, listed in PARTS.md under "Use what you own").

- The aircraft, both batteries, the smoke stopper, transmitter, laptop with ground station and SITL
- Bench scale, tape measure (30 m or longer), steel ruler, two stakes
- 10x loupe or USB microscope, bright lamp, white card
- The Module 1 crimp tool, with spare terminals of each type on W2, W3 and W8, spare wire, heat shrink, ties, edge protection
- The Module 3 thrust stand load cell, HX711 and Pico, a bench clamp, locking pliers
- Safety glasses, multimeter, masking tape
- Laptop with about 5 GB free for F Prime. For Session 4B: clang and lld
- A helper for 70 minutes in Session 2B, if you can get one

Downloads, all free: NASA-STD-8739.4 (Revision A with Change 4), the NASA Systems Engineering Handbook, F Prime, the MAVLink C headers.

## About the sources

The module was first written without access to nasa.gov, ardupilot.org or mavlink.io. On 2026-12-06 the sources were opened and the lessons corrected against them:

- **F Prime** facts come from the v4.4.2 repository itself (still the newest release on 2026-12-06) and from building the starter code and running its unit tests again that day.
- **NASA-STD-8739.4A Change 4, NASA-STD-8739.6B, the Systems Engineering Handbook (NASA/SP-2016-6105 Rev 2) and GSFC-HDBK-8004** were downloaded and read. Clause, table and appendix numbers in the lessons come from those copies.
- **Not opened**, because the hosts could not be reached: NPR 7123.1, the Fault Tree Handbook, the Software Engineering Handbook site, the workmanship pictorial reference and the F Prime website. No number, limit or procedure in this module depends on them. [TO-VERIFY.md](TO-VERIFY.md) lists every item and its status.

When you cite a document in your own verification package, open your copy and check the revision on its cover first. A package that cites a standard its author has not read is a finding.

## Definition of done for the module

- `check_matrix.py` reports 0 errors on your matrix, and every row is `pass`, `fail` with a cause, `waived` with a name, or `open` with a date.
- A signed review record exists, and every request for action has an answer.
- The FMEA has 16 rows or more. Every row with severity 5 or risk 10 or more has a proving test that was run. The fault hunt table shows which detection claims held.
- The harness inspection record shows zero open findings, with pull-test numbers for each crimp type, and the aircraft passed its return-to-service checks.
- `fprime-util check` passes 8 tests on your `DistanceTrigger`. The F Prime deployment has taken a photo on the Pi on command from the laptop, and one walk test is logged by both loggers with photo counts within 1.
- The build record says which logger is the flight configuration.

## Other files

- [PHOTOS-NEEDED.md](PHOTOS-NEEDED.md): the shot list for the build record and videos.
- [TO-VERIFY.md](TO-VERIFY.md): what was checked against its source, what was corrected, and what could not be checked.
