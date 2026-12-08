# Space 4, Build Session B: the mission

**Goal:** run a traverse of three or more sols and 5 m or more to a science target, planning every sol only from what the rover sent back, and write the mission report.

**Serves:** this is the Space 4 mission. Everything before it was preparation.

**You need:**

- The rover, both batteries fully charged, restored and re-checked after Lesson 4
- The largest floor you can get: a hall, garage or two joined rooms, 5 m or more from end to end, that you can stay out of
- The link from Lesson 3, a laptop, a stack of sol plan cards from [templates/sol-plan-card.md](templates/sol-plan-card.md)
- Tape measure, masking tape, a paper map on squared paper
- One hard box at least 30 cm wide and 20 cm tall as the landmark
- Two or three more hard boxes or bins as obstacles
- A helper for five minutes, if you can get one

> **Safety check.** Wheels off the ground for the first power-up after any wiring change. Motor pack switch off before you move a wire. Nothing on the bench above 24 V DC: the highest voltage here is about 5.6 V.

**The mission rule.** From the moment you leave the room until the last downlink, you do not look at the rover, the course, or any camera that shows them. If you break this, write it in the report and do not count that sol.

## 1. On the job (3 min)

A rover team's week is a chain of sols. Each morning's plan starts from yesterday's downlink, and each plan carries yesterday's errors forward unless something corrects them. NASA's rover drivers describe testing each command set on a simulated rover before sending it, then waiting for the data. The team does not get to see where the rover truly is. They get to see where it says it is, and what its instruments saw.

## 2. Build task (70 min)

### Part 1: lay out and survey the site (12 min)

![Mission course](diagrams/bsb-mission-course.svg)

1. Tape the **landing site** cross and a heading line. This is (0, 0), heading 0. x is along the line, y is to the left.
2. Tape the **science target** cross so that the path to it is 5 m or more and not a single straight line. Around a doorway or a corner is ideal. Measure its (x, y) and mark it on the paper map.
3. Place the **landmark** box about two thirds of the way along, 0.5 to 1.0 m to one side of where you expect to drive. Measure the (x, y) of the center of the face that will look toward the rover. Mark it on the map as LM.
4. Draw the walls and fixed furniture on the map.
5. Put the rover on the landing site. Start `rover_main.py`. Delete any old `sols/` folder on the laptop and `rover_state.json` on the Pi.
6. Leave. Your helper now places the other boxes anywhere that is not within 0.5 m of the landing site, the target or the landmark, and tells you nothing. With no helper, skip the extra boxes: the walls, the doorway and your own drift are obstacle enough.

### Part 2: the sols (45 min)

Each sol is the same loop. Use `--delay 240 --bps 100`. A full sol takes about 10 minutes, most of it waiting.

1. **Read** the last downlink. On sol 1, there is none: you know only the landing site.
2. **Plan.** Either write the sequence by hand, or let the ground planner route around the hazards the rover has reported:

```
python3 tools/plan_route.py --to X Y --sols sols --seq N --scan 12 > solN.seq
```

   Read what it wrote. Keep each sol's driving to 2.5 m or less: drift grows with distance, and you want a report before it grows far.
3. **Card.** Fill in the top half of a sol plan card.
4. **Send.** `python3 tools/ground.py solN.seq --link tcp --host YOUR-PI-NAME.local --delay 240 --bps 100 --sols sols`. The ground simulates first and refuses a plan that ends in safe mode.
5. **Wait.** Use the wait to write the prediction on the card.
6. **Read** the downlink. Fill in the bottom half. Add any new hazard to the paper map.

**If the downlink says safe mode:** do not go in. Read the fault code and the events. Decide what happened from the data. Then `--resume`, then a `--status`, then plan the next sol around the cause. Each of those is a cycle, and a sol.

**The position fix.** When the rover believes it is within 1.5 m of the landmark, spend one sol on navigation:

1. Plan a `TURN` to face where the rover believes the landmark is, then `SCAN 12`.
2. In the downlink, the scan is 12 ranges, one every 30 degrees, and the first is straight ahead along the heading the rover faced. That first range is the one you use. Call it r2.
3. From the rover's believed (x, y), work out on the squared paper the range r1 and bearing b to the landmark face. If r2 is longer than r1, the rover is short of where it thinks it is by the difference, along that bearing. Work out the corrected (x, y) on the squared paper.
4. Start the next sol's sequence with `SETPOSE x y heading`, using your corrected position and the rover's own reported heading.

One range fixes position only along one line. It does not fix heading, and it does not fix position sideways. Write that limit on the card.

**Picture it.** A long highway drive with the trip meter running. The trip meter is the encoders: it counts wheel turns and says you have come 212 km. Then you pass a mile marker, a post whose position was surveyed when the road was built. The marker is the landmark box, and its painted number is the (x, y) you taped. If the marker says 209, you believe the marker, not the trip meter. The 3 km difference is r2 minus r1, and correcting your idea of where you are is `SETPOSE`. Where the picture breaks: the road holds the car in its lane, so a marker fixes everything that matters, while your rover has no road and one sonar range leaves its sideways error and its heading error untouched.

**The last sol** ends at the science target with `SCAN 12`. That scan is the mission's science data.

### Part 3: ground truth and the report (13 min)

Only after the last downlink:

1. Go in with the tape measure. Before moving anything, measure the rover's center as (x, y) from the landing site, and its distance from the target cross.
2. Measure each helper-placed box. Mark truth on the paper map in a second color.
3. Run the report:

```
python3 tools/sol_report.py --sols sols --measured X Y > ../../build-record/rover/mission-report.md
```

4. Add by hand, under the table: the paper map photo, each fault and what you decided, the position fix arithmetic, and three sentences on where the final error came from.

### Definition of done

`build-record/rover/mission-report.md` has:

- **Three or more sols**, each with a plan, a timeline and a downlink in `sols/`, every downlink **200 bytes or less**.
- **5.0 m or more** on the rover's odometer.
- One-way delay **240 s or more** and bit rate **100 bit/s or less** on every sol.
- A statement that no plan used anything but downlinked data, or an honest list of where you broke the rule.
- At least one position fix with its arithmetic, and the `SETPOSE` that used it.
- Bytes up and bytes down for the whole mission.
- **The final navigation error in centimeters**: the taped distance between where the rover was and where it reported itself. And the taped distance from the target.
- Every fault and safe mode entry, with what you concluded before you went in.

There is no pass mark for the navigation error. A mission that ended 0.6 m out with the reason understood is complete. A mission with no measured error is not.

## 3. Predict and explain (10 min)

**The prediction.** Before sol 1, write the final navigation error you expect in centimeters. Base it on your Lesson 2 closing errors and the path length.

After:

1. How did the error grow from sol to sol? Did the position fix shrink it, and in which direction did it leave it alone?
2. Which downlinked item did you use most when planning? Which did you never look at? What would you change in the priority order?
3. If the delay were 1.3 s (the Moon), which parts of today would you do differently, and which not?

Then give the whole mission as a five minute briefing aloud, from the report, as if to someone taking over the next sol. Use the tutor prompt in [tutor/lesson-4.md](tutor/lesson-4.md), which covers this session.

## 4. Industry note (5 min)

Real rovers correct their position on board with better instruments: Lesson 2's visual odometry tracks features between images during a drive. NASA forecast in 2021 that Perseverance's automatic navigation could let it drive up to 120 m in an hour where Curiosity managed about 20 m, partly because it could think while driving.

One way it could be better: your position fix needed a person with squared paper. A rover that matched its scan against the ground's map on board would fix itself every sol.

**The honest next step in hardware: the JPL Open Source Rover.** JPL publishes the full design of a six wheel rover with the same rocker-bogie suspension idea as the Mars rovers, built from off-the-shelf parts, with a Raspberry Pi as its computer. Its README gives a cost of about $1,600, ten motors and a top speed of about 1.6 m/s. Its parts list totalled $1,421.18 before shipping when read on 2026-12-08. That is roughly eight times this module's budget, it is a project of weeks, and it is not part of this course. What carries over directly: your sequence format, executive, fault table and telemetry all sit behind the five-method hardware interface in [code/README.md](code/README.md), so a different chassis needs a new `hardware.py` and new numbers in the config file, not new mission software. Read its build documents before you spend anything.

**Optional extension, about $10:** add a passive rocker to your own rover. Mount each side's two motors on one beam, pivot the beam at its middle on a bolt through the deck, and the four wheels stay on the ground over a bump that would lift one wheel of a rigid deck. NASA's paper on the Mars Exploration Rover mobility assembly describes what the full six wheel version achieves: all six wheels in contact, obstacles of 20 cm, and stability on a 45 degree tilt. Repeat your Lesson 1 slope and bump measurements and compare. This extension was designed on paper for this module and has not been built.

## 5. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): number of sols, odometer, bytes up and down, faults, final navigation error in centimeters. One photo: the rover at its final position with the tape measure to the target cross, and the paper map beside it.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md). Space 4 is done when the seven items in the [README](README.md) are in `build-record/rover/`.

### Sources

- [NASA JPL podcast: How to Drive a Mars Rover](https://www.nasa.gov/podcasts/on-a-mission/how-to-drive-a-mars-rover-s4e8/) (testing commands on a simulated rover, planning from returned data, visual odometry)
- [NASA: NASA's Self-Driving Perseverance Mars Rover "Takes the Wheel"](https://www.nasa.gov/solar-system/nasas-self-driving-perseverance-mars-rover-takes-the-wheel) (up to 120 m in an hour against about 20 m, thinking while driving)
- [JPL Open Source Rover on GitHub](https://github.com/nasa-jpl/open-source-rover) (README: cost, motors, speed, suspension, computer. Parts list: $1,421.18)
- [Harrington and Voorhees, The Challenges of Designing the Rocker-Bogie Suspension for the Mars Exploration Rover, NASA NTRS 20040084284](https://ntrs.nasa.gov/citations/20040084284) (six wheel contact, 20 cm obstacles, 45 degree stability)
