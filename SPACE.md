# Space track: start here

This is the main track of the course. It teaches the physics, rocketry, radio and operations ideas behind rockets, satellites and rovers, at the level where you can read an equation term by term, predict a number with it and check that number yourself.

**The goal behind it:** an A&P certificate first, then a job at a company that builds rockets or satellites. The A&P program teaches you the hands-on side: structures, wiring, powerplants, inspection and paperwork. This track adds the part an A&P program does not cover: orbits, propulsion maths, radio links and how spacecraft are operated. Together with a computer science degree, that is the background this track is aiming at.

The aircraft track (Modules 0 to 11) is still here and unchanged. It is the second track. Its wiring, build quality and test modules overlap most with A&P work.

## The four modules

Two weeks each, three sessions of 90 minutes a week. Take them in order.

| Order | Module | What you end up with | Parts (estimate) |
| --- | --- | --- | --- |
| 1 | [Space 1: Physics from the ground up to orbits](space-1-physics-orbits/README.md) | A measured value of g, your own orbit simulator, transfer and rocket equation functions, and a Space Station pass you predicted and timed | About $34 |
| 2 | [Space 2: Model rockets as engineering](space-2-model-rockets/README.md) | A flight simulator, a rocket of your own design that carries an altimeter, and a flight report. Then the capstone: clusters, staging and a ten motor multi-stage rocket | About $213, plus about $383 for the capstone |
| 3 | [Space 3: Communication, from Bluetooth to satellites](space-3-comms-satellites/README.md) | A link budget calculator, a three node Meshtastic mesh, an antenna you cut yourself, and a weather image decoded from a satellite pass | About $178 |
| 4 | [Space 4: A rover you cannot see](space-4-rover/README.md) | A four wheel rover you operate out of sight through command sequences, a delayed link, fault monitors and a safe mode | About $174 |

**Total: about $600, or about $980 with the rocket capstone. Every price is an estimate.** Each module's `parts.md` lists what you may already own. If you bought the Meshtastic radios for Module 9 of the aircraft track, Space 3 reuses them.

No calculus is needed anywhere. Where calculus would appear, you write a small time step in Python.

## How each lesson works

Same layout as the rest of the course: On the job, Concept, Bench demo, Build task, Predict and explain, Industry note, Log entry.

Three things are added in this track:

- **Picture it.** Every lesson has one physical picture for its main equation, with each part of the picture matched to a term. It ends with "Where the picture breaks", because every picture is wrong somewhere.
- **Videos.** Most lessons list one or more YouTube videos. They were picked from search results by title and channel. Nobody played them while writing the course, so treat them as suggestions.
- **A tutor prompt.** Each lesson has one in its module's `tutor/` folder. It asks you three questions and asks for your own picture of the idea.

## Safety limits for this track

- **Rockets.** Only commercially made, certified motors, used exactly as the maker's instructions say. Nothing in this course covers making or changing a motor, propellant or igniter. Every flight follows the NAR Model Rocket Safety Code and is flown at a club launch. Clusters and multi-stage rockets are flown only after the club's range safety officer has reviewed the design. Space 2 states the limits and where each was read.
- **Radio.** Satellite work is receive only. Transmitting to a satellite needs an amateur radio license, so nothing here does it. The Meshtastic radios are unlicensed and used as shipped.
- **Rover.** AA cells and a USB power bank. No lithium packs.
- [SAFETY.md](SAFETY.md) still applies to anything with power.

## Before you trust it

The space track was written on 2026-12-08. None of it has run on real hardware. No rocket was flown, no satellite was received and no rover was built while writing it. The code has tests and they pass, which shows the maths is consistent with itself, not that it matches the world. That comparison is your job, and each module is built around it.

Most seller, club and regulator pages could not be opened from the authoring network and were read as search summaries. Each module's `TO-VERIFY.md` lists what was read at the source and what was not. [VERIFY-FIRST.md](VERIFY-FIRST.md) has the short list of items that matter for safety or money.

## Records

- [PROGRESS.md](PROGRESS.md): one row per session.
- [BUILD_LOG.md](BUILD_LOG.md): one line and one photo per lesson.
- `build-record/`: your design sheets, flight cards, reception reports and mission reports. Each module's README names the folder and file for every record.
