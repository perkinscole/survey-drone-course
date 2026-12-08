# Space 4: A rover you cannot see

Two weeks. Six sessions of 90 minutes, plus about four hours of preparation before Lesson 1 (soldering two header strips, building the deck, setting up the computer). Take it last in the space track. It uses the physics of [Space 1](../space-1-physics-orbits/README.md) for forces on a slope, and the radio ideas of [Space 3](../space-3-comms-satellites/README.md) for the link. It needs no part from any other module.

**The gap this module closes:** everything you have flown or launched so far, you watched. A planetary rover is run by people who cannot see it and cannot steer it. They write a plan, send it across minutes of delay on a slow link, and find out later what happened. This module has you build a small rover and operate it that way.

## Outcome

You can build, calibrate and operate a small autonomous ground vehicle through a command sequence, and explain every choice the way an operations engineer would. Concretely, at the end you can:

- Work out the force and wheel torque a slope demands, predict the steepest slope your rover climbs, and say which of three limits decides.
- Turn encoder ticks into a position by dead reckoning, measure the drift, and say which error grows fastest.
- Write a command sequence, validate it, run it in a simulator, and only then run it on hardware.
- Work out one-way light time and link time, and design a downlink that fits a byte budget.
- Run a full plan, uplink, execute, downlink cycle with the rover out of sight.
- Explain monitors, persistence and responses, and show your rover entering safe mode correctly on a fault you planted.
- Find a wiring, calibration or sequence fault from telemetry before touching the rover.

## What gets built

- **A four wheel rover** on a deck you cut yourself: four gearbox motors, two motor drivers, a Raspberry Pi, two wheel encoders, an ultrasonic distance sensor, a gyro and a power monitor. Motors on four AA NiMH cells, computer on a USB power bank.
- **A calibration record**: wheel diameter, track width, ticks per turn, top speed, turn scrub, steepest slope, all measured.
- **A sequence format and a simulator**, in Python, with tests. Every sequence runs in the simulator before it runs on the rover.
- **A delayed, slow link**: one-way delay and bit rate set in software at the ground end, over Wi-Fi, or over two Meshtastic nodes if you have them from Space 3.
- **On-board autonomy at an honest scale**: hazard stop, going around an obstacle to a waypoint, nine fault monitors and a safe mode.
- **A mission**: a traverse of three or more "sols" across a course you lay out, to a science target, planned only from the rover's own downlinked data, with a mission report.

## Real rovers in numbers

Every lesson compares your rover with these. Each figure was read at the source named on 2026-12-08.

| Figure | Value | Source |
| --- | --- | --- |
| One-way signal time, Earth to Mars | **4 to 24 minutes**: about 4 at closest approach (about 35 million miles), about 24 at the greatest distance (about 250 million miles). A JPL rover driver gives 4 to 22 minutes | NASA Goddard, "Space Communications: 7 Things You Need to Know"; NASA JPL podcast "How to Drive a Mars Rover" |
| Wheels | Six, all driven. Only the four corner wheels steer | NASA JPL podcast "How to Drive a Mars Rover" |
| Suspension | Rocker-bogie with a differential: passively keeps all six wheels on the ground on uneven terrain. The Mars Exploration Rovers were required to cross 20 cm obstacles and stay stable at 45 degrees of tilt | Harrington and Voorhees, NASA NTRS 20040084284 |
| Wheel size | Curiosity 50.8 cm (20 inches). Perseverance 52.6 cm (20.7 inches), narrower, skin almost 1 mm thicker, 48 gently curved treads in place of 24 chevrons | NASA, "Perseverance Mars Rover Gets Its Wheels and Air Brakes" |
| Driving pace | Curiosity with its auto-navigation: about 20 m per hour. Perseverance: up to about 120 m per hour, as forecast in 2021 | NASA, "Self-Driving Perseverance Mars Rover Takes the Wheel" |
| Longest single drive in this module's sources | 100.3 m in one sol (Curiosity, sol 547) | NASA, "Curiosity Adds Reverse Driving for Wheel Protection" |
| Power | A Multi-Mission Radioisotope Thermoelectric Generator gives about 110 W of electrical power at the start of a mission. It recharges batteries, and the team budgets every device against them each day | NASA, "Fueling of NASA's Mars 2020 Rover Power System Begins"; NASA, "Marking 13 Years on Mars" |
| Length of a sol | About 40 minutes longer than an Earth day | NASA JPL podcast "How to Drive a Mars Rover" |
| Fault protection on Curiosity | Over 1000 monitors and 39 responses in the flight software | Benowitz, NASA NTRS 20160005621 |

Your rover at full command covers in about one second what Perseverance covers in a minute. Speed is not what makes a rover hard.

## Session order

| Session | File | What you do |
| --- | --- | --- |
| 1 | [Lesson 1: What a rover is, and the mobility build](lesson-1-mobility.md) | Five problems every rover solves. Slope force and wheel torque. Wire four motors and two drivers, then measure speed, turn rate and the steepest slope |
| 2 | [Lesson 2: Sensing, and knowing where you are](lesson-2-odometry.md) | Encoders, dead reckoning and drift, the distance sensor, the gyro. Odometry in code with tests, calibration, a measured square and its closing error |
| 3 | [Build Session A](build-session-a.md) | The sequence format and the simulator. Sequences in simulation, then on a taped course. **Fault hunt**: a swapped motor wire, a wrong encoder scale, a unit slip |
| 4 | [Lesson 3: Operating across a delay](lesson-3-operations-delay.md) | Light time, bit rate, the planning cycle, telemetry design, the power budget per sol. A full cycle with the rover in another room |
| 5 | [Lesson 4: Autonomy and fault protection](lesson-4-autonomy-fault-protection.md) | Hazard stop, going around, waypoints, monitors, persistence, safe mode. A waypoint behind an unplanned obstacle, and safe mode on a planted fault |
| 6 | [Build Session B](build-session-b.md) | The mission: three or more sols to a science target, planned only from downlinked data, with a position fix and a mission report |

Each lesson has a tutor prompt in [tutor/](tutor/). Paste it into an AI assistant for the Predict and explain step. The Lesson 2 prompt also covers Build Session A, and the Lesson 4 prompt covers Build Session B.

## Before Lesson 1: preparation, about four hours

Do these over two evenings. They are not in the 90 minutes.

1. **Order the parts** in [parts.md](parts.md) and check each against the "check when you order" list.
2. **Set up the Raspberry Pi** from Raspberry Pi's own getting-started guide: write Raspberry Pi OS Lite to the card with Raspberry Pi Imager, with your Wi-Fi and SSH set in the Imager's settings. Log in from your laptop over SSH. Turn on I2C in `raspi-config` under Interface Options. Then:

```
sudo apt install -y git python3-gpiozero python3-lgpio python3-venv
python3 -m venv --system-site-packages ~/rover-venv
~/rover-venv/bin/pip install pytest adafruit-circuitpython-lsm6ds adafruit-circuitpython-ina219
```

   Copy this module's `code/` folder to the Pi. None of these commands could be run on a Pi while the module was written: see [TO-VERIFY.md](TO-VERIFY.md).
3. **Solder the header strips** onto both motor driver boards, long pins down, so each board plugs into the breadboard. If you have not soldered before, practice on the spare length of header first: heat the pad and the pin together for two seconds, feed solder to the joint and not to the iron, and look for a small shiny cone. Wear eye protection, work with a window open, and wash your hands after handling solder.
4. **Build the deck** from [the layout drawing](diagrams/l1-build-chassis-layout.svg): a 200 x 150 mm rectangle of 3 to 5 mm plywood or corrugated plastic, four motors fixed with two zip ties each through drilled holes and a pad of foam tape, wheels pressed on. Do not wire anything yet.
5. **Charge** the four NiMH cells in their own charger and the power bank from USB.
6. On your laptop, in `code/`: `python3 -m pytest -q`. Expected: **55 passed, 4 skipped**.

## You need

New parts are in [parts.md](parts.md): **about $174 for the rover, or about $202 if you also need a soldering iron.** Prices at Adafruit were read on 2026-12-08. Four lines are estimates.

Also:

- Laptop with Python 3.9 or newer and Wi-Fi, on the same network as the rover.
- A soldering iron and solder, for two header strips.
- A drill or a sharp awl, side cutters, a small screwdriver, a ruler, a 5 m tape measure, masking tape, a kitchen scale.
- A flat board about 1 m long for a ramp, and books to prop it.
- Clear floor about 4 m by 3 m. For the mission, a basement, a yard with short dry grass or a driveway.
- A hard box or bin to use as an obstacle, and a second one as a landmark.
- Optional: a Raspberry Pi camera, two Meshtastic nodes from Space 3, a USB power meter.

## Rules for the whole module

- **Simulate before you run.** No sequence goes to the rover until the same file has passed validation and finished in the simulator. The tools enforce this. Do not work around them.
- **Wheels off the ground** for the first power-up after any wiring change. Keep a block or a roll of tape under the deck for this.
- **Motor pack switch off** before you move a wire.
- **Two batteries, one ground.** The motors run from the NiMH pack. The computer runs from the power bank. Their minus sides are joined. Their plus sides never are.
- **Nothing above 24 V DC.** The highest voltage on this rover is the fresh NiMH pack at about 5.6 V.
- **No bare lithium cells.** A USB power bank is a finished product with its charging circuit inside, and you charge it from USB without handling a cell. NiMH AA cells go in a store-bought charger. A bare lithium polymer pack needs a balance charger and the fire precautions in [SAFETY.md](../SAFETY.md), and this rover gains nothing from one.
- **A 3.3 V computer.** No Raspberry Pi input pin may ever see 5 V. Lesson 2 says exactly which wires carry 5 V.
- **Out of sight means out of sight.** In Lesson 3, Lesson 4's last task and Build Session B you do not look at the rover between sending a plan and reading its downlink.
- The rover carries no camera pointed at people and tracks nobody. If you fit the optional camera, it photographs your course.

## Code in this module

| Folder | What | Tests |
| --- | --- | --- |
| [code/roverlab/](code/README.md) | Mobility arithmetic, odometry, the simulator, the sequence format, the executive, fault protection, telemetry packing, the link, light time and energy budgets, a ground route planner, the hardware driver | `python3 -m pytest -q` in `code/`: 55 pass, 4 skipped (your four exercises) |
| [code/tools/](code/README.md) | One command line tool per job: `mobility.py`, `checkout.py`, `square.py`, `run_sequence.py`, `plant_fault.py`, `lighttime.py`, `sol_budget.py`, `ground.py`, `rover_main.py`, `plan_route.py`, `sol_report.py` | Run by hand against the simulator on 2026-12-08 |

Standard library Python on the laptop. The Pi also needs `gpiozero` and two Adafruit sensor libraries. **None of the code has been run on a real rover.** [code/README.md](code/README.md) says exactly what was and was not tested, and each lesson checks one piece of hardware at a time before the software is trusted with it.

The ground route planner is adapted from the aircraft track's Module 10 grid planner.

## How this module is graded

No scores. The module is done when all of these are in `build-record/rover/`, each with its evidence:

1. **Mobility record.** `mobility.md`: mass, wheel diameter, track width, measured top speed in m/s, turn rate in degrees per second, and the steepest slope climbed in degrees beside your prediction and the limit that decided it.
2. **Wiring record.** `wiring.md`: every wire with its ID, color, and the pin at each end, matching the rover.
3. **Calibration and square.** `odometry.md`: ticks per turn counted, the measured distance for a 2 m command, the measured turn scrub, and three closing errors for the 4 m square.
4. **Taped course and faults.** `taped-course.md` and `fault-hunt.md`: reported against taped position at four corners, and five faults each with the evidence that came before the rover was touched.
5. **One cycle out of sight.** `sols/` from Lesson 3 with a plan, a timeline and a downlink of 200 bytes or less, at a one-way delay of 240 s or more and 100 bit/s or less, and `sol-budget.md` with measured power.
6. **Autonomy and safe mode.** `autonomy.md`: the rover within 0.20 m of a waypoint behind an obstacle it was not told about, without touching it, and a safe mode entry within 2 seconds of a planted fault, a rejected sequence, and a clean RESUME.
7. **Mission report.** `mission-report.md`: three or more sols, planned against actual path, bytes up and down, faults handled, and the final navigation error by tape measure.

## Why this matters for the work you want

- **The A&P certificate is earned on skills, not on reading.** 14 CFR 65.79 requires an oral and a practical test on the knowledge, risk management and skill elements of the Aviation Mechanic General, Airframe and Powerplant Airman Certification Standards. This module is practice at the habits those tests look for in any system: follow a drawing, make a connection, inspect it, measure it, and write down what you did. It does not count toward the 18 or 30 months of practical experience in 14 CFR 65.77. Only documented work on airframes and powerplants, or a certificated school, does.
- **Wiring is inspected to a standard in space work.** NASA publishes NASA-STD-8739.4, "Workmanship Standard for Crimping, Interconnecting Cables, Harnesses, and Wiring", for cable and harness assemblies in critical work. Your wiring record, wire IDs and tug tests are the same discipline at kitchen-table scale. The standard is named here so you know it exists. Nothing in this module is built to it.
- **Operations is a trade of its own.** NASA's rover drivers describe their job as building a plan, testing the commands on a simulated rover, sending them, and learning the result only from returned data. You do each of those steps in Lessons 3 and 4 and in Build Session B.
- **Fault protection is how spacecraft survive being alone.** Curiosity's published fault protection design is a table of monitors and responses, and its safing design aims at a power-safe, thermally safe state that can still talk to Earth. Your rover has the same structure with nine monitors and two responses, which is small enough to hold in your head and review line by line.
- **Integration and test is hands-on.** NASA's own account of Perseverance's final assembly describes wheels and a parachute being installed and checked days before stacking. People who can assemble to a drawing, test one interface at a time and document a fault are who does that work. This module cannot promise a job. It gives you a build, a test record and a mission report to show.

The professional equivalent of your Python executive is flight software. NASA's open source framework F Prime, created at JPL and flown on the Ingenuity Mars Helicopter, is the optional next step after this module: see the Industry note in [Lesson 4](lesson-4-autonomy-fault-protection.md). The larger hardware step is the [JPL Open Source Rover](https://github.com/nasa-jpl/open-source-rover): a six wheel rocker-bogie rover from off-the-shelf parts, which its own parts list prices at $1,421.18 before shipping. Build Session B describes it honestly as the next project, not part of this one.

## Other files

- [parts.md](parts.md): what to buy, with the price of each line marked as read today or estimated.
- [PHOTOS-NEEDED.md](PHOTOS-NEEDED.md): the photos to take for the build record.
- [TO-VERIFY.md](TO-VERIFY.md): what was read at its source on 2026-12-08 and what is still open, with the lesson step that covers each open item.
- [templates/sol-plan-card.md](templates/sol-plan-card.md): the one page you fill in for every sol.
- [quiz-area.json](quiz-area.json): the placement questions for this module, for the course site.
