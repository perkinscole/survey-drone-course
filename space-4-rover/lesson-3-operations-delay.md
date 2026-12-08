# Space 4, Lesson 3: Operating across a delay

**Goal:** work out light time and link time, design a downlink that fits a byte budget, budget energy for a sol, and run one full plan, uplink, execute, downlink cycle with the rover in another room.

**Serves:** the Space 4 mission. From now on the rover is out of sight whenever it moves, and the only thing you know about it is what fits in its downlink.

**You need:**

- The rover, restored and re-checked after Build Session A, batteries charged
- Laptop and Pi on the same Wi-Fi, this module's [code/](code/README.md) on both
- A second room, or a screen you cannot see around, with 3 m of clear floor
- Tape measure, masking tape, a hard box
- The power bank's rating label and your NiMH cells' capacity, written down
- A copy of [templates/sol-plan-card.md](templates/sol-plan-card.md)
- Optional: two Meshtastic nodes from Space 3 with USB data cables, a USB power meter

> **Safety check.** Wheels off the ground for the first power-up after any wiring change. Motor pack switch off before you move a wire. Nothing on the bench above 24 V DC: the highest voltage here is about 5.6 V.

**Radio rule, if you use Meshtastic.** The nodes stay exactly as Space 3 left them: region US, stock antenna, default power or lower, antenna fitted before power. This lesson changes nothing on them. It only sends short data packets.

## 1. On the job (3 min)

It is the middle of the night in a dark room at JPL, and the team is living on Mars time: each shift starts about 40 minutes later than the last, because a Mars day is about that much longer. The plan for the next sol has to be finished, checked and sent before the rover's morning. Once it is sent, in a rover driver's words, "we'll go off and the rover is executing the drive, and by the time it's done, we come back, get the images, and continue on to drive the next day." There is one try per sol. The skill is putting everything the rover will need, including what to do when things go wrong, into that one message.

## 2. Concept (12 min)

**Light time.** Radio travels at the speed of light, and no faster.

**t = d / c**

- **t** is the one-way signal time in seconds.
- **d** is the distance in kilometers. Double the distance, double the wait.
- **c** is the speed of light, 299,792 km/s. Nothing you build changes it.

Sanity check: NASA gives Mars at its closest as about 35 million miles (56 million km), which is 188 s, about 3 minutes. At its farthest, about 250 million miles (402 million km), it is 1,342 s, about 22 minutes. NASA rounds the range to **4 to 24 minutes**. The Moon is 1.3 s away.

A question and its answer cost the delay twice. So nobody drives a Mars rover with a joystick. They send a **sequence** and wait.

**Bit rate.** A link moves a limited number of bits each second:

**link time = bytes x 8 / bit rate**

200 bytes at 100 bit/s take 16 s. Halve the bit rate and it takes 32 s. Unlike light time, you can shorten this by sending fewer bytes.

![One planning cycle](diagrams/l3-concept-ops-timeline.svg)

**The planning cycle.** One cycle is: plan, simulate, **uplink** (ground to rover), execute, **downlink** (rover to ground), read. On Mars one cycle fits in one **sol**, a Mars day. In this module, one cycle is one sol.

**Telemetry** is the data the rover sends back about itself. When every byte costs link time, you rank it:

1. **Health**, 21 bytes: mode, fault, position, heading, battery. Enough to plan the next sol.
2. **Events**, 4 bytes each: what happened, when.
3. **Hazards**, 4 bytes each: where the sonar saw something.
4. **Science**, 1 byte per reading.
5. **Track**, 4 bytes per point: thinned to fit, and dropped first.

The same sol written as readable text is about five times larger. Packing a position as whole centimeters in two bytes, not as "1.4732951" in nine characters, is where the saving comes from.

**Power per sol.** Energy = power x time. A rover that draws 1.2 W for a 30 minute sol uses 0.6 Wh. Divide the battery's usable energy by that and you have the number of sols. Curiosity's team does the same sum daily, factoring in every device that draws on its batteries.

**Picture it.** A very long, thin garden hose from a tap to a bucket. The hose's **length** is the distance d: after you open the tap, nothing arrives for a while, and that wait is t = d / c. The hose's **bore** is the bit rate: once water arrives, a thin hose fills the bucket slowly, and the bucket's size is the number of bytes. A longer hose does not make the bucket fill slower once the flow has started, and a fatter hose does not make the first drop arrive sooner. Where the picture breaks: you can push water faster with more pressure, but nothing makes a radio signal cross the distance faster.

## 3. Bench demo (20 min)

All on the laptop. No rover.

### Stage 1: the numbers (6 min)

```
cd space-4-rover/code
python3 tools/lighttime.py
python3 tools/lighttime.py --uplink 60 --downlink 200 --bps 100 --delay 240 --execute 90
```

Work the second one by hand first: uplink time, flight, run time, downlink time, flight. Then write `plans_per_window` in `learner_exercises.py` and run `LEARNER=1 python3 -m pytest tests/test_learner_exercises.py -k lesson_3`.

### Stage 2: one whole cycle in the simulator (8 min)

![The link in layers](diagrams/l3-bench-link-stack.svg)

```
python3 tools/ground.py data/waypoint.seq --link sim --world data/course_rock.json --sols sols_demo
```

With `--link sim` the rover is simulated and the clock is jumped forward, so 240 seconds of delay each way cost you nothing. Read the output from top to bottom:

1. The ground's own simulation of the plan, from the last reported position. **It has no rock in it.** The ground does not know about the rock.
2. The downlink, with the time since you pressed send. It should be near 525 s: twice 240, plus about 28 s of driving, plus link time.
3. The `HAZARD` and `AVOID` events, and the hazard position the rover reports.

Then open `sols_demo/sol_001/`: `plan.seq`, `timeline.json`, `downlink.json`. These three files are a sol record.

### Stage 3: what a byte budget does (6 min)

Open `code/roverlab/telemetry.py` and read `build_downlink`. Then, in Python:

```
from roverlab import telemetry, sequence
from roverlab.config import RoverConfig
from roverlab.sim import SimRover, World
from roverlab.executive import Executive
cfg = RoverConfig()
r = Executive(SimRover(cfg, World(obstacles=[(1.5, 0.03, 0.15)])), cfg).run(sequence.parse(open("data/waypoint.seq").read()))
for budget in (27, 60, 120, 200, 400):
    d = telemetry.parse_downlink(telemetry.build_downlink(r, 1, budget))
    print(budget, d["bytes"], len(d["events"]), len(d["hazards"]), len(d["science_ranges_m"]), len(d["track"]))
print(len(telemetry.as_json_bytes(r, 1)))
```

**Before you run it**, write down what you expect to lose first as the budget shrinks. Then check.

## 4. Build task (35 min)

### Step 1: the link to the real rover (8 min)

On the Pi, over SSH:

```
cd code && ~/rover-venv/bin/python tools/rover_main.py --link tcp
```

On the laptop, with the rover on its block and **no delay** yet:

```
python3 tools/ground.py --status --link tcp --host YOUR-PI-NAME.local --delay 0 --bps 100000 --sols sols
```

You should get a health report within a few seconds. This proves the channel before you add distance to it.

**If you have two Meshtastic nodes from Space 3:** plug one into the Pi and one into the laptop, install the library on both (`pip install "meshtastic[cli]"`, on the Pi inside `~/rover-venv`), and use `--link mesh --port PORT` at both ends. `MeshtasticChannel` has never been run against a radio. Check it with `--status` first. If a health report does not come back within a minute, go back to TCP, finish the lesson, and note what you saw in [TO-VERIFY.md](TO-VERIFY.md). The mesh link's real bit rate is already low, so set `--bps` no higher than your preset's data rate from Space 3.

### Step 2: measure power (7 min)

1. Motors: `~/rover-venv/bin/python tools/checkout.py power --seconds 5` on the floor with clear space ahead. Write down volts, amps and watts.
2. Computer: with a USB power meter between the power bank and the Pi, read watts with `rover_main.py` running. With no meter, leave this cell marked "estimate" and use the 1.5 W placeholder.
3. Capacities: power bank watt-hours from its label (if it gives only mAh, multiply by 3.7 and divide by 1000). Motor pack: 4.8 V x the Ah printed on a cell.
4. Fill in `build-record/rover/sol-budget.md` with:

```
python3 tools/sol_budget.py --computer-w W1 --awake-min 30 --motor-w W2 --drive-s 120 --bank-wh B --pack-wh P
```

### Step 3: one sol, out of sight (20 min)

![Out of sight](diagrams/l3-build-out-of-sight.svg)

1. In the other room, tape a start cross and a line for heading 0. Tape a target cross between 2 and 3 m away, not straight ahead. Measure its (x, y) from the start cross and write it on your paper map. Put the rover on the start, heading 0. Start `rover_main.py`. Leave, and shut the door.
2. If you have a helper, they may now place the box anywhere that is not within 0.5 m of the start or the target, and say nothing.
3. Delete any `sols/` folder left from Step 1. Fill in the top half of a sol plan card.
4. Write `sol1.seq`: one `GOTO` to the target, then `SCAN 12`. Send it:

```
python3 tools/ground.py sol1.seq --link tcp --host YOUR-PI-NAME.local --delay 240 --bps 100 --sols sols
```

5. **Wait. Do not open the door.** Predict (part 5) while you wait.
6. Read the downlink. Fill in the bottom half of the card. Decide, from the downlink alone, where the rover is and whether anything was in its way.
7. Only now go in with the tape measure. Measure the rover's center from the target cross and from where it reported itself.

### Definition of done

- A `--status` cycle works at zero delay, and the channel you used is named in the log.
- `sol-budget.md` has measured motor power in watts, computer power (measured or marked estimate), both capacities, and the sols per charge for each battery.
- `sols/sol_001/` holds a plan, a timeline and a downlink of **200 bytes or less**, sent at a **one-way delay of 240 s or more** and **100 bit/s or less**, with the rover out of your sight from send to downlink.
- The time from send to downlink is written beside your prediction, in seconds.
- The taped distance between the rover and its own reported position is written down, in centimeters.
- The Lesson 3 learner test passes.

## 5. Predict and explain (10 min)

**The prediction.** While the cycle runs, write down: the seconds from send to downlink (work it from your uplink bytes, the delay, the simulator's run time and 200 bytes down), and whether the downlink will contain a `HAZARD` event.

After the tape measure:

1. How far was your time prediction off? Which term of the sum did you get wrong?
2. Your downlink budget was 200 bytes. What did the rover leave out to fit, and would you have ranked it differently?
3. Which battery ends your mission first, and what would you change in a sol plan to stretch it?

Then explain t = d / c and link time aloud, and say which one you can engineer. Use the tutor prompt in [tutor/lesson-3.md](tutor/lesson-3.md).

## 6. Industry note (5 min)

Mars rovers are commanded about once a sol. NASA's rover drivers describe building a list of actions for the whole Martian day, anticipating "all of the things that could go wrong", sending it, and returning when the data is back. Data comes home mostly by relay: Curiosity's radio "regularly sends data and images to a passing orbiter, which relays them to Earth". And the power budget is worked every day: the team "carefully manages the rover's daily power budget, factoring in every device that draws on the batteries". In 2025 NASA described letting Curiosity do two or three tasks at once, and go to sleep early when it finishes early, purely to spend less energy per sol.

One way it could be better: the ground's plan is padded for the worst case, and the padding is wasted when things go well. Curiosity's early nap is one answer, with the decision moved to the rover. Your executive already reports how long each command really took. A plan that uses last sol's measured times, not a fixed estimate, would waste less.

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): channel used, delay and bit rate, predicted and actual seconds from send to downlink, bytes up and down, and the taped gap between the rover and its report. One photo: the rover where it stopped, with the tape measure to the target cross.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [NASA Goddard: Space Communications: 7 Things You Need to Know](https://www.nasa.gov/centers-and-facilities/goddard/space-communications-7-things-you-need-to-know/) (speed of light, about 35 and about 250 million miles, 4 to 24 minutes)
- [NASA JPL podcast: How to Drive a Mars Rover](https://www.nasa.gov/podcasts/on-a-mission/how-to-drive-a-mars-rover-s4e8/) (4 to 22 minutes, one plan for a whole sol, Mars time, the dark rooms, about 40 minutes longer each day)
- [NASA: Marking 13 Years on Mars, NASA's Curiosity Picks Up New Skills](https://www.nasa.gov/missions/mars-science-laboratory/curiosity-rover/marking-13-years-on-mars-nasas-curiosity-picks-up-new-skills/) (the daily power budget, relay through an orbiter, combining tasks, sleeping early)
- [Adafruit: USB Li-Ion Power Bank, 5000 mAh](https://www.adafruit.com/product/4288) (5 V at up to 2.1 A, output flicker when charging starts or stops)
- [Adafruit: INA219 High Side DC Current Sensor](https://www.adafruit.com/product/904) and [its Python library source](https://github.com/adafruit/Adafruit_CircuitPython_INA219) (`bus_voltage`, `current`)

The light time figures are arithmetic from NASA's two distances, checked in `code/tests/test_mobility_budget.py`. NASA's rounded "4 minutes" for closest approach is higher than the 3.1 minutes its "about 35 million miles" gives. Both are approximate. The data rates of real Mars links are not stated in this lesson because they could not be read at a NASA source: see [TO-VERIFY.md](TO-VERIFY.md).
