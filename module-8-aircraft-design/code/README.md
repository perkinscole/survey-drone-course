# Module 8 code

A small sizing library, the command line tools the lessons call, design sheets, and tests. Python 3, standard library only. Nothing here talks to hardware, and nothing here is a flight simulator.

```
code/
  sizing/                 the library
    air.py                air density, gravity, weight from mass
    wing.py               lift equation, stall speed, wing loading, aspect ratio, Reynolds number
    drag.py               drag polar, glide ratio, power the air takes, reducing a glide throw
    rotor.py              disc loading and hover power by momentum theory
    energy.py             battery energy, endurance, the range equation for battery aircraft
    stability.py          tail volumes, neutral point, static margin
    survey.py             camera footprint, line spacing, fastest speed the camera allows, flights needed
    propulsion.py         hover numbers from a thrust stand table
    sheet.py              design sheets and the design review checks C1 to C15
  tools/
    trade_study.py        Lesson 1: quadcopter against fixed wing from your own numbers
    size_wing.py          Lesson 2 and Build Session A: wing and tail from mass and stall speed
    glide_test.py         Build Session A: glide ratio, speed and drag from timed throws
    hover_from_table.py   Lesson 4: hover power and thrust margin from your thrust table
    check_sheet.py        prints a design sheet, what follows from it, and the checks
    plant_sheet_fault.py  Build Session B: plants three errors in a sheet and seals the answer
  designs/
    templates/            empty sheets to copy: fixed_wing.json, hybrid.json, glider.json
    review_sheet.json     a complete fixed wing sheet that passes every check. The fault hunt starts from it
    example_quadplane.json, example_glider.json    worked examples
  data/
    numbers_course_guesses.json    the quadcopter's numbers as guesses. Copy to ../my_numbers.json
    thrust_table_SYNTHETIC.csv     made-up thrust table
    glide_throws_SYNTHETIC.csv     made-up glide throws
  learner_exercises.py    your four functions, marked TODO(learner)
  tests/
```

**The two files named SYNTHETIC are made up.** They exist so the tools and tests run before you have data. Do not put their numbers in a design. The masses in the design sheets are estimates, as each sheet's `notes` line says.

## Run the tests

```
cd module-8-aircraft-design/code
python3 -m pytest -q
```

Expected: 60 passed, 8 skipped. The 8 skipped tests are yours. Turn them on with:

```
LEARNER=1 python3 -m pytest -q tests/test_learner_exercises.py
```

| Test | Lesson | Passes when |
| --- | --- | --- |
| `test_lesson_1_my_numbers_are_measured` | 1 | `my_numbers.json` exists and every entry has `"measured": true` |
| `test_lesson_1_crossover` | 1 | `crossover_site_ha` is written |
| `test_lesson_2_my_fixed_wing_passes_the_wing_checks` | 2 | `designs/my_fixed_wing.json` passes checks C1 to C5 |
| `test_lesson_3_cg_limits`, `test_lesson_3_cg_from_items` | 3 | both functions are written |
| `test_lesson_3_my_fixed_wing_is_stable` | 3 | your sheet passes C6 and C7 |
| `test_lesson_4_hybrid_energy` | 4 | `hybrid_energy_wh` is written |
| `test_lesson_4_my_hybrid_passes_review` | 4 | `designs/my_hybrid.json` has no failed check |

Your own files (`my_numbers.json`, `designs/my_*.json`, `my_thrust_table.csv`, `my_throws.csv`) do not exist until you make them, so filling them in never breaks the other 60 tests.

## Units

Meters, kilograms, seconds, newtons and watts inside the library. Two exceptions, both because the rest of the course uses them: masses in a design sheet are in **grams**, and battery energy is in **watt-hours**. Field names carry the unit (`span_m`, `area_m2`, `takeoff_mass_g`, `battery_wh`). Most planted errors in Build Session B are a value in the wrong unit, and check C1 is there to catch them.

## A design sheet

One JSON file per design. Copy a template and replace every `null`.

| Field | Meaning |
| --- | --- |
| `family` | `glider`, `fixed_wing` or `quadplane` |
| `launch` | `throw`, `hand` or `vtol`. `hand` turns on check C5 |
| `mass_items_g`, `takeoff_mass_g` | one line per group of parts, and the total you state. C2 compares them |
| `wing` | `span_m`, `area_m2`, `cl_max` (the largest lift coefficient you assume the wing reaches) |
| `tail` | tailplane area, span and arm, fin area and arm. An arm runs from the wing's quarter chord to the tail's quarter chord |
| `cg_aft_of_le_m` | center of gravity, in meters aft of the leading edge of the wing's mean chord |
| `drag` | `cd0` and `oswald_e` for the drag polar. Both are assumptions until a glide test replaces them |
| `speeds` | `stall_ms` as you worked it out, and `cruise_ms`. For a glider, `cruise_ms` is the glide speed |
| `power` | battery energy, reserve fraction, propulsion efficiency (battery to air), electronics watts, and the cruise watts you state |
| `vtol` | lift rotor count and diameter, grams per watt at hover thrust, full thrust per motor, hover seconds per flight |
| `mission` | height, site per flight, line length, camera orientation, capture time, wind limit, turn and overhead times, farthest point from the pilot, your sight limit |

`camera_long_side` is `across` when the long side of the photo lies across the flight line, as on the survey quadcopter, and `along` when the camera is turned a quarter turn.

## The checks

| ID | What it checks | Rule |
| --- | --- | --- |
| C1 | Sizes are plausible | span 0.1 to 5 m, aspect ratio 3 to 15, CL max 0.2 to 1.6 |
| C2 | Mass items add up to the stated takeoff mass | within 2% |
| C3 | Stated stall speed follows from weight, wing area and CL max | within 5% |
| C4 | Cruise is well above stall | 1.3 x or more |
| C5 | A hand-launched aircraft is slow enough to throw | stall 9 m/s or less |
| C6 | Tail volumes | horizontal 0.30 to 0.80, vertical 0.02 to 0.08 |
| C7 | Static margin | 5% to 20% of chord, center of gravity ahead of the neutral point |
| C8 | Stated cruise power follows from the drag polar | within 10% |
| C9 | Energy for the flight fits in the battery with the reserve kept | reserve 30% or more (MR-7) |
| C10 | Height and image detail | 50 to 120 m (MR-3), 3 cm per pixel or less (MR-2) |
| C11 | The camera keeps 75% overlap at the ground speed, and the aircraft makes headway | from your measured capture time and the wind limit (MR-5, MR-9) |
| C12 | The whole flight stays in sight | farthest point no farther than your sight limit (MR-9) |
| C13 | Hover, for a quadplane | thrust to weight 2 or more, hover efficiency 0.20 to 0.80 |
| C14 | Takeoff mass against the limit | `mass_limit_g`, 2000 g for MR-8 |
| C15 | Battery energy is believable for the pack's weight | 80 to 270 Wh per kg |

The ranges in C4 to C7, C13 and C15 are starting rules for this course. [TO-VERIFY.md](../TO-VERIFY.md) says where each comes from and which could not be checked at a source. A WARN is a question the designer must answer in writing. A FAIL is a design that goes back.

## What the model leaves out

- The neutral point estimate is wing plus tail only. A fuselage and a propeller move the real one forward.
- The quadcopter is assumed to use hover power while flying its lines.
- Flights needed counts time on the lines plus a fixed overhead per flight. It does not add the extra leg back to where the last flight stopped.
- Air density is the sea level standard value. The Charles River is close to sea level.
- Wind is handled only as a limit on ground speed and headway. A headwind leg and a tailwind leg do not cancel in energy, and the tool does not model that.
