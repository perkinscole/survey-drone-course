# Space 4, Lesson 1: What a rover is, and the mobility build

**Goal:** know the five problems every rover has to solve, predict from one equation the steepest slope your rover can climb, then wire the drive and measure its speed, turn rate and slope limit.

**Serves:** the Space 4 mission (a traverse of three or more sols to a science target). Today's measurements become the numbers the simulator and every later plan are built on.

**You need:**

- The deck with four motors and wheels fitted, from the preparation list in the [README](README.md)
- Both DRV8833 boards with their headers soldered, the breadboard, jumper wires
- Raspberry Pi set up and reachable over SSH, on its power bank
- The 4 x AA holder with charged NiMH cells, switch OFF
- Kitchen scale, ruler, tape measure, masking tape, a watch or phone timer
- A board about 1 m long and books to prop it
- A block to hold the wheels off the ground
- This module's [code/](code/README.md) folder on the laptop and on the Pi

> **Safety check.** Wheels off the ground for the first power-up after any wiring change. Motor pack switch off before you move a wire. Nothing on the bench above 24 V DC: the highest voltage here is about 5.6 V.

**Wiring rules for today.** The Pi is powered only by the power bank. The motor pack's plus wire never touches a Pi pin. The Pi's ground, both drivers' grounds and the motor pack's minus are joined.

## 1. On the job (3 min)

A rover team is choosing a route up a ridge. One engineer wants the short way, straight up a sandy slope. Another has the test data: on that slope angle, in that soil, the wheels on the test rover on Earth slipped more than they gripped. Nobody can go and push. The decision is made from numbers taken long before, by people who put a rover on a ramp and wrote down the angle where it stopped climbing. Today you take those numbers for your own rover.

## 2. Concept (12 min)

A rover is a vehicle that must look after itself. Five problems decide its design:

- **Mobility.** Move over ground nobody has prepared, without getting stuck. There is no tow truck.
- **Power.** Everything runs from a fixed daily supply. Curiosity's generator gives about 110 W.
- **Thermal.** Electronics must stay warm through a cold night and cool while working.
- **Communications.** Mars is 4 to 24 minutes away at the speed of light, so nobody steers.
- **Autonomy.** Because nobody steers, the rover must stop itself, protect itself and report.

Today is mobility. NASA's Mars rovers use six wheels on a **rocker-bogie** suspension: linked arms with no springs that let all six wheels stay on the ground over rocks. Yours has four fixed wheels on a flat deck. It turns by driving the two sides at different speeds, which drags the wheels sideways. That is called **skid steering**.

**The slope equation.** On a slope, part of the rover's weight pulls it back down:

**F = m x g x sin(θ)**

![Forces on a slope](diagrams/l1-concept-slope-forces.svg)

Read it term by term:

- **F** is the force along the slope, in newtons (N). The wheels must push at least this hard.
- **m** is the rover's mass in kilograms. Double the mass and F doubles.
- **g** is gravity, 9.81 m/s/s on Earth. On Mars it is 3.71, so the same rover needs 38% of the push.
- **sin(θ)** is the share of the weight that points down the slope. θ is the slope angle. It is 0 on flat ground and 1 on a vertical wall. At 30 degrees it is exactly 0.5. Doubling a small angle nearly doubles F. Doubling a large one does not.

Sanity check: 0.75 kg on 15 degrees gives 0.75 x 9.81 x 0.259 = **1.9 N**, about the weight of a large apple.

A wheel turns torque into push. **Torque** is twisting force, in newton meters (N·m). Each wheel must supply F x wheel radius / number of driven wheels: 1.9 x 0.0315 / 4 = **0.015 N·m**.

Three things can stop the climb, and the lowest limit wins:

1. **Torque.** The motors cannot twist hard enough.
2. **Grip.** The tread slides. This happens when tan(θ) passes the friction coefficient, whatever the mass.
3. **Tipping.** The center of gravity passes over the downhill wheels.

**Picture it.** Push a loaded shopping cart up a parking ramp. The cart's weight is m x g. The steeper the ramp, the larger the share of that weight you feel pushing back on your hands: that share is sin(θ), and your push is F. A fuller cart (more m) pushes back harder on the same ramp. Where the picture breaks: you push the cart from firm ground with your feet, so it never slips, while a rover pushes through its own wheels and can spin them without moving.

## 3. Bench demo (20 min)

### Stage 1: one motor, one driver (12 min)

![One motor on one driver](diagrams/l1-bench-motor-driver.svg)

1. Rover on its block, wheels clear. Motor pack switch OFF. Pi powered from the power bank.
2. Plug the LEFT driver board into the breadboard. **Read the names printed on the board.** You are looking for two inputs for bridge A (expected `AIN1`, `AIN2`), two outputs (`AOUT1`, `AOUT2`), motor power (`VM`) and `GND`. If your board's names differ, follow the board and Adafruit's guide for it, and write the difference in your wiring record.
3. Connect, and write each wire into `build-record/rover/wiring.md` as you place it:

| Wire | Color | From | To |
| --- | --- | --- | --- |
| R1 | yellow | Pi pin 11 (GPIO17) | left driver AIN1 |
| R2 | green | Pi pin 13 (GPIO27) | left driver AIN2 |
| R9 | black | Pi pin 20 (GND) | breadboard ground rail |
| M1a, M1b | as fitted | left driver AOUT1, AOUT2 | left front motor |
| P2 | red | motor pack plus | left driver VM |
| P3 | black | motor pack minus | breadboard ground rail, and from the rail to the driver's GND |

   To find a pin: run `pinout` on the Pi. It is part of gpiozero and prints the header with every pin number and name. Pins are numbered in pairs, 1 and 2 at one end, 39 and 40 at the other. Count twice, from pin 1.

4. **Tug test.** Pull each jumper gently. One that slides out goes back in or gets replaced.
5. On the Pi: `cd code && ~/rover-venv/bin/python tools/checkout.py motors`. Switch the motor pack ON when it prints `LEFT forward`.
6. Watch the left front wheel. Mark the top of the tread with tape first. Does "forward" turn the top of the wheel toward the front of the rover?
7. If the motor does nothing at all, read Adafruit's guide for the board's sleep pin (expected name `SLP`): the guide says whether it must be tied to `VM`.
8. Switch the pack OFF. Swap M1a and M1b. Run again. The wheel now turns the other way. Put them back the right way and write in the wiring record which is which.

### Stage 2: free wheel speed (8 min)

1. Tape flag on the wheel. Run `tools/checkout.py drive --left 1 --right 0 --seconds 10`.
2. Count the flag's passes in the 10 seconds. Multiply by 6 for turns per minute (rpm).
3. Adafruit measured one of these motors at 185 rpm with no load at 4.5 V. Write yours beside it.
4. Measure the wheel across the tread with the ruler, in meters.

Speed with no slip is rpm / 60 x 3.1416 x diameter. For 185 rpm and 0.063 m: **0.61 m/s**. Work yours out by hand, then check:

```
python3 tools/mobility.py --rpm YOUR_RPM --wheel YOUR_DIAMETER
```

## 4. Build task (35 min)

### Step 1: wire the whole drive (12 min)

![Rover wiring](diagrams/l1-build-wiring.svg)

Motor pack OFF. Add the rest, and add each wire to the wiring record:

| Wire | Color | From | To |
| --- | --- | --- | --- |
| R1, R2 | yellow, green | as Stage 1 | **also** jumpered to BIN1 and BIN2 on the left driver |
| R3 | orange | Pi pin 15 (GPIO22) | right driver AIN1, jumpered to BIN1 |
| R4 | blue | Pi pin 16 (GPIO23) | right driver AIN2, jumpered to BIN2 |
| M2a, M2b | as fitted | left driver BOUT1, BOUT2 | left rear motor |
| M3a, M3b | as fitted | right driver AOUT1, AOUT2 | right front motor |
| M4a, M4b | as fitted | right driver BOUT1, BOUT2 | right rear motor |
| P1 | red | motor pack plus | INA219 `Vin+` terminal |
| P2 | red | INA219 `Vin-` terminal | VM on both drivers |
| P3 | black | motor pack minus | ground rail, both drivers' GND |

The INA219 sits in the plus wire so that Lesson 3 can measure current. Read its terminal names off the board. Each motor has its own bridge because one motor can stall at 1.2 A at 4.5 V by Adafruit's measurement, which is all one bridge is rated for.

Run `checkout.py motors` with the wheels up. **All four wheels must turn the way the tool says**, two at a time. Fix any that do not by swapping that motor's two wires. This is the check Build Session A breaks on purpose.

### Step 2: weigh and predict (8 min)

1. Weigh the complete rover with both batteries. Measure the track width, center of left tread to center of right. Balance the rover on a ruler edge to find its center of gravity, and estimate its height above the floor.
2. Stall torque: Adafruit lists 0.4 kg·cm at 3 V and 0.8 kg·cm at 6 V. For 4.8 V use 0.6 as an interpolation, and treat it as rough.
3. **Predict before you build the ramp** (part 5 says how). Then run:

```
python3 tools/mobility.py --mass M --wheel D --rpm R --stall-kgcm 0.6 --half-track H --cg-height C --friction 0.6
```

4. Do the first learner exercise in `code/learner_exercises.py` (`max_slope_deg`) and run `LEARNER=1 python3 -m pytest tests/test_learner_exercises.py -k lesson_1`.

### Step 3: three measurements (15 min)

**Straight line speed.** Tape two marks 2.0 m apart with a 0.5 m run-in before the first. Run `checkout.py drive --left 1 --right 1 --seconds 6` and time the rover between the marks. Three runs. Speed = 2.0 / mean time. Note how far it wandered sideways over the 2 m.

**Turn rate.** Tape an arrow on the deck. Run `checkout.py drive --left -0.6 --right 0.6 --seconds 5` and count the turns and part turns. Degrees per second = degrees turned / 5.

**Steepest slope.** Prop one end of the board on books. Slope angle from the tape measure: sin(θ) = rise / board length, so a 1.0 m board raised 0.26 m is 15 degrees. Start at 10 degrees. Put the rover on the board, pointing up, and run `checkout.py drive --left 0.6 --right 0.6 --seconds 4`. Raise the board 3 cm at a time until the rover fails to climb. **Stand so that you can catch it.** Write down the last angle climbed and how it failed: wheels stopped (torque), wheels spinning (grip), or front lifting (tipping).

Save your numbers on the laptop and copy the file to the Pi:

```
python3 -c "from roverlab.config import RoverConfig as C; C(mass_kg=M, wheel_diameter_m=D, track_width_m=W, max_speed_m_s=V).save('rover_config.json')"
```

### Definition of done

- All four wheels turn the commanded way, and `wiring.md` lists every wire with its ID, color and both ends.
- `build-record/rover/mobility.md` holds: mass in kg, wheel diameter and track width in m, **top speed in m/s from three timed runs over 2.0 m**, turn rate in degrees per second, and **the steepest slope climbed in degrees** beside your prediction, with the way it failed.
- `rover_config.json` holds your measured mass, wheel diameter, track width and top speed.
- The Lesson 1 learner test passes.

## 5. Predict and explain (10 min)

**The prediction.** Before Step 3, write down: the steepest slope in degrees, and which of the three limits will stop the rover. Use your own mass and wheel size. For the grip limit you must guess a friction coefficient for silicone tread on your board. Write the guess down too.

After measuring:

1. Which limit stopped it? If the wheels spun, work backward: tan(your angle) is your measured friction coefficient.
2. Your straight line speed is below the no-load speed from Stage 2. Name two reasons.
3. Perseverance's top pace is about 120 m per hour. How many seconds does your rover need for 120 m? Why is the Mars rover not simply given faster motors?

Then explain F = m x g x sin(θ) aloud for your rover on your steepest slope, term by term. Use the tutor prompt in [tutor/lesson-1.md](tutor/lesson-1.md).

## 6. Industry note (5 min)

Rover mobility is proven on the ground before launch. NASA describes extensive testing of Perseverance's wheels in the Mars Yard at JPL, a test area of prepared soil and rock, and the paper on the Mars Exploration Rover suspension lists the requirements the hardware was built to: cross a 20 cm obstacle, stay stable at 45 degrees. A requirement with a number, a test that measures it, and a record of the result is the pattern.

It still missed something. Curiosity's thin aluminum wheels began taking punctures in 2013, faster than expected. NASA's account gives two causes together: sharp rocks fixed in the ground that did not move when a wheel pressed on them, and drive software that turned all six wheels at the same rate, so five wheels pushed the sixth into the rock. The first fix was route choice and driving backward. The lasting fix was software, a traction control algorithm that lets a climbing wheel speed up and the others ease off. Perseverance's wheels were then made with thicker skins and 48 gentler treads.

One way it could be better: test the control software and the mechanism together on the worst terrain you can find, not each alone on average terrain. Your slope test today does that in miniature: motors, driver, battery and tread, all at once.

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): mass, top speed, turn rate, predicted and measured steepest slope and what limited it. One photo: the rover on the ramp at its steepest climbed angle, tape measure showing the rise.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [NASA JPL podcast: How to Drive a Mars Rover](https://www.nasa.gov/podcasts/on-a-mission/how-to-drive-a-mars-rover-s4e8/) (six driven wheels, four steered, 4 to 22 minutes, sand as the hardest terrain)
- [Harrington and Voorhees, The Challenges of Designing the Rocker-Bogie Suspension for the Mars Exploration Rover, NASA NTRS 20040084284](https://ntrs.nasa.gov/citations/20040084284) (what a rocker-bogie does, 20 cm obstacles, 45 degree stability)
- [NASA: Perseverance Mars Rover Gets Its Wheels and Air Brakes](https://www.nasa.gov/solar-system/nasas-perseverance-mars-rover-gets-its-wheels-and-air-brakes/) (wheel sizes, thicker skins, 48 treads, Mars Yard testing)
- [NASA: Self-Driving Perseverance Mars Rover Takes the Wheel](https://www.nasa.gov/solar-system/nasas-self-driving-perseverance-mars-rover-takes-the-wheel) (120 m per hour, Curiosity about 20 m per hour)
- [NASA JPL podcast: A Ton of Curiosity](https://www.nasa.gov/podcasts/on-a-mission/a-ton-of-curiosity-s4e5/) (the two causes of the wheel damage, traction control)
- [NASA: Curiosity Adds Reverse Driving for Wheel Protection](https://www.nasa.gov/missions/mars-science-laboratory/curiosity-rover/curiosity-adds-reverse-driving-for-wheel-protection/) (holes found in late 2013, route change, reverse driving)
- [Maimone and others, Traction Control Design and Integration Onboard the Mars Science Laboratory Curiosity Rover, NASA NTRS 20210007638](https://ntrs.nasa.gov/citations/20210007638) (abstract only: damage from October 2013, the algorithm)
- [NASA: Fueling of NASA's Mars 2020 Rover Power System Begins](https://www.nasa.gov/missions/mars-2020-perseverance/perseverance-rover/fueling-of-nasas-mars-2020-rover-power-system-begins/) (about 110 W)
- [NASA Goddard: Space Communications: 7 Things You Need to Know](https://www.nasa.gov/centers-and-facilities/goddard/space-communications-7-things-you-need-to-know/) (4 to 24 minutes)
- [Adafruit: DC Gearbox Motor, TT Motor, 200 RPM](https://www.adafruit.com/product/3777) (measured speed and stall current, stall torque, wires)
- [Adafruit: DRV8833 DC/Stepper Motor Driver Breakout](https://www.adafruit.com/product/3297) (1.2 A per bridge, 2.7 to 10.8 V, header to solder)
- [gpiozero source: pin data and Motor class](https://github.com/gpiozero/gpiozero) (header pin numbers, the forward and backward pin pair)

Mars surface gravity of 3.71 m/s/s is a standard reference value. What was confirmed at a source and what is still open is in [TO-VERIFY.md](TO-VERIFY.md).
