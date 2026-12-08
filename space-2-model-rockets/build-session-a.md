# Space 2, Build Session A: flight simulator and first flights

**This is the module's simulator and flight session.** You write a simulator, predict the kit's flights, fly it at a club launch, measure how high it went, and fit the one number the simulator could not know.

**Goal:** a simulator of your own that passes its tests, a prediction written before each flight, two or more measured flights, and **a drag coefficient fitted to your measurements**.

**Serves:** SR-2, SR-4, SR-5 and SR-9: the motor can lift the rocket, it leaves the rod fast enough, the delay puts ejection near the peak, and every flight has a card with the prediction written first.

**You need:**

- The kit, with a margin of 1.0 caliber or more from Lesson 2
- Laptop with this module's [code/](code/README.md) folder and your numbers in `rocketlab/my_rocket.py`
- For the flights: the motors the kit allows, flame-resistant recovery wadding, the altimeter from [parts.md](parts.md) and its instructions, the launch set, spare batteries for the controller
- A protractor, a drinking straw, 300 mm of thread, a small washer, tape: the inclinometer
- Tape measure, pencil, printed copies of [templates/flight-card.md](templates/flight-card.md)
- A helper, if you can bring one

> **Safety check.** Parts 1 to 3 are at the desk and no motor is handled. Part 4 is a flight day: do the launch day check in [README.md](README.md) at the field, before a motor goes into the rocket. Motors are fitted and starters installed only at the field, only as the motor's own instructions say, and only when the club's range procedure says to.

**Launch gate.** Do not go to Part 4 until all four are true: the club's own page confirms the date and place, you have read the NAR safety code at nar.org, the kit passed its swing test, and each motor you will fly is on the kit's recommended list with your liftoff mass under the maker's maximum. If no launch is scheduled, finish Parts 1 to 3 and mark Part 4 and Part 5 "waiting on launch date".

## 1. On the job (3 min)

Before a sounding rocket flies, its team has a predicted trajectory: speed at burnout, peak altitude, time of each event. After it flies, they have a measured one. The two never agree exactly, and the useful work starts there. One engineer adjusts one coefficient until the model matches, writes down the new value, and asks whether it is believable. If a drag coefficient has to triple to explain the flight, the model is missing something else. You do that today with one number.

**The idea in this session.** Thrust and mass change every instant, and drag depends on speed, which is what you are trying to find. There is no tidy formula. So you cut time into steps of a thousandth of a second, treat everything as constant inside one step, and add the steps up.

Drag is the only new equation. Read it aloud:

**D = ½ × ρ × v² × Cd × A**

- **D** is the drag force, in newtons.
- **ρ** (rho) is air density: about 1.225 kg/m³ at sea level and 15 °C.
- **v** is speed, in m/s. It is squared: **double the speed and drag is four times as large.**
- **Cd** is the drag coefficient, a pure number that stands for the rocket's shape and surface. You start with a guess of 0.6 and end the session with a measured value.
- **A** is the frontal area: the circle the air sees head on, π × d² / 4, in m².

**Sanity check:** a 25 mm rocket (A = 0.000491 m²) at 67.7 m/s with Cd 0.6: 0.5 × 1.225 × 67.7² × 0.6 × 0.000491 = **0.83 N**. The rocket then weighs 0.49 N. At burnout, drag is slowing it harder than gravity is.

**Picture it.** A car trip with a broken odometer. Once a second you read the speedometer, assume the speed holds for that second, and add speed × 1 s to a running total. The speedometer reading is **v**, the one second is **dt**, and the running total is the height **h**. The simulator does the same thing one level up as well: it reads the acceleration and adds acceleration × dt to the speed. Hold your hand out of the car window and you feel the other half: the push on it at 100 km/h is four times the push at 50, which is the **v²** in the drag equation. Where the picture breaks: speed does change inside each step, so the total is slightly wrong. The cure is a smaller step, and the proof is that halving the step no longer changes the answer.

## 2. Build task (70 min at the desk, plus the launch day)

![The simulator loop](diagrams/bsa-sim-loop.svg)

### Part 1: write the simulator (30 min)

Open `code/exercises/my_sim.py`. Write `fly`. You may import `rocketlab.motors` for `thrust_n(t)`, `mass_kg(t)` and `burn_time_s`. Write everything else yourself, and do not open `rocketlab/sim.py` until your tests pass.

Inside a loop, for each step of `dt`:

1. `thrust = motor.thrust_n(t)` and `mass = dry_mass_kg + motor.mass_kg(t)`. The motor gets lighter as it burns.
2. `net = thrust - mass * 9.80665 - drag`, where drag is the equation above and **always opposes the motion**: it points down while the rocket climbs and up while it falls.
3. `a = net / mass`
4. `v = v + a * dt`, then `h = h + v * dt`, then `t = t + dt`.

Two details. While the rocket sits on the pad and thrust is still less than weight, it does not sink into the ground: hold `h` and `v` at zero. And record three things as they happen: `v` when `t` passes the burn time, the largest `h`, and the time of that largest `h`.

```
cd space-2-model-rockets/code
LEARNER=1 python3 -m pytest -q tests/test_learner_exercises.py -k sim
```

The test flies four cases and wants your peak altitude and burnout speed **within 1%** of the reference. Then prove your step is small enough: run your `fly` with `dt=0.001` and `dt=0.0005`. If the peak moves by less than 0.5 m, the step is fine.

### Part 2: predict the kit's flights (15 min)

1. Run the reference tool with your kit's numbers, once per motor you will fly, with your weighed motor mass:

```
python3 tools/simulate.py --motor A8-3 --mass-g YOUR-MASS --diameter-mm YOUR-DIAMETER --cd 0.6 \
  --motor-mass-g YOUR-WEIGHED-MOTOR --rod-m YOUR-ROD-LENGTH --trace 0.5
```

   Add your altimeter's mass to `--mass-g` if it will fly. Measure the launch rod's length above the blast deflector and use it.

2. Read each line of the output and copy it to a flight card:
   - **liftoff mass**: must be under the maker's maximum for that motor.
   - **speed leaving the rod**: until then the rod steers the rocket. After it, only the fins do, and fins need airspeed. This course asks for **3 times your wind limit**: 12 m/s for a 4 m/s wind, which holds the tilt into the wind at rod exit to about 18 degrees.
   - **ideal speed gain**: the rocket equation from Space 1. **burnout** speed is lower. The difference is what gravity and drag took during the burn.
   - **peak altitude**.
   - **burnout to peak**: the delay you want. The motor is sold in a few delays. **Pick the one closest to this number**, from the delays the kit's list allows. Delays come about 2 s apart, so the best one is within about 1 s of the peak, where the rocket is moving at 10 m/s or less.
   - **with this delay**: the speed when the charge fires. More than 10 m/s means the wrong delay.

3. Run it again with `--cd 0.4` and `--cd 0.8`. Write all three altitudes on the card. That spread is your honest prediction: you do not know Cd yet.

### Part 3: how you will measure altitude (10 min)

![Altitude from angles](diagrams/bsa-tracking.svg)

| Method | What it is | Cost | Good | Weak |
| --- | --- | --- | --- | --- |
| Barometric altimeter | A small recorder that rides in the rocket. Air pressure falls by about 12 pascals per meter of height near sea level, and it turns the lowest pressure of the flight into a peak height | Estes Altimeter: about $44 at the maker, less at some retailers. Jolly Logic AltimeterOne: about $60. Jolly Logic AltimeterTwo: about $80 to $89 | One person. No assumption about where the rocket went | It adds mass and must fit your tube. It needs the mounting and any vent hole its instructions ask for. If the rocket is lost, so is the reading |
| One tracker with an inclinometer | You stand a measured distance from the pad and sight the peak. Height = baseline × tan(angle) + eye height | About $2 of household parts | Nothing flies. Works on any rocket | Assumes the peak is straight above the pad. A 2 degree error at 52 degrees and 100 m is 10 m |
| Two trackers | One each side of the pad, pad on the line between them. h = b × tan(A) × tan(B) / (tan(A) + tan(B)) | The same, twice | Drift along the line between the trackers cancels | Needs two helpers. Drift across the line still counts |

Every price above is from a search summary on 2026-12-08, not from a page the course opened. **Read the price, the size and the weight on the seller's page before you buy, and read the altimeter's instructions before you fly it.**

**Do both if you can:** the altimeter as the main measurement, one tracker as the cross-check. Two methods that disagree by 30 m teach you more than one method you never question.

Make the inclinometer: tape the straw along the protractor's straight edge, hang the washer on a thread from the protractor's center mark. Sight the peak through the straw, pinch the thread against the scale, read the angle. The angle above the horizon is 90 minus the reading on most protractors. Check it: sight the horizon and you should get 0.

Try the arithmetic now:

```
python3 tools/track_altitude.py --baseline 100 --angle 52 --eye 1.6
```

### Part 4: launch day (at the field)

1. Do the launch day check in [README.md](README.md). Check in with the club and say it is your first time. **The range safety officer decides what flies and when.**
2. Read the air pressure and temperature for the field from a weather report and write them on the card. Weigh the rocket if you have the scale with you.
3. Prepare the rocket exactly as its instructions say: wadding, parachute, nose cone. Fit the altimeter as its instructions say and arm it.
4. Fit the motor and its starter **as the motor's instructions say**, when and where the club's procedure says.
5. If you have a tracker, pace or tape the baseline from the pad, **across the wind**, and write it down.
6. **Check that the predicted altitude is already on the card.** Then fly.
7. During the flight, say aloud what you see: straight or tilted, into the wind or not, ejection before the peak, at it or after it. Your helper times liftoff to peak and peak to landing.
8. After recovery: read the altimeter before you touch anything else. Write the number. Inspect the rocket: fins, nose cone, shock cord, scorching inside the tube. Write what you find.
9. Fly the smallest motor first. Go up one class only if the first flight was straight and came down inside the field.
10. A misfire: follow the club's procedure, which will include disconnecting and the **60 second wait** in the safety code.

Fly **two or more** flights. Two on the same motor tell you about scatter. One each on two motors tells you whether one Cd fits both.

### Part 5: fit the drag coefficient (15 min, at the desk)

For each flight:

```
python3 tools/fit_cd.py --motor A8-3 --mass-g YOUR-MASS --diameter-mm YOUR-DIAMETER --measured-m MEASURED \
  --motor-mass-g YOUR-WEIGHED-MOTOR --pressure-hpa P --temperature-c T
```

It prints the altitude with no drag at all, the Cd that matches your measurement, and the Cd you would get if the measurement were 10 m higher or lower. If it says "No fit", your measurement is outside anything the model can produce: check the mass, the motor and the reading before you blame the model.

Write in `build-record/test-cards/s2-flight-cards.md`, for each flight: the three predicted altitudes, the measured altitude by each method, the fitted Cd and its range. Then one fitted value for the kit in `my_rocket.py` as `KIT_CD_FITTED`, and each flight in `FLIGHTS`.

### Definition of done

- Your `fly` passes its test: **within 1%** of the reference on four cases, and halving `dt` moves your peak altitude by **less than 0.5 m**.
- Every flight card has a predicted altitude at Cd 0.4, 0.6 and 0.8, **written before the flight**, and the delay you chose with the predicted speed at ejection of **10 m/s or less**.
- **Two or more flights** have a measured altitude.
- A fitted Cd for the kit is recorded with its range for ±10 m of altitude error.
- `LEARNER=1 python3 -m pytest -q tests/test_learner_exercises.py -k session_a` shows **2 passed**.

If no launch has happened yet, the first two items are done and the rest read "waiting on launch date".

## 3. Predict and explain (10 min)

**Prediction 1, before Part 2.** Without running anything: the C6 has about twice the total impulse of the B6. Will the same rocket go twice as high on it, more than twice, or less? Write your answer and one sentence of reasoning.

**Prediction 2, on each flight card.** The three altitudes, and whether ejection will be before or after the peak.

After the flights:

1. Is your fitted Cd between 0.3 and 1.0? If it is far outside, list what else could explain the altitude: mass, a motor that differed from the average curve, a tilted flight, the measurement.
2. If you flew two motors, did one Cd fit both? If the bigger motor needs a bigger Cd, what does the simulator leave out that grows with speed or with flight time?
3. Did the altimeter and the tracker agree? Which do you trust, and why?

Then explain aloud where the difference between the "ideal speed gain" and the simulated burnout speed went. Use the tutor prompt in [tutor/lesson-2.md](tutor/lesson-2.md), which covers this session.

## 4. Industry note (5 min)

Flight programs keep the prediction and the result on the same sheet, with the prediction dated first. After the flight the model is "anchored": one or two coefficients are adjusted to match the data, and the adjusted model is used for the next flight. The adjustment is recorded as a finding, not hidden in the code.

One way it could be better: a model anchored to one flight will match that flight and may match nothing else. Fit on one flight and test on another. If your Cd from the A8 flight predicts the B6 flight within 10%, you have a model. If it does not, you have a curve fit.

## 5. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): for each flight the motor, predicted altitude at Cd 0.6, measured altitude, fitted Cd. One photo: the rocket on the pad at the club launch, or the filled-in flight card.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [openrocket/motor-database](https://github.com/openrocket/motor-database) (the thrust curves the simulator reads)
- NAR Model Rocket Safety Code, revision of August 2012, rules 4, 5 and 9 (misfire wait, safe distance, wind limit), read in a reprint. Details in [TO-VERIFY.md](TO-VERIFY.md)
- [14 CFR 101.22 and 101.23](https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-101/subpart-C), read through the eCFR API on 2026-12-08
- Altimeter products and prices: search summaries only, listed in [TO-VERIFY.md](TO-VERIFY.md) and [parts.md](parts.md)

The drag equation, standard sea level air density and the pressure change with height are textbook physics. Every worked number on this page was produced by the code in [code/](code/README.md) and is pinned by a test. **The simulator has not been compared with a real flight. Yours will be the first.**
