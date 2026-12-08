# Space 4, Lesson 4: Autonomy and fault protection

**Goal:** have the rover reach a waypoint behind an obstacle nobody told it about, and put itself into safe mode within 2 seconds of a fault you plant, with you in another room both times.

**Serves:** the Space 4 mission. In Build Session B the rover spends three or more sols alone. What it does in the seconds after something goes wrong is decided today.

**You need:**

- The rover, charged, and the out-of-sight room from Lesson 3 with the link working
- A hard box, bin or bucket at least 20 cm wide and 20 cm tall
- Tape measure, masking tape, sol plan cards
- A board and books for a ramp steeper than 25 degrees, and a towel
- `build-record/rover/fault-hunt.md` from Build Session A

> **Safety check.** Wheels off the ground for the first power-up after any wiring change. Motor pack switch off before you move a wire. Nothing on the bench above 24 V DC: the highest voltage here is about 5.6 V.

**Rule for planted faults.** The only wire you unplug today is **E4**, the left encoder's black output wire, at the Pi end, with the motor pack switched off. Never a power wire.

## 1. On the job (3 min)

A flight software engineer at JPL is reviewing a table. Each row is something that could go wrong with Curiosity, how the rover would notice, and what it would do. The published design has over 1000 such monitors and 39 responses. Nobody will be there to press stop, and a question to Earth takes longer to answer than the problem takes to become permanent. So the answers are written before launch, reviewed row by row, and tested. JPL's chief engineer describes the result for Curiosity: it could afford "to err on the side of just stopping", so it stops easily and waits for the ground.

## 2. Concept (12 min)

**Autonomy** here means the rover makes a decision without asking. It needs it because of one sum:

**blind distance = speed x time**

- **speed** is how fast the rover moves, in m/s.
- **time** is how long passes before anyone reacts, in seconds.
- **blind distance** is how far it travels meanwhile, in meters. Double either term and it doubles.

Sanity check: your rover at 0.24 m/s with a human in the loop over a 240 s delay each way: 0.24 x 480 = 115 m before your "stop" arrives. With an on-board monitor that reacts in 1 s: 0.24 m. That is under the 0.25 m stop distance, which is why the stop distance has that value.

**Three behaviors, in order of trust.**

1. **Stop.** Sonar reads under 0.25 m: stop now.
2. **Avoid.** Remember where the echo came from, draw a 0.38 m keep-out circle around it, and pick the nearest heading that stays outside every circle.
3. **Give up safely.** No such heading after 8 tries: stop driving and say so.

**Fault protection** has two parts, kept separate so they can be reviewed as a table:

![Monitors and responses](diagrams/l4-concept-monitors-responses.svg)

- A **monitor** is a rule that reads sensors and answers "tripped" or "fine". Stall: motors commanded, a wheel's encoder silent. Tilt: over 25 degrees. Off course: heading 30 degrees from commanded.
- **Persistence** is how long a monitor must stay tripped before it counts. One bad sonar reading must not end a sol.
- A **response** is what the rover does. Yours has two. **Drive inhibit**: stop, refuse driving for the rest of this sequence, still do the science. **Safe mode**: stop, drop the sequence, keep reporting, run nothing until the ground sends `RESUME`.

Safe mode is not "off". NASA's description of Curiosity's safing design is a power-safe and thermally safe configuration that still enables communication. The rover's job in safe mode is to stay alive and stay in contact.

**Only the ground ends safe mode.** The rover does not know why the fault happened. A person reads the downlink, decides, and sends `RESUME`.

**Picture it.** The circuit breaker panel in your home. The part inside the breaker that senses current is the **monitor**. The contacts snapping open are the **response**. A breaker lets the brief surge of a starting vacuum cleaner pass and trips only when the overload lasts: that waiting is **persistence**, the "time" in blind distance = speed x time, and a longer wait means more travel before the stop. It stays off until a person walks to the panel, finds out why, and resets it: that is `RESUME`. Where the picture breaks: a tripped breaker cuts the power to everything on its circuit, while safe mode keeps the computer and the link powered and stops only the driving and the plan.

## 3. Bench demo (20 min)

Simulator only.

### Stage 1: three faults, three signatures (8 min)

```
cd space-4-rover/code
python3 tools/run_sequence.py data/waypoint.seq --world data/course_ramp.json
python3 tools/run_sequence.py data/waypoint.seq --fault encoder_dead_left
python3 tools/run_sequence.py data/waypoint.seq --world data/course_sand.json
```

**Before each run**, write which monitor you expect and roughly when.

1. The ramp: `TILT`, about 4 s after the drive starts, 0.8 m out.
2. The dead encoder: `STALL`, about 1.3 s after the drive starts. Compare "rover believes" with "simulated truth": the rover moved twice as far as it thinks, because only one side was counting.
3. The sand: this is the important one. The wheels spin, the encoders count, and **no stall trips**. The rover believes it reached the waypoint 3 m away. The truth is 0.6 m. It is caught only when the scan turn makes no progress on the gyro and the command runs out of time. This is Opportunity at Purgatory from Lesson 2, in your own simulator.

Write one sentence: what would have caught the sand sooner? (Something that measures motion without the wheels.)

### Stage 2: why the rover remembers hazards (6 min)

![Keep-out circle](diagrams/l4-bench-keepout.svg)

```
python3 tools/run_sequence.py data/waypoint.seq --world data/course_rock.json
```

Read the events: `HAZARD`, `AVOID`, `WAYPOINT`. Then open `code/roverlab/executive.py`, find `_clear_offset`, and read how a heading is chosen. The sonar sees about 15 degrees each side. The rover is wider than that at 0.4 m. A rover that turned until the cone was empty and drove on would clip the rock with a wheel.

### Stage 3: persistence (6 min)

Write `should_trip` in `learner_exercises.py`. Then:

```
LEARNER=1 python3 -m pytest tests/test_learner_exercises.py -k lesson_4
```

Then open `code/roverlab/fault.py` and read the `MONITORS` table: nine rows, each with a code, a response and a persistence. Copy it into `build-record/rover/autonomy.md` and add a column of your own: "what I would see in the downlink".

## 4. Build task (35 min)

All runs use the Lesson 3 link at `--delay 240 --bps 100`, rover out of sight. Fill in a sol plan card for each.

### Step 1: tilt monitor on the bench (5 min)

Before trusting it out of sight, prove one monitor by hand. Rover on its block, `rover_main.py` running. Send a sequence of `WAIT 20` with `--delay 0`, and during the wait lift the front of the rover past 25 degrees and hold it for a second. The downlink should show `FAULT 2` and safe mode. Send `--resume`. Check the next `--status` says `NOMINAL`.

### Step 2: the waypoint behind an obstacle (15 min)

![Waypoint course](diagrams/l4-build-waypoint-course.svg)

1. Tape the start cross and heading line. Tape a waypoint cross 3.0 m straight ahead. Keep 1 m of clear floor each side of the line.
2. Write `GOTO 3.0 0.0` then `SCAN 12`. Run it in the simulator with no world. It passes.
3. Now put the box on the line near 1.5 m. **Do not change the plan.** The ground does not know about the box.
4. Rover on the start. Leave. Send with the full delay.
5. From the downlink alone, write: did it arrive, where does it say the hazard is, what path did it take?
6. Go in. Measure the rover's center to the waypoint cross. Look at the box: did the rover touch it? (A box that moved was touched.) Measure the box's real position against the reported hazard.

If it did not arrive, the downlink says why. `NO_PATH` or `HAZARD_STOP` with drive inhibit is a correct outcome for a blocked route and counts as the rover protecting itself. Widen the gap and send a new sol.

### Step 3: safe mode on a planted fault (10 min)

1. Motor pack **off**. Unplug **E4** at the Pi. Motor pack on. Rover on a clear 3 m of floor, towel folded 2 m ahead as a soft stop. Leave.
2. Send `DRIVE 2.0` with the full delay. Predict (part 5) while you wait.
3. Read the downlink: the fault code, and the time between `CMD_START` and `SAFE_MODE`.
4. Before fixing anything, try to send another plan. The ground refuses, because the last report said safe mode.
5. Go in. Measure how far the rover actually moved, and compare with what it believes.
6. Motor pack off, E4 back, tug test, motor pack on. `checkout.py encoders` on the block. Then `ground.py --resume`, then a `--status`.

### Step 4: a plan the validator stops (5 min)

Send `data/unit_slip.seq`. Write down the message. Then read `data/unit_slip_2.seq`, predict whether it is stopped, and run it **in the simulator only**. One of these mistakes is caught by a limit and one is not. Write which, and what would catch the other.

### Definition of done

In `build-record/rover/autonomy.md`:

- The rover's center **within 0.20 m** of the waypoint cross, with the box in its path, the box not touched, and the plan written before the box was placed. The reported hazard position beside the taped one.
- Safe mode entered **within 2.0 s** of `CMD_START` with E4 unplugged, read from the downlink's event times. The real distance moved beside the believed distance.
- The ground's refusal to send during safe mode, a `RESUME`, and a `--status` showing `NOMINAL`.
- The rejection message for `unit_slip.seq`, and your sentence on `unit_slip_2.seq`.
- The nine-row monitor table with your added column.
- The Lesson 4 learner test passes.

## 5. Predict and explain (10 min)

**The prediction.** While the Step 3 cycle runs, write down: which monitor will trip, how many seconds after `CMD_START`, how far the rover will really move before stopping, and how far it will believe it moved.

After:

1. Was the real stopping distance near speed x time? Use your measured speed from Lesson 1.
2. The rover with a dead left encoder: which way would its believed heading drift without the gyro, and why did the gyro not save the distance figure?
3. Pick one monitor and argue for a longer or shorter persistence. What does each direction cost?

Then explain monitors, responses and persistence aloud, and why `RESUME` comes only from the ground. Use the tutor prompt in [tutor/lesson-4.md](tutor/lesson-4.md).

## 6. Industry note (5 min)

Curiosity's fault protection is published. One NASA paper describes an engine in the flight software running over 1000 monitors and 39 responses. Another describes the safing design: after a serious fault the rover puts itself in a power-safe and thermally safe configuration from which it can still communicate with Earth. The two rover generations made different choices about how much to stop. JPL's chief engineer says the Mars Exploration Rovers were built so that a mistake in a drive did not shut down everything else, because their solar power made every lost sol costly, while Curiosity, with a steady power source, "could afford to err on the side of just stopping". Your drive inhibit and safe mode are those two choices in one small rover.

One way it could be better: every stop costs at least one sol, since only the ground can clear it. Flight teams keep working on letting the rover clear well-understood faults itself. On your rover, a `SONAR_LOST` that clears when the sensor answers again is a candidate. A `STALL` is not: the rover cannot know whether it is a wire or a rock.

**Optional, not needed for the mission: F Prime.** The professional version of your `executive.py` is flight software built on a framework. NASA's F Prime is open source and described by its own repository as a flight-proven C++ framework for small missions such as CubeSats and instruments. NASA states it was open-sourced in 2017 and flew on the Ingenuity Mars Helicopter. Its documentation says the tutorials start with a HelloWorld example and progress to cross-compiling and deploying on hardware. If you take it up, port one thing only: your health telemetry as an F Prime component. It is C++, and it is weeks of work, not a session. No step of this module was tested with it.

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): distance from the waypoint, box touched or not, the fault code and seconds to safe mode, real against believed distance with E4 out. One photo: the rover at the waypoint cross with the box and the tape measure in frame.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [Benowitz, The Curiosity Mars Rover's Fault Protection Engine, NASA NTRS 20160005621](https://ntrs.nasa.gov/citations/20160005621) (over 1000 monitors, 39 responses)
- [Neilson and Manning, NASA NTRS 20150007989](https://ntrs.nasa.gov/citations/20150007989) (safing: a power-safe and thermally safe configuration that enables communication)
- [NASA JPL podcast: How to Drive a Mars Rover](https://www.nasa.gov/podcasts/on-a-mission/how-to-drive-a-mars-rover-s4e8/) (Rob Manning on the two design choices, Opportunity at Purgatory)
- [nasa/fprime on GitHub](https://github.com/nasa/fprime) (what F Prime is, in its own README)
- [NASA: Meet the Open-Source Software Powering NASA's Ingenuity Mars Helicopter](https://www.nasa.gov/solar-system/meet-the-open-source-software-powering-nasas-ingenuity-mars-helicopter/) (open-sourced 2017, flown on Ingenuity)

The blind distance numbers are arithmetic. The simulator timings quoted in part 3 come from running the commands shown, with the placeholder rover numbers. Your rover's will differ.
