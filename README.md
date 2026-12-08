# Rockets, satellites and aircraft: a hands-on course

This course has two tracks.

- **Space track (the main one).** Physics up to orbits, model rockets as engineering, radio from Bluetooth to satellites, and a rover you operate out of sight. Start at [SPACE.md](SPACE.md).
- **Aircraft track.** Build, wire, test and fly one survey aircraft, then design, mesh radio, forest autonomy and applications. Everything below this line describes it.

The space track was added on 2026-12-08, after the goal changed to an A&P certificate followed by rocket or satellite work. Nothing in the aircraft track was removed.

## Aircraft track

A course in how small aircraft are built, wired, controlled, tested and designed. The first 12 weeks build one aircraft and fly one survey with it: a map of invasive reed (Phragmites) on a stretch of Charles River marsh. The modules after that use the same aircraft to teach aircraft design, radio mesh networks, flight through forests, and how these systems are used in South American jungle.

This repository was built from the course spec "Building Machines That Sense, Decide and Move".

## Start here (aircraft track)

1. Read [MISSION.md](MISSION.md). It holds the research question and the mission requirements every build task points back to. The mission in it is **chosen**. You need nobody's sign-off to start. The only permission you need up front is from the owner of the launch spot.
2. Read [AIRCRAFT.md](AIRCRAFT.md). It defines the aircraft, the names of its parts and wires, and the numbers the lessons use.
3. Approve [PARTS.md](PARTS.md) before you order anything.
4. Read [SAFETY.md](SAFETY.md). Every lesson with power or flight starts with its short check.
5. Read [VERIFY-FIRST.md](VERIFY-FIRST.md). It says what was checked against official sources, what was not, and which lesson steps cover the gaps.
6. Do [Module 0](module-0-setup/README.md).

## Before you trust this course

On 2026-12-06 the course was checked against official sources and corrected: the regulations in the eCFR and FAA pages, the ArduPilot documentation and Copter 4.7.3 source code, Holybro and Raspberry Pi documentation, NASA standards, and the seller pages that could be opened.

Not everything could be checked. 40 of the 59 prices in [PARTS.md](PARTS.md) are estimates, as is every price for Modules 8 to 11, Massachusetts land rules were not read at the source, and no code has run on the real aircraft, a Raspberry Pi, a Meshtastic radio, a lidar or the ArduPilot simulator. Modules 8 to 11 were written on 2026-12-07 and most of their outside sources, including every source on South America, were read as search summaries only.

- [VERIFY-FIRST.md](VERIFY-FIRST.md) gives the counts by area, the open items that matter for safety or money, and the lesson step that covers each one by a measurement, a label read or a ground test.
- Each module has a `TO-VERIFY.md` with the full record. [faa-study/](faa-study/TO-VERIFY.md) has one too.
- **Do the measurement steps before you connect anything.** A pinout in a lesson is confirmed for the part the course names. The part in your hand may differ.

## Schedule

Three sessions a week, 90 minutes each. At least 60 minutes of each session is at the bench or in the field.

| Weeks | Module | What gets added to the aircraft |
| --- | --- | --- |
| 0 | [0. Diagnostic, bench and mission](module-0-setup/README.md) | Gap map, working bench, mission requirements |
| 1 to 2 | [1. Electricity and aerospace wiring](module-1-electricity-wiring/README.md) | Power distribution and wiring harness, built from your own drawing |
| 3 to 4 | [2. Sensing and payloads](module-2-sensing-payloads/README.md) | Payload (Pi, camera and logger) that logs position-stamped survey data, on a temporary plate |
| 5 to 6 | [3. Propulsion and airframe](module-3-propulsion-airframe/README.md) | Airframe, propulsion and payload pod, proven on a thrust stand and a load test |
| 7 to 8 | [4. Flight control and autonomy](module-4-flight-control-autonomy/README.md) | Autonomous survey mission in simulation, then short test flights |
| 9 to 10 | [5. Build quality and test](module-5-build-quality-test/README.md) | Inspection-ready aircraft, build record, one improvement study |
| 11 to 12 | [6. Field mission and telling](module-6-field-mission/README.md) | The survey flown, data processed, field report, three videos |
| 13 to 16 | [7. Stretch: NASA practice](module-7-nasa-practice/README.md) | Verification package, payload software on F Prime |
| 17 to 18 | [8. Aircraft design](module-8-aircraft-design/README.md) | No new hardware on the aircraft. A sizing library, a fixed wing design for the same camera, a hand-thrown glider built to your numbers, and a VTOL design on paper |
| 19 to 20 | [9. Radio and Meshtastic mesh](module-9-radio-mesh/README.md) | A Meshtastic relay node under the aircraft, in a three node mesh along the river |
| 21 to 22 | [10. Autonomy in forests](module-10-forest-autonomy/README.md) | A forward lidar rangefinder (wire W10) and obstacle avoidance, a forest flight simulator, and a classifier that finds reed in your photos |
| 23 to 24 | [11. Autonomous systems in South American forests](module-11-jungle-applications/README.md) | No hardware. A sourced survey of environmental, security and military uses, requirements for one environmental use, and a pilot proposal |

Each two-week module runs in this order: Lesson 1, Lesson 2, Build Session A, Lesson 3, Lesson 4, Build Session B. One build session in each module is a fault hunt. Module 0 is one setup session plus homework. Module 7 runs four weeks, and each week is one lesson followed by two build sessions. Modules 7 to 11 are independent of each other: take them in any order after Module 6, except that Module 11 draws on 8, 9 and 10.

Study for the FAA remote pilot exam runs alongside Modules 1 to 4. The plan is in [faa-study/](faa-study/README.md). Take the exam before Module 6.

The first outdoor flights are in Modules 4 and 5. They need the certificate too. If you do not hold it by then, those flights wait: you finish Modules 4 and 5 in the simulator and on the ground, and fly the test cards as soon as the certificate arrives, before Module 6. Passing the exam by the end of Week 6 avoids the wait.

## Files every lesson touches

- [PROGRESS.md](PROGRESS.md): one row per session. Fill it in at the end of each session.
- [BUILD_LOG.md](BUILD_LOG.md): one line and one photo per lesson. What broke and what fixed it.
- [build-record/](build-record/README.md): your drawings, inspection sign-offs, test cards and flight log. Module 0 sets it up.

## How a lesson is laid out

Every lesson has the same seven parts: On the job, Concept, Bench demo, Build task, Predict and explain, Industry note, Log entry. Each lesson has a tutor prompt in its module's `tutor/` folder. Paste it into an AI assistant to run the Predict and explain step and to review photos of your wiring.

## If you maintain this course

[AUTHORING.md](AUTHORING.md) holds the rules for writing or revising a module. When a lesson and [AIRCRAFT.md](AIRCRAFT.md) disagree, AIRCRAFT.md wins and the lesson gets fixed.

## Limits

- Civil research use only. Module 11 describes security and military uses from public sources so you understand the field. Nothing in the course teaches weapons, targeting or surveillance of people.
- No flight among trees or beyond line of sight. Module 10 teaches forest flight in simulation, on the bench and in an open field.
- Nothing above 24 V DC.
- No outdoor flight without the FAA certificate, registration, Remote ID and site permission.
- The wildlife limits in MR-10 of MISSION.md are applied on site before every flight and are never traded for better data.
