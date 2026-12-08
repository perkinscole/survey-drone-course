# Module 8, Lesson 4: Multirotor and VTOL design

**Goal:** size the lift system of a multirotor from thrust stand data, and design on one page a hybrid aircraft that takes off vertically and cruises on a wing, for a 30 hectare marsh.

**Serves:** MR-4 (a site flown in sectors), MR-7 (energy and reserve), MR-8 (2.0 kg or less), MR-9 (wind), MR-10 (what happens when a motor stops), and the sight rule in [SAFETY.md](../SAFETY.md).

**You need:**

- Your Module 3 thrust stand table, typed into `code/my_thrust_table.csv` (see "Prepare ahead" in the [README](README.md))
- The quadcopter, **battery out of the aircraft and off the bench**, one 1045 propeller, the prop tool, a flat table, a steel ruler
- `my_numbers.json` and `designs/my_fixed_wing.json`
- Laptop with this module's [`code/`](code/README.md) folder
- Paper and pencil for a top view sketch

> **Battery handling.** No battery is connected in this lesson. In bench demo stage 2 one propeller is fitted by hand for a measurement. Before you fit it, put the battery in its storage box or bag, away from the bench, and unplug USB. Take the propeller off again before the lesson ends.

**This design stays on paper.** The 30 hectare aircraft is not built or flown in this course. Its flight plan is still drawn up under the existing rules, so the sectors and pilot positions in your design keep it in sight the whole time.

## 1. On the job (3 min)

A river group asks you to map a 30 hectare marsh. There is no runway and no clear strip to belly land on: reeds, water, and one dry landing pad's worth of bank. Your quadcopter needs five flights and you own two packs. A hand-launched wing covers it in one, but it has nowhere to land. A hybrid lifts off from the bank like your quadcopter and crosses the marsh like the wing. It also carries four motors it only uses for a minute and a half. Whether that trade pays is arithmetic, and today you do it.

## 2. Concept (12 min)

**Sizing a lift system.** Three numbers decide it.

- **Thrust to weight.** Full thrust of all lift motors divided by weight. The course target is **2 or more**, so hover sits near half throttle and there is thrust left to fight gusts and to climb.
- **Disc loading.** Weight divided by total rotor disc area. Lower disc loading means less hover power for the same weight. Bigger, slower propellers hover more cheaply.
- **Hover watts.** Read from your own thrust table at (takeoff mass / number of motors).

**Frame layouts.** A **quadcopter** has four rotors: fewest parts, and no spare. If one motor stops, the other three cannot hold both lift and balance. A **hexacopter** (six) or **octocopter** (eight) can have thrust and balance left with one stopped, at the cost of weight, parts and wiring. A **coaxial** layout stacks two rotors on each arm, which keeps the frame small but the lower rotor works in the upper one's wash.

**Hybrids** add vertical takeoff and landing (**VTOL**) to a wing.

![Three kinds of hybrid](diagrams/l4-concept-hybrids.svg)

- **Quadplane with separate lift:** four lift motors on booms and one forward motor. Simplest. In cruise the lift motors are dead weight and drag.
- **Tiltrotor:** rotors swing from up to forward. Less dead weight, more mechanism.
- **Tailsitter:** the whole aircraft sits on its tail and pitches over to fly.

ArduPilot Plane calls all three **QuadPlanes**. You turn the feature on with `Q_ENABLE` = 1 and choose the layout with `Q_FRAME_CLASS` and `Q_FRAME_TYPE`.

**Transition** is the change from hover to wing flight. The forward motor speeds the aircraft up while the lift motors still hold it. ArduPilot keeps the lift motors helping until the airspeed reaches `AIRSPEED_MIN`, then fades them out over `Q_TRANSITION_MS` (5 seconds by default). Its guidance is to set `AIRSPEED_MIN` **25% above the stall speed**. So the stall speed you compute in Lesson 2 becomes a parameter.

**The energy budget has two parts:**

> energy per flight = hover watts x hover seconds + cruise watts x cruise seconds, all divided by 3600

Hover is short and expensive. Cruise is long and cheap. A hybrid no longer has to be thrown, so its stall speed can be higher and its wing smaller than the Lesson 2 design.

**Picture it.** Think of a water skier starting from deep water. At rest the skier is held up by floating, which is the job of the lift motors, and the pull of the boat is the forward motor. The skis push up harder as speed builds, the way wing lift grows with speed x speed, and below a certain speed they cannot carry the skier, which is the stall speed. The start is the transition: floating does the carrying until the skis can, and `AIRSPEED_MIN` set 25% above the stall speed is the rule for when the skis are trusted. Where the picture breaks: floating costs the skier nothing and fades by itself as the skis take over, while the lift motors draw hover watts for every second of the transition and are faded out by the autopilot over `Q_TRANSITION_MS`.

## 3. Bench demo (20 min)

![Hover point and motor alignment](diagrams/l4-bench-thrust-match.svg)

### Stage 1: the hover point from your own thrust table (10 min)

1. **Predict** (part 5, prediction 1).
2. Run the tool on your quadcopter as built:

```
cd module-8-aircraft-design/code
python3 tools/hover_from_table.py my_thrust_table.csv --mass-g YOUR_MASS --motors 4 --prop-diameter 0.254 --other-w 10
```

3. Read hover thrust per motor as a percent of the highest thrust you measured, hover power, thrust to weight, and hover efficiency. Compare hover power with the value in your Module 3 budget. They come from the same table, so they should agree within a few watts.
4. Run it again with `--mass-g 1933`, the example quadplane's mass. Thrust to weight falls. Find by trial the mass at which it reaches 2.0. **That is the heaviest aircraft these four motors should lift**, and it caps the hybrid you design today.
5. Run it once with `--motors 6` and the mass raised by the weight of two more motors, speed controllers and arms (use your Module 3 weights). Read the last lines: the thrust left with one motor stopped.

### Stage 2: motor alignment (10 min)

On a quadplane the lift motors are far apart on booms, and ArduPilot's QuadPlane tips page warns that a small tilt in one motor makes the aircraft yaw. It gives a way to measure tilt that works on any multirotor. Try it on yours.

1. Battery bagged and off the bench. USB unplugged. Stand the quadcopter on a flat table.
2. Fit one propeller to motor 1 by hand.
3. Turn the propeller so it points fore and aft. Measure from each tip down to the table: h1 and h2, in millimeters.
4. Tilt in degrees = 57.3 x (h1 - h2) / 254. (The page gives it as the arcsine of the difference over the diameter, which is the same thing for small angles.)
5. Turn the propeller to point side to side and repeat.
6. Move the propeller to each of the other three motors and repeat. Take the propeller off.
7. Write the eight tilt values in `build-record/inspections/`. If the table is not flat or the legs are uneven, all four motors show the same tilt. What matters is a motor that differs from the others.

## 4. Build task (35 min)

Design a quadplane for the 30 hectare marsh. One page out.

![Quadplane layout](diagrams/l4-build-quadplane-layout.svg)

**Requirements for this design.**

| Requirement | Value | From |
| --- | --- | --- |
| Site | 30 hectares, flown in sectors | The job |
| Takeoff and landing | Vertical, from one dry pad | The site |
| Sight | Farthest point of each sector within your sight limit of the pilot position for that sector | SAFETY.md, 14 CFR 107.31 |
| Takeoff mass | 2000 g or less, and thrust to weight 2 or more on your motors | MR-8, stage 1 |
| Image detail and height | 3 cm per pixel or less, 50 m to 120 m | MR-2, MR-3 |
| Reserve | 30% of the battery left on landing | MR-7 |
| Hover time | 90 s per flight unless you can justify less | Course starting value |

1. Do predictions 2 and 3 in part 5.
2. **Write `hybrid_energy_wh`** in `code/learner_exercises.py` and test it:

```
LEARNER=1 python3 -m pytest -q tests/test_learner_exercises.py -k hybrid_energy
```

3. Copy the template and read the worked example beside it:

```
cp designs/templates/hybrid.json designs/my_hybrid.json
python3 tools/check_sheet.py designs/example_quadplane.json
```

4. **Mass.** Replace every line you have weighed: lift motors, speed controllers, propellers, battery, payload, avionics. The airframe, booms, forward motor and servos stay as guesses. Sum into `takeoff_mass_g`. If it is over your stage 1 cap, something has to go before you continue.
5. **Wing.** No hand launch, so choose a stall speed near 10 m/s and a cruise of 1.3 x stall or more:

```
python3 tools/size_wing.py --mass-g YOUR_MASS --stall 10 --cl-max 1.0 --aspect 7 --cruise 14 --tail-arm 0.6 --cd0 0.055
```

   CD0 is higher than in Lesson 2 because four stopped propellers and two booms sit in the airflow. 0.055 is a course guess. Enter wing, tail, CG (10% to 15% margin) and speeds.
6. **Lift.** From stage 1 at your new mass, enter `hover_g_per_w` (hover thrust per motor / watts per motor) and `max_thrust_per_motor_g`. Enter `hover_time_s`.
7. **Sectors.** Split the 30 hectares so that each sector's farthest point is inside your sight limit from where you stand for that flight. Draw the marsh as a rectangle on paper, mark the pad, the pilot position for each sector and the distances. Enter one sector in `mission`: its hectares, line length, farthest point and your sight limit. Moving to a second pilot position means landing, walking and taking off again. Count that in your flights.
8. **Cruise power and energy.** Run the checker. Work out `cruise_w` by hand as in Lesson 2 and enter it. Then, from the table it prints, work out the energy for one flight with your `hybrid_energy_wh` and compare with "Energy per flight, Wh".
9. **Layout.** On the top view sketch, place the four lift motors so that **the middle of the four rotors is at your CG target**. Label them motor 1 to 4 with outputs 5 to 8 as in the diagram, and the control surfaces on outputs 1 to 4. Check that each rotor disc has clear air above and below: no wing, boom or tail in the way.
10. **Autopilot notes.** Write on the page: firmware ArduPilot Plane (4.7.3 was the stable release for Pixhawk6C on 2026-12-07), `Q_ENABLE` 1, `Q_FRAME_CLASS` 1 (quad), `Q_FRAME_TYPE` 1 (X), `AIRSPEED_MIN` = 1.25 x your stall speed, and your decision on an airspeed sensor with one line of reason. Note that `Q_ASSIST_SPEED` at its default of 0 gives a pre-arm warning until you set it.
11. Print the page:

```
python3 tools/check_sheet.py designs/my_hybrid.json --markdown > ../../build-record/mission/m8-hybrid-design.md
```

   Add your sector sketch, your layout sketch and the autopilot notes to it.

### Definition of done

- `python3 tools/check_sheet.py designs/my_hybrid.json` ends with **RESULT: PASS**. A WARN on C11 has a written answer.
- **Thrust to weight is 2.0 or more** from your own thrust table, and the energy for one flight leaves **30% or more** of the battery.
- Your hand value for energy per flight is within 0.5 Wh of the checker's.
- The page states **how many flights and how many pilot positions** the 30 hectares take, and the farthest point of every sector is inside your sight limit.
- `LEARNER=1 python3 -m pytest -q tests/test_learner_exercises.py -k lesson_4` reports **2 passed**.
- Eight motor tilt values from stage 2 are in the build record.

## 5. Predict and explain (10 min)

Write these down before the step that answers them:

1. At what percent of its highest measured thrust does each motor hover on your quadcopter as built?
2. Of the energy one hybrid flight uses, what percent goes to 90 seconds of hover?
3. How many flights will your hybrid need for 30 hectares, and how many did the Lesson 1 table give your quadcopter?
4. One lift motor stops during a vertical landing. What does a quadplane with four lift motors do? What would have to be different for it to land under control?

Compare each with the result. Then explain aloud why the hybrid's wing can be smaller than your hand-launched wing's, and what you pay for that. Use [tutor/lesson-4.md](tutor/lesson-4.md).

## 6. Industry note (5 min)

Makers of survey hybrids size the lift system and the wing with a propulsion calculator before anything is built, and ArduPilot's own QuadPlane building page recommends one (eCalc) for matching motors, propellers and battery. The autopilot side is then configured from that design: frame class, motor outputs, the minimum airspeed for transition. ArduPilot's simulator has a quadplane model, so the transition can be flown in software first, as every flight behavior in this course is.

One way it could be better: calculator outputs are estimates from a motor database, and published designs often stop there. A thrust stand run on the actual motor, propeller and battery, like yours from Module 3, replaces the estimate with a measurement, and it is rarely reported. You have that table. Any design you publish should say which numbers were measured and which were guessed, as your sheet's notes do.

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): hybrid takeoff mass, thrust to weight, hover and cruise watts, energy per flight, flights and pilot positions for 30 hectares. One photo: your layout sketch with the motor numbers.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [ArduPilot Plane: QuadPlane overview](https://ardupilot.org/plane/docs/quadplane-overview.html) and [QuadPlane frame setup](https://ardupilot.org/plane/docs/quadplane-frame-setup.html) (`Q_ENABLE`, `Q_FRAME_CLASS`, `Q_FRAME_TYPE`, default Quad X motors on outputs 5 to 8 and their positions and directions). Read 2026-12-07.
- [ArduPilot Plane: QuadPlane transitions](https://ardupilot.org/plane/docs/quadplane-transitions.html) (lift motors help until `AIRSPEED_MIN`, then fade over `Q_TRANSITION_MS`, default 5000) and [assisted fixed wing flight](https://ardupilot.org/plane/docs/assisted_fixed_wing_flight.html) (`Q_ASSIST_SPEED` at its default of 0 gives a pre-arm warning). Read 2026-12-07.
- [ArduPilot Plane: tips for safe QuadPlane operation](https://ardupilot.org/plane/docs/quadplane-reliability.html) (`AIRSPEED_MIN` 25% above stall speed, airspeed sensor advice). Read 2026-12-07.
- [ArduPilot Plane: building a QuadPlane](https://ardupilot.org/plane/docs/quadplane-building.html) (clear air above and below lift rotors, eCalc) and [QuadPlane tips](https://ardupilot.org/plane/docs/quadplane-tips.html) (motor alignment measured from the propeller tips, X mixing for fore and aft booms). Read 2026-12-07.
- [ArduPilot Plane: tilt rotors](https://ardupilot.org/plane/docs/guide-tilt-rotor.html) and [tailsitters](https://ardupilot.org/plane/docs/guide-tailsitter.html). Read 2026-12-07.
- [ArduPilot firmware server, Plane stable for Pixhawk6C](https://firmware.ardupilot.org/Plane/stable/Pixhawk6C/). Read 2026-12-07.
- [FAA Helicopter Flying Handbook, chapter 2](https://www.faa.gov/sites/faa.gov/files/regulations_policies/handbooks_manuals/aviation/helicopter_flying_handbook/hfh_ch02.pdf) (induced flow through a rotor). Read 2026-12-07.
- [14 CFR 107.31, visual line of sight](https://www.ecfr.gov/current/title-14/section-107.31), [SAFETY.md](../SAFETY.md) and [MISSION.md](../MISSION.md).

What was confirmed on 2026-12-07 and what is still open are in [TO-VERIFY.md](TO-VERIFY.md). Still open and used in this lesson: the thrust to weight target of 2, the 90 second hover time, CD0 0.055 and the airframe masses are course starting values. That a quadcopter cannot keep its balance with one motor stopped, and that six or eight motors can, is stated from the geometry and was not read at a source today. Whether a given autopilot handles a stopped motor is a separate question: check ardupilot.org before you rely on it.
