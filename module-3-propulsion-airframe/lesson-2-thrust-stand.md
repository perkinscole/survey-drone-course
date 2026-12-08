# Lesson 2: Brushless motors, speed controllers and propellers, measured on a thrust stand

**Goal:** build and calibrate a thrust stand, run one kit motor through a throttle sweep, and replace the Lesson 1 guesses with measured thrust and grams per watt.

**Serves:** MR-7 (flight time and reserve), MR-8 (weight), MR-9 (wind needs spare thrust).

**You need:**

- One arm from the ARF kit with its motor and ESC, and the propeller that matches that motor
- The center of the aircraft as Module 1 left it: power distribution board, PM02, Pixhawk 6C, SiK radio. The other three ESCs unplugged or not fitted
- 5 kg bar load cell (Adafruit product 4541, the 75 mm long one), HX711 amplifier board (Adafruit product 5974), Raspberry Pi Pico H with MicroPython, the breadboard, 4 jumper wires, USB cable of 2 m or more (or a USB extension)
- Inline watt meter, one battery, cell checker, smoke stopper
- Wood: a base about 300 x 200 x 18 mm, an upright about 250 x 60 x 18 mm, a block about 60 x 40 x 30 mm, screws or two angle brackets
- Bolts to fit your load cell. The Adafruit page gives no hole or thread sizes, so measure the holes on your part before you buy bolts or drill the upright (bars of this kind often take M5 at one end and M4 at the other). A 16 mm drill bit, a saw
- Two bench clamps, a plywood shield board 12 mm or thicker and about 600 x 400 mm, string, your weighed calibration weights
- Safety glasses, a phone on a stand to film the watt meter
- Laptop with Mission Planner and this module's [`code/thrust_stand/`](code/README.md)

> **Safety check.** Do the power check in [SAFETY.md](../SAFETY.md) before connecting a battery. Props off, except the one propeller on the thrust stand, fitted only at the step that says so and under the stand rules below.

**Stand rules. Read them aloud before the first run.**

1. A 10 inch propeller at full throttle can cut to the bone and can throw a blade. Broken blades leave **in the plane the propeller spins in**. Nobody is in that plane, at any distance, while the battery is connected.
2. You sit on the motor's shaft line, behind the stand, 2 m or more back, glasses on. The shield board stands between the propeller plane and any door, seat or walkway.
3. The stand is clamped to the bench with two clamps. Pull on it hard by hand before every session.
4. The battery is connected last and disconnected first. You walk to the stand only after you have watched the propeller stop, and you disconnect the battery before touching anything.
5. Nothing loose within 1 m: no paper, rags, cables, sleeves, hair.
6. Every run is started by Motor Test with a set duration, so it ends by itself. Never hold the stand, the arm or a wire during a run.
7. Stop the session if anything is loose, vibrating or hot, or if pack voltage under load reaches 14.0 V.

## 1. On the job (3 min)

A survey team swaps to a "more efficient" propeller on a forum's advice and loses two minutes of flight time. A propulsion engineer would have put both propellers on a stand for ten minutes and read the answer off a table. Motor and propeller numbers on a product page are a claim. The stand turns them into a measurement taken with your motor, your ESC and your battery.

## 2. Concept (12 min)

![ESC, motor and propeller direction](diagrams/l2-esc-motor-prop.svg)

A **brushless motor** has coils of wire fixed to its base and magnets fixed inside the outer can, which spins with the propeller. Nothing rubs to carry current, so there is little to wear out. The cost is that something outside the motor must switch the coils on and off in step with the magnets.

That is the **electronic speed controller (ESC)**. It takes battery DC on two thick wires and drives the motor's three **phase wires** in a repeating pattern. The Pixhawk's signal lead (W9) only tells it how hard to drive. All the motor current flows battery to ESC to motor and never through the autopilot.

**KV** is the motor's speed constant: about 920 turns per minute for each volt, with no load. It is not kilovolts. On a 16 V pack an unloaded 920 KV motor would turn near 14,700 rpm. A propeller loads it and it turns slower.

**Current** is what the load decides. A bigger or steeper propeller asks for more torque, torque needs current, and current heats the motor and ESC. The ESC is rated 20 A. Watts are volts times amps, and the watt meter shows all three.

**Throttle is not thrust.** Thrust rises roughly with the square of propeller speed, so 50% throttle on the stand gives well under half of full thrust. ArduPilot corrects for this curve with the `MOT_THST_EXPO` parameter, so that its own throttle number tracks thrust. You will see the raw curve today. Module 4 sets the parameter.

**Direction.** Each propeller pushes back on the frame as a twist, called torque. Two motors spin clockwise (CW) and two counterclockwise (CCW) so the twists cancel. The autopilot turns the nose by speeding one pair and slowing the other. A propeller is shaped for one direction: the thick, rounded edge leads. Three failures follow from this:

- A motor spinning the wrong way with the right propeller pushes air up.
- The wrong propeller on a correct motor does the same.
- Both wrong makes thrust, but the twist is backwards and the aircraft spins.

Swapping any two of the three phase wires reverses a motor.

**Picture it.** Hold your flat hand out of a car window. At 30 km/h the air pushes gently, and at 60 km/h it pushes about four times as hard, not twice. Your hand is a propeller blade, the car's speed is the blade's speed through the air, and the push is the thrust. Run it backwards: a propeller turning at half its full speed makes about a quarter of full thrust, which is why 50% throttle on the stand gives well under half. Where the picture breaks: the air pushes your hand straight back, while a blade is shaped and angled to turn that push sideways into thrust along the shaft, and throttle sets how hard the ESC drives, not an exact share of full speed.

## 3. Bench demo (20 min)

Build the weighing part of the stand and prove it with known weights. No battery yet.

**Stage 1: wire the load cell, HX711 and Pico.**

![Load cell to HX711 to Pico wiring](diagrams/l2-stand-wiring.svg)

1. A **load cell** is a metal bar with strain gauges (thin resistors that change value when stretched) glued on. Bending the bar by a hair changes a voltage by a few thousandths of a volt. The **HX711** amplifies that and turns it into a 24-bit number.
2. Wire T1 to T8 as drawn. Load cell lead colors differ between makers. The colors drawn are the usual ones. If a label came with yours, follow the label. Step 5 shows whether the signal pair is right.
3. The HX711 is powered from the Pico's 3V3(OUT) pin, not 5 V, so its data pin never puts more than 3.3 V on the Pico. If your board has separate VCC and VDD pins, connect both to 3V3(OUT).
4. Copy `hx711.py`, `scale_math.py` and `main.py` from `code/thrust_stand/pico/` to the Pico with Thonny or `mpremote`.
5. On the laptop run `python3 analyze.py record --port <your port> --out bench_check.csv`. Rows of `time_ms,raw,grams,mark` scroll past. Press the free end of the bar gently with a finger: `raw` changes. If it does not, check T3 and T4.

**Stage 2: build the stand and calibrate lying down.**

![Stand layout: calibrate lying down, test standing up](diagrams/l2-stand-layout.svg)

1. Drill a 16 mm hole through the wood block, then saw the block in half through the middle of the hole. The two halves clamp the arm's carbon tube.
2. Bolt one end of the load cell to the upright, with a washer or spacer under it so the rest of the bar stands clear of the wood and is free to flex. The arrow on the cell, if it has one, points along the thrust direction.
3. Bolt the two block halves to the free end of the cell with the arm tube between them, **right beside the motor mount**. Tighten until the tube cannot turn by hand. Do not crush it. Turn the arm so the motor shaft points along the direction the cell flexes.
4. Lay the upright flat on the bench with the motor past the bench edge and clamp it. The cell now flexes up and down.
5. Type `tare`. Hang the 500 g weight by string from the motor mount (the fixed base, not the spinning can). Type `cal 500` using the weight you measured in Lesson 1, not the label.
6. Check: hang the 200 g weight alone, then 1000 g. Each reads within 2% of its true weight. Then hang 500 g and remove it three times. The zero comes back within 3 g. Write the three readings and `counts_per_gram` in the build record.

The weight hangs where thrust will act and pulls the way thrust will push. That is why you calibrate in place: any twist the long arm puts on the cell is included.

**Stage 3: stand it up.**

1. Screw the upright to the base. Clamp the base to the bench with two clamps so the motor shaft is level and the propeller plane crosses no seat or door.
2. Type `tare` again. Standing up changed what part of the arm's weight the cell feels. The scale factor did not change.

## 4. Build task (35 min)

Measure the propulsion for the survey aircraft: thrust, volts, amps, watts and grams per watt at each throttle step.

![Power and signal chain](diagrams/l2-stand-power.svg)

1. Connect the chain as drawn: battery, watt meter, PM02 (W1), power distribution board, this one ESC. This ESC's signal lead goes to Pixhawk main output 1 (W9). The other three ESCs are unplugged from the board. Mission Planner connects over the SiK radio (W7) so the laptop can sit 2 m back.
2. **First power-up, no propeller, smoke stopper in line.** Do the power check. Connect. The ESC beeps. In Mission Planner open Setup, Optional Hardware, Motor Test. Press the safety switch on the GPS if your setup uses it. Set Throttle to 10% and press **Test motor A**. The motor spins for a few seconds and stops by itself. If it does not turn, raise to 12%, then 15%.
3. Read the KV number printed on the motor and write it in the record. Holybro lists 920. Note the spin direction. Motor A is motor 1, front right, which must turn counterclockwise seen from above (from the propeller side). If you are testing a different arm, use the [motor layout](diagrams/a-motor-layout.svg). If it is wrong, disconnect the battery and swap two phase wires, or leave it and note it for Build Session A.
4. Disconnect the battery. Remove the smoke stopper: it cannot pass motor current. Fit the propeller that matches this motor's direction and lock it as the kit shows. Holybro's guide shows the hub twisting onto the motor's threaded shaft with a clip-on retainer, and the twist direction depends on the thread. Tug the propeller along the shaft: it must not lift off. Set up the shield. Start the phone filming the watt meter. Go to your seat. Glasses on.
5. Write your predictions (part 5) now.
6. Connect the battery, walk back, and wait for the stand to settle. Type `tare`. Read idle volts and amps off the meter: this is the throttle 0 row.
7. For each step of 10, 20, 30, 40, 50, 60 and 70%: type `mark 30` (the step's number), set Throttle % to match and Duration to 5 seconds if your version shows that field, press **Test motor A**, and watch from your seat. Wait 20 seconds between steps.
8. If the stand has stayed still and nothing is hot, do 85% and 100% for 3 seconds each, with a full minute between. If you are not sure, stop at 70% and say so in the record.
9. Disconnect the battery. Check its cell voltages. Feel the motor: warm is normal, too hot to hold means stop.
10. From the phone video, type `throttle_pct,volts,amps` for each step into a meter CSV, including the 0 row. See `sample_meter_SYNTHETIC.csv` for the layout.
11. Run `python3 analyze.py table --stream <your stream> --meter <your meter> --takeoff-g <your Lesson 1 total>`.
12. Rerun `weight_budget.py` with `--g-per-w` and `--max-thrust-g` set to your measured values.
13. File the two CSVs and both outputs in `../build-record/test-cards/` as the thrust stand test card.

**Definition of done**

- Calibration check: 200 g, 500 g and 1000 g each read within 2%.
- A table with at least seven throttle steps, each with thrust in grams, volts, amps, watts and grams per watt.
- Three numbers written in the build record: full thrust of one motor in grams, thrust to weight (4 x full thrust / takeoff weight), and grams per watt at your hover thrust.
- Hover minutes to the 30% reserve recalculated from measured values and compared with MR-7.

## 5. Predict and explain (10 min)

At step 5, before any propeller run, write down:

1. Full thrust of one motor, in grams. Lesson 1 says how much you need.
2. The raw throttle percent at which one motor makes your hover thrust.
3. Grams per watt at hover thrust. Lesson 1 guessed 7.0.
4. Which is higher: grams per watt at 30% or at 100%?

After the sweep, mark each prediction and compare with Lesson 1's estimate. Then explain the whole chain aloud, from the battery to the air, with [tutor/lesson-2.md](tutor/lesson-2.md).

Finish `mission_verdict` in `analyze.py` (marked `TODO(learner)`). It makes you decide what "hover throttle 50% or less" means now that you have seen that throttle and thrust are different things.

## 6. Industry note (5 min)

Motor and propeller makers publish static thrust tables, and open collections such as the UIUC Propeller Data Site publish wind tunnel measurements of small propellers. Integrators still re-test on their own stands, because a table is only true for its test conditions: supply voltage, ESC, air temperature, how close the stand's structure is to the propeller. ArduPilot's own documentation asks for thrust stand data before the thrust curve parameter is set.

One way to do it better: published tables rarely state how the voltage was held, what ESC and settings were used, or how much the readings scatter. A table that carried its test conditions and a spread per row would let you judge whether a 5% difference between two propellers is real. Record yours: pack voltage at start and end, room temperature, and the distance from the propeller to the nearest obstruction.

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): full thrust, thrust to weight, grams per watt at hover, and what went wrong on the way. One photo: the stand, shield and seat position from above or behind.
- Fill in the row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [ArduPilot Copter: Connect ESCs and Motors](https://ardupilot.org/copter/docs/connect-escs-and-motors.html): motor order, Motor Test letters, propeller direction, reversing a motor by swapping two leads. Checked on the live page on 2026-12-06.
- [ArduPilot Copter: Setting Motor Range](https://ardupilot.org/copter/docs/set-motor-range.html): where Motor Test is in Mission Planner, props off, throttle percent. Checked against the page source.
- [ArduPilot Copter: Motor Thrust Scaling](https://ardupilot.org/copter/docs/motor-thrust-scaling.html): `MOT_THST_EXPO` and the request for thrust stand data. Checked against the page source.
- [ArduCopter motor_test.cpp](https://github.com/ArduPilot/ardupilot/blob/master/ArduCopter/motor_test.cpp): the test ends on a timeout, percent throttle maps straight onto the ESC signal range, and the test is refused until the radio is calibrated. Read directly.
- [robert-hh/hx711](https://github.com/robert-hh/hx711): a known MicroPython HX711 driver. The small driver in `code/` follows the same clocking method. Read directly.
- [Raspberry Pi Pico pinout drawing](https://github.com/raspberrypi/documentation/blob/develop/documentation/asciidoc/microcontrollers/pico-series/images/pico-pinout.svg): GP16 is pin 21, GP17 is pin 22, 3V3(OUT) is pin 36, GND is pin 38. Read 2026-12-06.
- [Holybro propeller retainer installation guide](https://docs.holybro.com/drone-development-kit/px4-development-kit-x500v2/propeller-retainer-installation-guide): how the kit propellers attach. Read 2026-12-06.
- [Adafruit HX711 breakout](https://www.adafruit.com/product/5974): the usual load cell colors (red E+, black E-, white and green on A- and A+) and the split analog and digital supply copied from the SparkFun board. Read 2026-12-06.
- [Adafruit 5 kg strain gauge load cell, product 4541](https://www.adafruit.com/product/4541): the load cell PARTS.md buys. The page was read on 2026-12-06 for price and stock. It gives no hole or thread sizes, so the bolt sizes are measured on the part. See [TO-VERIFY.md](TO-VERIFY.md).
- [UIUC Propeller Data Site](https://m-selig.ae.illinois.edu/props/propDB.html): cited from memory, see TO-VERIFY.md.
