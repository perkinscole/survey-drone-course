# Survey Drone Course

A 12-week course in how small aircraft are built, wired, controlled and tested. You learn it by building one aircraft and flying one wildlife survey with it.

This repository was built from the course spec "Building Machines That Sense, Decide and Move".

## Start here

1. Read [MISSION.md](MISSION.md). It holds the research question and the mission requirements every build task points back to. The mission in it is a **placeholder** until a biologist confirms it.
2. Read [AIRCRAFT.md](AIRCRAFT.md). It defines the aircraft, the names of its parts and wires, and the numbers the lessons use.
3. Approve [PARTS.md](PARTS.md) before you order anything.
4. Read [SAFETY.md](SAFETY.md). Every lesson with power or flight starts with its short check.
5. Do [Module 0](module-0-setup/README.md).

## Schedule

Three sessions a week, 90 minutes each. At least 60 minutes of each session is at the bench or in the field.

| Weeks | Module | What gets added to the aircraft |
| --- | --- | --- |
| 0 | [0. Diagnostic, bench and mission](module-0-setup/README.md) | Gap map, working bench, mission requirements |
| 1 to 2 | [1. Electricity and aerospace wiring](module-1-electricity-wiring/README.md) | Power distribution and wiring harness, built from your own drawing |
| 3 to 4 | [2. Sensing and payloads](module-2-sensing-payloads/README.md) | Payload pod that logs position-stamped survey data |
| 5 to 6 | [3. Propulsion and airframe](module-3-propulsion-airframe/README.md) | Airframe and propulsion, proven on a thrust stand and a load test |
| 7 to 8 | [4. Flight control and autonomy](module-4-flight-control-autonomy/README.md) | Autonomous survey mission in simulation, then short test flights |
| 9 to 10 | [5. Build quality and test](module-5-build-quality-test/README.md) | Inspection-ready aircraft, build record, one improvement study |
| 11 to 12 | [6. Field mission and telling](module-6-field-mission/README.md) | The survey flown, data processed, field report, three videos |
| 13 to 16 | [7. Stretch: NASA practice](module-7-nasa-practice/README.md) | Verification package, payload software on F Prime |

Each two-week module runs in this order: Lesson 1, Lesson 2, Build Session A, Lesson 3, Lesson 4, Build Session B. One build session in each module is a fault hunt.

Study for the FAA remote pilot exam runs alongside Modules 1 to 4. The plan is in [faa-study/](faa-study/README.md). Take the exam before Module 6.

The first outdoor flights are in Modules 4 and 5. They need the certificate too. If you do not hold it by then, those flights wait: you finish Modules 4 and 5 in the simulator and on the ground, and fly the test cards as soon as the certificate arrives, before Module 6. Passing the exam by the end of Week 6 avoids the wait.

## Files every lesson touches

- [PROGRESS.md](PROGRESS.md): one row per session. Fill it in at the end of each session.
- [BUILD_LOG.md](BUILD_LOG.md): one line and one photo per lesson. What broke and what fixed it.
- `build-record/`: your drawings, inspection sign-offs, test cards and flight log. Module 0 creates it.

## How a lesson is laid out

Every lesson has the same seven parts: On the job, Concept, Bench demo, Build task, Predict and explain, Industry note, Log entry. Each lesson has a tutor prompt in its module's `tutor/` folder. Paste it into an AI assistant to run the Predict and explain step and to review photos of your wiring.

## Limits

- Civil research use only.
- Nothing above 24 V DC.
- No outdoor flight without the FAA certificate, registration, Remote ID and site permission.
- Wildlife limits in MISSION.md are never traded for better data.
