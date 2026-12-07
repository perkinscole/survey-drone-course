# Module 8: facts to verify

Written 2026-12-07. Each fact in this module is in one of two lists. **Confirmed** means the page itself was opened that day and the statement was read on it. **Still unverified** means it was not, with the reason and what to do about it.

## Confirmed

All read on 2026-12-07.

| Claim | Where it is used | Source opened |
| --- | --- | --- |
| Lift = 1/2 x air density x speed squared x wing area x CL. "Doubling of the airspeed will result in four times the lift." Aspect ratio and induced drag. L/D. Dihedral and lateral stability. Longitudinal stability depends on the position of the CG | Lessons 1, 2, 3, quiz | [FAA Pilot's Handbook of Aeronautical Knowledge, chapter 5](https://www.faa.gov/sites/faa.gov/files/07_phak_ch5_0.pdf) |
| CG limits, moments and arms, and the effect of CG position on stability and control | Lesson 3, Build Session B | [FAA Pilot's Handbook, chapter 10](https://www.faa.gov/sites/faa.gov/files/12_phak_ch10.pdf) |
| Induced flow through a rotor. A rotor becomes more efficient with forward speed (translational lift) | Lessons 1, 4 | [FAA Helicopter Flying Handbook, chapter 2](https://www.faa.gov/sites/faa.gov/files/regulations_policies/handbooks_manuals/aviation/helicopter_flying_handbook/hfh_ch02.pdf) |
| Aspect ratio is span over average chord. Glide ratio is distance forward for each unit of height lost. Dihedral. Static stability | Lessons 1, 2, 3, Build Session A | [FAA Glider Flying Handbook, chapter 3](https://www.faa.gov/regulations_policies/handbooks_manuals/aviation/glider_handbook/gfh_chapter_3.pdf) |
| With ballast "the best glide ratio remains the same, but it occurs at a higher speed". Polars come from calculation or from "measurement of the sink rate at different speeds" | Lesson 2, Build Session A | [FAA Glider Flying Handbook, chapter 5](https://www.faa.gov/regulations_policies/handbooks_manuals/aviation/glider_handbook/gfh_chapter_5.pdf) |
| Approach at 1.3 x stall speed when the maker gives no figure | Lesson 2 (origin of the 1.3 cruise margin) | [FAA Airplane Flying Handbook, chapter 9](https://www.faa.gov/sites/faa.gov/files/regulations_policies/handbooks_manuals/aviation/airplane_handbook/10_afh_ch9.pdf) |
| Reynolds number bands for models: below 30,000 hand-launched gliders, which work at lift coefficients of 0.5 or less. 30,000 to 70,000 models. 70,000 to 200,000 small radio controlled models, where at the upper end sections 12% thick need no help | Lesson 2, Build Session A | [Carmichael, NASA CR-165803, 1981](https://ntrs.nasa.gov/citations/19820006186) |
| "At low Reynolds numbers, flat and cambered plates can outperform conventional airfoils" | Lesson 2 | [Koning, Romander and Johnson, NASA Ames, 2018](https://ntrs.nasa.gov/citations/20180008702) |
| ArduPilot Plane stable release is 4.7.3 and has a Pixhawk6C build | Lesson 4 | [firmware.ardupilot.org](https://firmware.ardupilot.org/Plane/stable/Pixhawk6C/) |
| `Q_ENABLE` 1 turns QuadPlane on (default 0). `Q_FRAME_CLASS` 1 quad, 2 hexa, 3 octa, 4 octaquad, 5 Y6, 7 tri, 10 tailsitter. `Q_FRAME_TYPE` 0 plus, 1 X, 2 V, 3 H. Default Quad X on outputs 5 to 8: motor 1 front right counterclockwise, motor 2 rear left counterclockwise, motor 3 front left clockwise, motor 4 rear right clockwise | Lesson 4, layout diagram, tutor prompt 4 | [QuadPlane overview](https://ardupilot.org/plane/docs/quadplane-overview.html), [frame setup](https://ardupilot.org/plane/docs/quadplane-frame-setup.html) |
| Lift motors help until `AIRSPEED_MIN`, then fade over `Q_TRANSITION_MS` (default 5000 ms) | Lesson 4 | [QuadPlane transitions](https://ardupilot.org/plane/docs/quadplane-transitions.html) |
| `Q_ASSIST_SPEED` at its default of 0 gives a pre-arm warning. -1 disables assistance | Lesson 4 | [Assisted fixed wing flight](https://ardupilot.org/plane/docs/assisted_fixed_wing_flight.html) |
| `AIRSPEED_MIN` should be 25% above stall speed. A good airspeed sensor is advised for reliability | Lessons 2, 4 | [Tips for safe QuadPlane operation](https://ardupilot.org/plane/docs/quadplane-reliability.html) |
| Lift rotors need clear air above and below. eCalc is recommended for sizing | Lesson 4 | [Building a QuadPlane](https://ardupilot.org/plane/docs/quadplane-building.html) |
| Motor alignment: measure propeller tip to table distances fore and aft and side to side. Tilt is the arcsine of the difference over the diameter. A degree or two matters for yaw | Lesson 4 bench demo | [QuadPlane tips](https://ardupilot.org/plane/docs/quadplane-tips.html) |
| Tiltrotors use `Q_TILT_ENABLE`, `Q_TILT_MASK`. Tailsitters use `Q_TAILSIT_ENABLE` | Lesson 4 concept diagram | [Tilt rotors](https://ardupilot.org/plane/docs/guide-tilt-rotor.html), [Tailsitters](https://ardupilot.org/plane/docs/guide-tailsitter.html) |
| `SERVO1_FUNCTION` 4 aileron, `SERVO2_FUNCTION` 19 elevator, `SERVO3_FUNCTION` 70 throttle, `SERVO4_FUNCTION` 21 rudder | Lessons 3, 4 | [Four channel plane setup](https://ardupilot.org/plane/docs/guide-four-channel-plane.html) |
| `RCOU` logs servo channel output values | Lesson 3 bench demo | [Copter log messages](https://ardupilot.org/copter/docs/logmessages.html) |
| Part 107 applies to civil small unmanned aircraft systems and not to aircraft flown under 49 USC 44809. Definitions of aircraft and unmanned aircraft | Build Session A | 14 CFR 107.1, 107.3 and 1.1 through the eCFR API, Title 14 as amended through 2026-11-23. [Part 107 subpart A](https://www.ecfr.gov/current/title-14/part-107/subpart-A) |
| The pilot must be able to see the aircraft throughout the flight, unaided, well enough to know its location, attitude, altitude and direction | Lessons 1, 4, Build Session B, check C12 | [14 CFR 107.31](https://www.ecfr.gov/current/title-14/section-107.31), same API and date |
| No higher than 400 ft above ground level | Build Session B | [14 CFR 107.51](https://www.ecfr.gov/current/title-14/section-107.51), same API and date |
| Recreational flyers: fly only for recreational purposes, take TRUST (free, online) and carry proof, register if the aircraft weighs 250 g (0.55 lb) or more | Build Session A | [FAA recreational flyers page](https://www.faa.gov/uas/recreational_flyers), which showed "last updated" 2026-10-29. The [TRUST page](https://www.faa.gov/uas/recreational_flyers/knowledge_test_updates) opened |
| NASA Systems Engineering Handbook link works | Lesson 1, Build Session B | [nasa.gov](https://www.nasa.gov/reference/systems-engineering-handbook/). Only the link was opened. See the next list |
| Every number the code prints | All sessions | Run on 2026-12-07: `python3 -m pytest -q` in `code/` gives 60 passed, 8 skipped. The 8 skipped are the learner's own exercises |

## Still unverified

### Safety, law and money: check these yourself

| Claim | Why it is still open | What to do |
| --- | --- | --- |
| **A hand-thrown, unpowered toy glider of a few tens of grams is not a flight under Part 107** | This is the course's reading. No FAA page was found that names hand-thrown toy gliders either way, and the definition of an unmanned aircraft in 14 CFR 107.3 is broad | 1. Read [faa.gov/uas/recreational_flyers](https://www.faa.gov/uas/recreational_flyers). 2. If in doubt, take the free TRUST test linked there and carry the certificate, and throw only for your own enjoyment, in sight, clear of people. Under 250 g needs no registration on that route. 3. Or ask the FAA's UAS support center, whose contact details are on faa.gov/uas. The throwing rules in Build Session A apply in every case |
| **All five prices in parts.md, total $17.50** | No seller's page for balsa, glue, clay or sandpaper could be opened. Every price is an estimate | Read the shelf price. The ceiling is $20 |
| **Hand launch needs a stall speed of 8 m/s or less** (the checker allows 9) | A course starting value. No source was read | Paper only in this course. Before building any hand-launched aircraft, read the maker's launch guidance for a similar airframe and start with an experienced model flyer |
| **Thrust to weight of 2 or more for lift motors** | A course starting value, consistent with Module 3. Not read at a source today | Check ArduPilot's QuadPlane building page and a propulsion calculator before buying motors for any real hybrid |
| **A quadcopter cannot keep its balance with one motor stopped, and six or eight motors can** | Stated from the geometry. Whether ArduPilot handles a stopped motor on a given frame was not read | Read ardupilot.org before relying on motor redundancy for anything |
| **`AIRSPEED_MIN` = 1.25 x a stall speed computed from a guessed CL max** | The 25% is ArduPilot's. The stall speed under it is an estimate | Paper only here. A real aircraft needs its stall speed measured at height before the parameter is trusted |

### Read as a search summary only

| Claim | Why it is still open | What the lesson has you do instead |
| --- | --- | --- |
| Range equation for battery aircraft, Hepperle, DLR, 2012 | elib.dlr.de was read as a search summary only | The form used follows from energy = power x time. A test checks that range equals endurance x speed |
| Horizontal tail volume commonly 0.30 to 0.60 or 0.5 to 1.0, vertical 0.02 to 0.08 | Read as a search summary only (university course notes) | The course rule is 0.30 to 0.80 and 0.02 to 0.08. The glider test in Lesson 3 shows what tail volume does |
| Static margin of 5% to 15% for a first design | Read as a search summary only | The course rule is 5% to 20%, aim 10% to 15%. Build Session A measures where your glider stops flying |
| Small propeller hover efficiency (figure of merit) of roughly 0.5 to 0.7 for the propeller alone | Read as a search summary only | Lesson 1 has you compute your own. The checker accepts 0.20 to 0.80 for the whole drive |

### Not read at a source: general knowledge and course starting values

| Claim | Why it is still open | What the lesson has you do instead |
| --- | --- | --- |
| Momentum theory: ideal hover power = thrust x square root of (thrust / (2 x air density x disc area)) | Standard rotor theory, not read at a source today. The FAA handbook describes induced flow in words only | Lesson 1 compares it with your measured hover power |
| Neutral point estimate: 0.25 + 0.9 x tail volume x (tail lift slope / wing lift slope) x (1 - downwash), with lift slope 2 pi AR / (AR + 2) | Standard first-pass estimate, not read at a source today. It ignores the fuselage | Lesson 3 compares it with your glider's measured aft limit |
| Drag polar CD = CD0 + CL squared / (pi x e x AR). Reynolds number = speed x chord / 0.0000146 | Standard, not read at a source today | Build Session A works CD0 back from your own glide |
| CL max 1.0 (design) and 0.7 (flat balsa), CD0 0.04 and 0.055, e 0.8 and 0.7, propulsion efficiency 0.5 | Course guesses | Run the sizer with a worse value and see whether the design survives, as the Lesson 2 industry note asks |
| Airframe, boom, servo and forward motor masses in the templates | Course guesses | Marked as guesses in each sheet's notes. Build Session B line 3 tests the sheet with them 20% high |
| Turn time 15 s, time not on lines 120 to 180 s, hover time 90 s, sight limit 400 m in the examples | Course guesses | Your own sight limit and capture time go in `my_numbers.json` |
| Battery energy per kilogram between 80 and 270 Wh, used as a sanity range in check C15 | Course guess, wide on purpose | It only catches unit errors |
| Balsa density, and so the example glider's 14 g | Not read anywhere | Build Session A step 1 has you weigh your own sheet |
| Constraint diagrams as the first step of conceptual design. Design reviews with entrance and success criteria in the NASA handbook | General knowledge. No section was read today | Named in industry notes only. Nothing is quoted |
| Wind tunnel data for a particular airfoil at your Reynolds number | The UIUC airfoil data site could not be reached | Lesson 2 keeps CL max at 1.0 and names no airfoil |
| Coaxial rotors: the lower rotor works in the upper one's wash | General knowledge | One sentence in Lesson 4. No number depends on it |

## Things found in other files

Module 8 edits nothing outside its own folder. These need a decision by whoever owns the shared files.

| File | What |
| --- | --- |
| `README.md` (course root) | The module list and week schedule do not include Module 8. This module's README says "Weeks 17 to 18", which is a guess |
| `site-src/quiz.json` | Has no area for this module. `quiz-area.json` here is ready to merge, with the id `design` |
| `PARTS.md` | The course total does not include this module's estimated $17.50 |
| `AIRCRAFT.md` | Its list of code reused by later modules could name `module-8-aircraft-design/code/sizing` |
| `VERIFY-FIRST.md` | Could carry the glider's legal status and the hand launch value from the first table above |
| `PROGRESS.md`, `BUILD_LOG.md` | The lessons tell the learner to fill in a row for each session. Check that rows for Module 8 exist |
| Module 3 weight budget | Lesson 3's industry note suggests adding a station column. Not required by anything here |
