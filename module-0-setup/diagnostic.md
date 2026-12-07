# Diagnostic

**On the course website this page opens as a scored placement quiz. Your score in each area changes how the lessons for that area are shown. The hands-on version below covers the same eight areas and is the one to use if you work from these files.**

**Time: about 30 minutes. Eight tasks, 3 to 4 minutes each.**

The course was written against eight assumed gaps, listed in the gap map in [PROGRESS.md](../PROGRESS.md). This diagnostic checks each one with a short task you do with your hands, or an explanation you give aloud. It is not a test and has no score. Each result leads to one of four changes to the course:

| Mark | Meaning | What changes |
| --- | --- | --- |
| **Skip** | Not a gap. You did the task without help and explained why it works | Skip the Concept part of the named lesson. Do the Build task and the Predict and explain step as written |
| **Shorten** | Partly true. You got there, but slowly or with one wrong turn | Read the Concept part in 5 minutes instead of 12 and move the saved time to the Build task |
| **Keep** | Confirmed gap. You could not finish, or could not say why | Run the lesson as written |
| **Extend** | Confirmed gap, and the task showed a missing idea the lesson assumes | Add the 20 minute bridge named in the task before the lesson, as homework |

No lesson's Build task is ever skipped. Every build task adds to the one aircraft, and its definition of done is a measurement on your own work.

## How to run it

The tables below name lessons by topic. Match each one to the lesson with that topic in the module's README when you copy the change into PROGRESS.md.

- Set a timer for each task. Stop when it rings, finished or not. Where you stopped is the result.
- Write your answer or say it aloud **before** you look anything up. A looked-up answer tells you nothing about the gap.
- After each task, write one line in the notes column of the table at the end of this file. Be specific: "could not say what mAh measures" is useful, "weak" is not.
- When all eight are done, paste [tutor/setup.md](tutor/setup.md) into an AI assistant and go through your notes with it. Then copy the results into the gap map in PROGRESS.md.

You need: a VEX IQ kit (brain, battery, two Smart Motors, one sensor, a handful of beams and pins), your laptop, two AA cells, paper and a pen.

---

## Task 1. Electrical fundamentals (4 min)

Gap map row: Electrical fundamentals. Module 1, the lessons on voltage, current, power and batteries.

**Do**

1. Pick up the VEX IQ battery and one AA cell. Read the labels. Write down the voltage and the capacity (the number in mAh, if one is printed) of each.
2. On paper, without a calculator app doing the thinking for you, answer:
   - Two AA cells end to end: what voltage? Two AA cells side by side, plus to plus: what voltage, and what changed instead?
   - The aircraft battery in [AIRCRAFT.md](../AIRCRAFT.md) is "4S, 5000 mAh, 14.8 V nominal". What does 4S mean, and where does 14.8 come from?
   - If the aircraft draws a steady 20 A, how many minutes until it has used 70% of that battery?
   - The Raspberry Pi needs 5 V at up to 3 A. How many watts is that? Roughly how many amps does that take from a 15 V battery, ignoring losses?

**Explain aloud:** why does a thin wire get hot when a thick wire carrying the same current does not?

**What the result tells you**

| You saw | Mark | Change |
| --- | --- | --- |
| All four answers right (3 V series, 1.5 V parallel with more capacity, 4 cells x 3.7 V, 10.5 minutes, 15 W and about 1 A) and the wire answer mentions resistance | Skip | Skip the Concept part of the Module 1 lessons on electrical basics |
| Right answers but you had to rebuild the formulas, or the wire answer was vague | Shorten | Those Concept parts in 5 minutes each |
| The minutes or the watts question beat the timer | Keep | Module 1 as written |
| You could not say what volts, amps and mAh each measure | Extend | Before Module 1, spend 20 minutes with two AA cells and the VEX battery label writing out volts, amps, amp-hours and watts for each in your own words |

---

## Task 2. Schematics and harness building (4 min)

Gap map row: Schematics and harness building. Module 1, the lessons on drawing and building the harness.

**Do**

1. Plug two Smart Motors and one sensor into the VEX IQ brain, any ports.
2. In 2 minutes, draw it on paper so that another person could rebuild it **from the drawing alone**, with the same device on the same port.
3. Look closely at the plug on a VEX Smart Cable. Count the metal contacts. Write the number.
4. Open the wire list in [AIRCRAFT.md](../AIRCRAFT.md) and read row W3.

**Explain aloud:**

- W3 carries "TX, RX, ground only". Why does a data cable between two computers need a ground wire at all?
- The file says the Pi's 5 V pin and the Pixhawk's 5 V pin are never joined. What do you think could go wrong if they were?
- You have made hundreds of VEX cable connections. Have you ever made a connector, by crimping (squeezing a metal contact onto a wire) or soldering? What did you check afterwards?

**What the result tells you**

| You saw | Mark | Change |
| --- | --- | --- |
| Drawing shows port numbers and device names, each cable is one line with a label, and you have crimped or soldered connectors that you tested | Skip | Skip the Concept part of the Module 1 lesson on schematics. Keep every crimping and soldering build task |
| Drawing is rebuildable, but you have never made a connector yourself | Shorten | Shorten the Concept part of the Module 1 lesson on schematics. Run the harness lessons in full |
| Drawing is a picture of the robot, not a diagram. Ports or labels are missing | Keep | Module 1 as written |
| You could not say why data needs a ground | Extend | Before the Module 1 lesson on schematics, read about a "common reference" for 20 minutes and redraw the VEX diagram with one line per conductor for a single cable |

This is the gap the spec expects to be largest. A VEX Smart Cable hides the conductors, the pin order and the crimp. On the aircraft you make all three.

---

## Task 3. Sensors and payloads (4 min)

Gap map row: Sensors and payloads. Module 2.

**Do**

1. Connect the brain to the laptop. Write, or open, a program that prints one sensor's reading in a loop. Use whichever sensor you plugged in for Task 2.
2. Leave the sensor still for 10 seconds. Write down the lowest and highest reading you saw.
3. Now answer on paper, using the camera numbers in [AIRCRAFT.md](../AIRCRAFT.md) (1.4 micrometer pixels, 4.74 mm lens): from **30 m** up, how wide is the patch of ground one pixel covers? How many pixels wide is a reed stand 2 m across in that photo?

**Explain aloud:**

- The reading moved while nothing moved. Where could that come from? Name two sources.
- Your survey needs each photo stamped with where it was taken (MR-6). The camera and the GPS are two different devices with two different clocks. What could go wrong, at a flying speed of 5 m/s?

**What the result tells you**

| You saw | Mark | Change |
| --- | --- | --- |
| You gave the spread as a number with units, named noise and resolution (or similar), got about 0.9 cm per pixel and about 220 pixels, and spotted that a 1 second timing error is a 5 m position error | Skip | Skip the Concept part of the Module 2 lesson on sensor basics |
| Sensor part fine, camera arithmetic slow or wrong | Shorten | Shorten the Module 2 lesson on sensor basics. Run the lesson on the camera and ground sample distance in full |
| You read the sensor but could not say why it moved or how to describe the spread | Keep | Module 2 as written |
| You could not get a reading onto the laptop inside the timer | Extend | Before Module 2, spend 20 minutes logging any VEX sensor to the console at a fixed rate and note the rate you achieved |

---

## Task 4. Propulsion and structures (4 min)

Gap map row: Propulsion and structures. Module 3.

**Do**

1. From the VEX IQ kit, pin one long beam to the brain or a base so about 20 cm sticks out sideways with nothing under it. This is a cantilever, a beam held at one end only.
2. **Predict first, in writing:** where along the beam will it bend the most when you hang a weight on the free end? If you pin a second beam on top of the first, will the tip drop by half, by more than half, or by less?
3. Hang the VEX battery, or any object of similar weight, from the tip. Measure the tip drop with a ruler. Add the second beam. Measure again.

**Explain aloud:**

- The aircraft has two propellers that turn clockwise and two that turn counterclockwise. What would happen with four that turn the same way?
- AIRCRAFT.md asks for "thrust to weight at full throttle of 2 to 1 or more" at 2.0 kg. How much thrust is that from each motor? Why would 1 to 1 not be enough?
- The motors are marked 920 KV. If you do not know what that means, say so. That is a result.

**What the result tells you**

| You saw | Mark | Change |
| --- | --- | --- |
| Predictions matched (most bending stress at the fixed end, the tip drop falls to about half, or to less than half if the beams are pinned so tightly that they cannot slide on each other), 1.0 kg of thrust per motor, yaw torque explained, KV known as rpm per volt | Skip | Skip the Concept parts of the Module 3 lessons on propulsion and on structures |
| Structures sound, propulsion terms new (the expected result for a VEX builder) | Shorten | Shorten the Module 3 lesson on structures. Run the propulsion and thrust stand lessons in full |
| Predictions were guesses, or you did not measure the drop as a number | Keep | Module 3 as written |
| You could not say why 1 to 1 thrust is not enough | Extend | Before Module 3, spend 20 minutes on what "hover", "climb" and "control margin" each need from the motors |

Keep your two tip-drop numbers. Module 3 loads test coupons to failure and you will compare.

---

## Task 5. Flight control and autonomy (4 min)

Gap map row: Flight control and autonomy. Module 4.

**Do**

1. With a VEX IQ drive base if one is built, or on paper if not: write the loop that turns the robot to a heading of 90 degrees using the gyro or inertial sensor and stops there. Use proportional control (motor command = gain x error) if you know it.
2. **Predict in writing:** what does the robot do if the gain is 10 times too high? 10 times too low?
3. If the robot is built, run it once at your chosen gain and once at 10 times that. Write what happened.

**Explain aloud:**

- A quadcopter has four motors and nothing else that moves. How does it tilt forward? How does it turn to face a new direction without tilting?
- Your VEX robot stops when a program ends. This aircraft cannot stop in the air. What should it do, by itself, if the radio link to your hand controller is lost? If the battery reaches the land-now level? If it crosses the edge of the survey area?
- You have never flown this aircraft. What is the cheapest way to find out whether your survey flight plan is wrong?

**What the result tells you**

| You saw | Mark | Change |
| --- | --- | --- |
| Working P loop, oscillation and sluggishness predicted correctly, motor speed differences explained for tilt and for yaw, three failsafe actions named, simulator named | Skip | Skip the Concept part of the Module 4 lesson on how the autopilot controls the aircraft |
| Control loop sound, aircraft specifics new (the expected result) | Shorten | Shorten that Concept to the parts on attitude (which way the aircraft is tilted) and motor mixing (turning a tilt command into four motor speeds) |
| Loop written as "turn until the sensor says 90" with no proportional term | Keep | Module 4 as written |
| No clear idea of what a failsafe is for | Extend | Before Module 4, list every way your VEX robot can fail in a match and what it does in each case. 20 minutes |

No part of Module 4's simulator work is skipped, whatever the result. Design rule 3: every flight behavior runs in the simulator before it runs on the aircraft.

---

## Task 6. Aerospace build and test practice (3 min)

Gap map row: Aerospace build and test practice. Module 5.

This one is explain-aloud only. Record yourself or write notes.

**Explain aloud:**

- Think of the last time a VEX robot failed at an event because of a build fault, such as a loose pin, a cable half seated, or a part put on backwards. How was it found? What in your process would have caught it **before** the event?
- Someone else built the robot. You have 5 minutes before it runs. What do you check, in what order, and what do you write down?
- Before you run a test, what do you write? After it, what do you keep?
- A connection you made last week passed its test last week. How do you know it is still good today?

**What the result tells you**

| You saw | Mark | Change |
| --- | --- | --- |
| You described a written inspection with a named checker, a pass criterion set before the test, and records kept per part | Skip | Skip the Concept part of the Module 5 lesson on inspection |
| You inspect and test, but from memory, and little is written down | Shorten | Shorten the Concept. The sign-off and test card build tasks stay in full |
| Faults are found when the robot fails | Keep | Module 5 as written |
| "Write it down before the test" was a new idea | Extend | Before Module 5, write one test card for a VEX mechanism: purpose, setup, expected result, pass or fail limit. 20 minutes |

Whatever the mark, start the habit now. The build record you create today in [build-record-setup.md](build-record-setup.md) is used from Module 1 on, not from Module 5.

---

## Task 7. Field science method (3 min)

Gap map row: Field science method. Module 6.

**Do**

Write for 2 minutes, no editing: "My survey reports 4 reed stands covering 600 square meters of the marsh. List every way those numbers could be wrong."

**Explain aloud:**

- Which of your reasons make the numbers too high, and which too low?
- How could you find out how many stands your method misses?
- [MISSION.md](../MISSION.md) says the wildlife limits are never traded for better data. Give one example of a choice that would improve the photos and break that rule.
- Who would use the map, and what decision would it change?

**What the result tells you**

| You saw | Mark | Change |
| --- | --- | --- |
| List includes missed stands and false stands (another tan plant marked as reed), a way to check against the ground (a walk along the bank to a sample of patches, or a second observer marking the same photos), coverage gaps, and season. You named a real trade against disturbance | Skip | Skip the Concept part of the Module 6 lesson on survey design |
| A good error list, but no way to measure the miss rate | Shorten | Shorten the Module 6 lesson on survey design. Run the lesson on processing and checking the data in full |
| List is mostly about the aircraft or the camera, not about the method | Keep | Module 6 as written |
| No clear link between the map and anyone's decision | Extend | Read "What the research showed" and "Who gets the data" in [MISSION.md](../MISSION.md) again, then write one sentence: "A river group with this map could decide ..." Put it at the top of your requirements worksheet (see [mission-brief.md](mission-brief.md)) |

---

## Task 8. Flight rules (4 min)

Gap map row: Flight rules. Modules 0 to 6 and [faa-study/](../faa-study/README.md).

**Explain aloud, before looking anything up:**

- This aircraft will weigh up to 2.0 kg and you will fly it to collect data that you give to a watershed association. Which set of FAA rules is that under? What do you personally need before the first outdoor flight?
- How high may you fly? How far away may the aircraft get?
- What is Remote ID?
- Who decides whether you may take off from a particular piece of land?

**Then do**

1. Install one of the FAA-approved B4UFLY apps listed on the [FAA B4UFLY page](https://www.faa.gov/uas/getting_started/b4ufly), or open its desktop version.
2. Look up your own home address. Write down what the app says about the airspace there.
3. Look up a stretch of Charles River marsh you might survey. Write the same.

**What the result tells you**

| You saw | Mark | Change |
| --- | --- | --- |
| You already hold a current remote pilot certificate | Skip | Skip the [study plan](../faa-study/study-plan.md). Still read [rules-for-this-mission.md](../faa-study/rules-for-this-mission.md), and check that your recurrent training is inside 24 calendar months |
| You knew it is Part 107, that you need a certificate, registration and Remote ID, and the 400 ft limit, but not airspace classes | Shorten | Do the study plan, moving faster through Weeks 1 and 2 |
| Most answers were guesses (the expected result) | Keep | Study plan as written, starting this week |
| The app showed controlled airspace over the site you had in mind | Extend | Add "airspace authorization" to the site checklist in [mission-brief.md](mission-brief.md) now, and consider a second candidate site |

This row has no "skip the rules" outcome. Design rule 4: no outdoor flight without certificate, registration, Remote ID and site permission.

---

## Results table

Fill this in as you go, then copy it into the gap map in [PROGRESS.md](../PROGRESS.md).

| # | Gap | Module | What I did or said (one specific line) | Mark | Change to the course |
| --- | --- | --- | --- | --- | --- |
| 1 | Electrical fundamentals | 1 |  |  |  |
| 2 | Schematics and harness building | 1 |  |  |  |
| 3 | Sensors and payloads | 2 |  |  |  |
| 4 | Propulsion and structures | 3 |  |  |  |
| 5 | Flight control and autonomy | 4 |  |  |  |
| 6 | Aerospace build and test practice | 5 |  |  |  |
| 7 | Field science method | 6 |  |  |  |
| 8 | Flight rules | 0 to 6 |  |  |  |

In PROGRESS.md the "Diagnostic result" column takes "confirmed", "partly true" or "not a gap". Keep and Extend are "confirmed". Shorten is "partly true". Skip is "not a gap".

## Worked answers

Read these only after the timer.

- **Task 1.** Series adds voltage: 1.5 + 1.5 = 3.0 V. Parallel keeps 1.5 V and adds capacity. 4S means four cells in series: 4 x 3.7 V = 14.8 V. 70% of 5000 mAh is 3500 mAh, or 3.5 Ah. 3.5 Ah / 20 A = 0.175 hours = 10.5 minutes. 5 V x 3 A = 15 W. 15 W / 15 V = 1 A. The 20 A figure is a round number for the exercise, not a measurement of this aircraft. Module 3 measures the real hover current.
- **Task 3.** Ground width of one pixel = height x pixel size / focal length = 30 m x 1.4 micrometers / 4.74 mm = about 0.89 cm. A 2 m reed stand is 200 cm / 0.89 cm = about 225 pixels wide. At the survey height of 60 m both numbers halve in detail: about 1.8 cm per pixel, as in AIRCRAFT.md, and about 113 pixels.
- **Task 4.** 2 to 1 at 2.0 kg means 4.0 kg of total thrust, so 1.0 kg from each of four motors. At 1 to 1 the aircraft can only just hover at full throttle, with nothing left to climb, fight wind or correct its attitude.

### Sources

- FAA, B4UFLY (list of approved apps): https://www.faa.gov/uas/getting_started/b4ufly
- FAA, Become a Certificated Remote Pilot: https://www.faa.gov/uas/commercial_operators/become_a_drone_pilot
- Camera pixel size and focal length are taken from [AIRCRAFT.md](../AIRCRAFT.md).
