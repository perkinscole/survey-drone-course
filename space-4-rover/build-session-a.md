# Space 4, Build Session A: sequences, the simulator and a fault hunt

**This is the module's fault hunt.** You write command sequences, run them in the simulator and then on a taped course, and then find faults in the rover from its own report before you touch it.

**Goal:** make "simulate, then run" a habit that the tools enforce, know how far the rover's report can be trusted around a real course, and know what five common faults look like in a downlink.

**Serves:** the Space 4 mission. Every sol from here on is a sequence file. A wrong one cannot be called back once it is sent.

**You need:**

- The calibrated rover from Lesson 2, both batteries charged
- Laptop and Pi with this module's [code/](code/README.md), and your `rover_config.json` on both
- Clear floor 3 m by 2.5 m, masking tape, tape measure, marker
- A hard box or bin
- Three slips of paper

> **Safety check.** Wheels off the ground for the first power-up after any wiring change. Motor pack switch off before you move a wire. Nothing on the bench above 24 V DC: the highest voltage here is about 5.6 V.

**Rules for planting faults.** Plant only the faults on this page. Each one is a swapped pair of motor wires, an unplugged signal wire, or a wrong number in a file. **Never move a power wire (P1, P2, P3) or a 5 V wire (E1, E2, E5, E6) as a fault.** Switch the motor pack off before moving any wire. Restore and re-check after each one.

## 1. On the job (3 min)

A command file is ready for uplink. It passed every automatic check. An engineer runs it once more on the simulated rover and watches the track curl into a spiral. One number was typed in the wrong unit. Rover teams run their commands on a simulated rover before they go to Mars for exactly this reason, and NASA's rover drivers call themselves "rover planners" because most of the job happens before the wheels move. The check costs a minute. The mistake, sent, costs a sol or the vehicle.

## 2. Build task (70 min)

### Part 1: the sequence format (15 min)

A **sequence** is a text file of commands that the rover runs in order, alone. Read the top of `code/roverlab/sequence.py`: seven commands, fixed units of meters, degrees and seconds.

1. Run the square from Lesson 2 as a file, in the simulator only:

```
cd space-4-rover/code
python3 tools/run_sequence.py data/square.seq
```

   Read the output: the packed size in bytes, the time estimate, the event list with times, and the two positions: what the rover believes and what the simulator knows is true.

2. Two sequences written by "a colleague":

```
python3 tools/run_sequence.py data/unit_slip.seq
python3 tools/run_sequence.py data/unit_slip_2.seq
```

   The first is stopped by the **validator**: a set of limits checked on the ground and again on the rover. The second passes validation. **Before you read its simulator output, open the file and decide what is wrong with it.** Then read where the simulated rover ended up. Write in `build-record/rover/fault-hunt.md` which check caught each file, and why the validator could not catch the second.

3. Write your own `my_course.seq` for the taped course below: A to B to C, a 12 point `SCAN` at C, on to D and back to A, with `WAIT 15` at each corner. `data/taped_course.seq` is a worked version. Write yours first, then compare.

**Picture it.** Before a long drive you read the directions with a finger on a paper map. Reading each line to see that it is a real instruction ("turn left", not "turn purple") is the validator. Tracing the route with your finger is the simulator: the finger is the simulated rover and the map is the simulator's world. Driving is the rover run. Where the picture breaks: the map shows only what someone drew on it, so the finger never meets the fallen tree, and the simulator never meets the obstacle nobody put in its world.

### Part 2: the taped course (20 min)

![Taped course](diagrams/bsa-taped-course.svg)

1. Tape crosses at A (0, 0), B (1.5, 0), C (1.5, 1.0) and D (0, 1.0). Measure the two diagonals: both must be 1.80 m, or the rectangle is not square. Put the box 0.5 m beyond C on the line from B.
2. **Predict:** at which corner will the gap between the reported and the taped position be largest, and roughly how many centimeters?
3. Simulator first, then the rover. The tool will not run the rover if the simulator run ends in safe mode:

```
~/rover-venv/bin/python tools/run_sequence.py my_course.seq --rover
```

4. During each 15 second wait, put a small piece of tape on the floor beside the rover's center mark. Do not touch the rover.
5. When it finishes, measure each tape piece's distance from its corner cross. Fill in `build-record/rover/taped-course.md`:

| Corner | Commanded (x, y) | Rover's report at the end | Taped error at this corner (cm) |
| --- | --- | --- | --- |
| B | (1.5, 0) | | |
| C | (1.5, 1.0) | | |
| D | (0, 1.0) | | |
| A | (0, 0) | | |

6. Look at the 12 scan readings. One or two should be shorter than the rest. Does the short direction match where the box is?

### Part 3: fault hunt (35 min)

![Fault map](diagrams/bsa-fault-map.svg)

Keep a table in `build-record/rover/fault-hunt.md`:

| Fault | Predicted symptom | First evidence (exact event or number) | Check that pinned it | Minutes to find |
| --- | --- | --- | --- | --- |

**F1. A swapped motor wire. You know it is there: commit to what it looks like.**

1. Motor pack OFF. Swap the two motor wires of **both left motors** at the driver (M1a with M1b, M2a with M2b).
2. **Predict** the mode, the fault name and roughly where the rover ends up.
3. Rover on the floor at A. Run `data/square.seq` with `--rover`. Be ready to lift it.
4. Write down the result. Then confirm on the block with `checkout.py motors`.
5. Restore the wires. Re-run `checkout.py motors`: all four correct.

   Extra, if you have time: swap only M1's wires. The simulator does not model one wheel fighting the other on the same side. Predict, run on the block first, and write down what the rover and the downlink do.

**F2. An encoder that says nothing.**

1. Pi shut down. Pull wire E8 (right encoder output) out of pin 22 and tape its end so it touches nothing.
2. Predict, run the square from A, record. Note how far the rover moved before it stopped itself.
3. Restore E8. `checkout.py encoders`, one hand turn each side.

**F3 and F4. Two faults you cannot see, in the simulator.**

```
python3 tools/plant_fault.py plant
python3 tools/plant_fault.py run
```

   `run` prints what the rover downlinks and what you would find with a tape measure. Write on a slip which of the five faults in the tool it is, and the evidence. Then `python3 tools/plant_fault.py reveal`. Do it twice.

**F5. One wrong number on the real rover, chosen for you.**

1. On the Pi: `~/rover-venv/bin/python tools/plant_fault.py config-plant`. Do not open `rover_config.json`.
2. Run your taped course from A. Measure at the corners as in Part 2.
3. From the report and the tape alone, decide which number is wrong and by about what ratio. Write it on a slip.
4. `plant_fault.py config-restore`. It tells you what it was and puts your file back.
5. Run `data/square.seq` once more and check the closing error is back near your Lesson 2 figure.

If a fault resists you for 10 minutes, reveal it, then go back and find the evidence you missed. Write that in the table too.

### Definition of done

- `fault-hunt.md` names which check caught each of the two colleague sequences.
- `taped-course.md` has the taped error in centimeters at **four corners**, and the scan's short direction is compared with the box.
- The fault table has **five rows**, each with a prediction written before the run and the evidence that came before the rover or the file was inspected.
- The rover is restored: `checkout.py motors` and `checkout.py encoders` both correct, and the square's closing error within 10 cm of your Lesson 2 best.

## 3. Predict and explain (10 min)

Predictions were made in Part 2 step 2 and for each fault. Now:

1. At which corner was the taped error largest? Explain it from the three kinds of drift in Lesson 2.
2. F1 and F2 both ended in safe mode within a couple of seconds. Which two different monitors caught them, and what did each compare?
3. In F5 the rover's own report looked normal. What does that say about which faults telemetry alone can show?

Explain aloud why the validator and the simulator are both needed. Use the tutor prompt in [tutor/lesson-2.md](tutor/lesson-2.md). It covers this session.

## 4. Industry note (5 min)

Rover commands are rehearsed on the ground. NASA's account of driving a Mars rover says that testing the commands on a simulated rover in a computer, before they are sent to the actual rover, helps determine what actions work best. The same account gives a case where the simulation was wrong in a useful way: Opportunity had a steering wheel stuck toed-in. The simulator did not know, so plans that compensated for the stuck wheel looked, in simulation, like the rover "driving spirals and donuts". They were the right plans for the real vehicle.

One way it could be better: a simulator is only as good as its model of the vehicle, and vehicles change. Yours changed today, five times. A practice worth copying into your own work: whenever the hardware changes or a fault is found, change the simulator's configuration in the same sitting, and record both in the same log line.

## 5. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): largest taped error on the course and at which corner, and the minutes to find each of the five faults. One photo: the floor with the four corner crosses and your four tape pieces.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [NASA JPL podcast: How to Drive a Mars Rover](https://www.nasa.gov/podcasts/on-a-mission/how-to-drive-a-mars-rover-s4e8/) (commands tested on a simulated rover, "rover planner", the stuck steering wheel and the spirals in simulation)

What was confirmed at a source and what is still open is in [TO-VERIFY.md](TO-VERIFY.md).
