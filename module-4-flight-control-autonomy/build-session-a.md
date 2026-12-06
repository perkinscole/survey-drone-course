# Build Session A: Simulator session

**Goal.** Fly the full survey mission in SITL from start to finish with the payload logger attached, four times, each with one injected failure. Then write the test cards for the real flights from what you saw.

**Serves.** MR-3, MR-4, MR-6, MR-7, MR-9. Design rule 3. SAFETY.md flight check line 6: "the behavior to be flown has already run in the simulator."

**You need**

- Laptop with SITL (Lesson 2), ground station, the module's `code/` folder
- The Module 2 payload logger, or `sitl_helpers/position_logger.py`
- `build-record/` open for writing
- Paper for a run sheet

This is the module's simulator session. No aircraft, no battery, no props, so there is no safety block. All 90 minutes are at the keyboard flying the simulated aircraft.

## 1. On the job (3 min)

Before a first flight, a test team sits in a room and flies the whole card in the simulator, then flies it again with something broken each time. The flight itself then holds few surprises, because the surprising parts already happened where nothing could be damaged. Teams that skip this meet their first GPS glitch at 60 m over water.

## 2. Build task (70 min)

### Set up (10 min)

1. Start a fresh SITL: `sim_vehicle.py -v copter --console --map -w`. At the MAVProxy prompt type `param set SIM_BATT_VOLTAGE 16.8` (SITL's default pack is 12.6 V), `param set WP_SPD 5` and `output add 127.0.0.1:14551` (the connection `inject_failure.py` uses). Repeat these three lines after every restart.
2. Load the failsafe settings from Lesson 3 if you have done it. If this session comes before Lesson 3 in your calendar, run with defaults and note that on the run sheet. You repeat runs 2 and 3 in Lesson 3 with your own settings.
3. Start the payload logger on TCP 5763 as in Lesson 2.
4. Draw a run sheet with these columns: run, injected failure, when injected, message text, seconds to action, new mode, highest height, where it landed, flight time, rows in photos.csv, anything unexpected.

### Baseline run (10 min)

5. Fly `missions/sitl_survey_3ha.waypoints` with `fly_mission.py --log run0.csv` and no failure. Fill in the run sheet. This is what normal looks like.

### Four failure runs (40 min)

Restart SITL before each run. One failure per run. Inject on the third survey line. Before each run, write your prediction in the "anything unexpected" column and cross it out afterwards if you were right.

| Run | Failure | How |
| --- | --- | --- |
| 1 | GPS glitch | `python3 -m sitl_helpers.inject_failure gps_glitch`, then `clear` after 20 seconds |
| 2 | Low battery | `python3 -m sitl_helpers.inject_failure low_battery --volts 14.3` |
| 3 | Link loss | `python3 -m sitl_helpers.inject_failure rc_loss` |
| 4 | Wind | Before takeoff: `python3 -m sitl_helpers.inject_failure wind --speed 8 --direction 270` |

The `SIM_` names in `inject_failure.py` were read in the Copter 4.7.3 SITL source. If the script still says a `SIM_` parameter does not exist, type `param show SIM_*` at the MAVProxy prompt, find the current name, add it to `CANDIDATES` in the script, and note it in TO-VERIFY.md. If it says `no heartbeat`, you have not typed the `output add` line. The failure table in Lesson 2 build task step 1 covers the rest.

For each run look for:

6. **GPS glitch.** Does the autopilot notice the position jump? What message does it print? Does the track on the map show a kink? Do the logger's rows show the jump? A position stamp that silently jumps 100 m breaks MR-6.
7. **Low battery.** From which line did it turn for home, and at what height did it fly back? Compare with the 50 m floor in MR-3.
8. **Link loss.** Same questions. Then run it once more and move the mode switch (type `mode loiter`) after clearing the failure, to practice taking control back.
9. **Wind.** 8 m/s is the MR-9 limit. Compare the flight time and the simulated battery used with the baseline. Lines flown into the wind take longer. Is the 3 hectare mission still under 12 minutes?

### Write the test cards (10 min)

10. Write two cards in `build-record/test-cards/`, using what the simulator showed. Use the Module 5 test card layout if you have reached it. Otherwise use these headings: objective, configuration (parameter file name), conditions and limits, steps, expected result with numbers, abort criteria, actual result, sign and date.

    **M4-A: first hover.** Props on. Stabilize or Loiter takeoff by hand to 1 to 2 m, hold 30 seconds, land. Expected: hover throttle 50% or less, no visible oscillation, height held within 0.5 m in Loiter. Abort: any oscillation, any drift you cannot stop with small stick input, any message. Limits: wind 4 m/s or less for a first hover, people 10 m back.

    **M4-B: short mission over the tarp.** `sitl_tarp_test_15m.waypoints` rebuilt for the real field coordinates, 15 m high, 3 m/s, fence radius set for the field, companion enabled with `--min-height 10`. Expected: takeoff, lines over the tarp, one pause with 5 burst photos at 15 m plus or minus 2 m, resume at the `WP_SPD` speed (5 m/s, not the 3 m/s before the pause), RTL, landing within 3 m of home, flight time from your SITL run plus or minus 20%. Abort: any mode you did not expect, height off by more than 3 m, pause longer than 30 seconds.

11. On each card write the SITL result you are basing the expected numbers on, and this line: **"Do not fly until certificate, registration, Remote ID and site permission are in the bag (design rule 4). If not held, this card is flown in the Module 5 flight session."**

**Definition of done**

- Five completed rows on the run sheet (baseline and four failures), each with message text, seconds to action, resulting mode and flight time.
- For every failure run the simulated aircraft ended on the ground, disarmed, at a place you can explain.
- The wind run's flight time is written beside the baseline and compared with the 12 minutes in MR-7.
- Test cards M4-A and M4-B exist with numbers in every expected-result line.

## 3. Predict and explain (10 min)

You wrote a prediction before each failure run. Count how many of the four were right. For each wrong one, say what you now understand about the autopilot that you did not before.

Then explain aloud, as if briefing a visual observer, what the aircraft will do if the radio link drops on line three of the real mission, using your run 3 numbers. Use the tutor prompt in [tutor/lesson-2.md](tutor/lesson-2.md), section "Build Session A".

## 4. Industry note (5 min)

Flight test teams write a test card for each flight: one objective, the configuration, limits, steps, expected results and abort criteria, agreed before anyone goes to the field. Expected results come from analysis and simulation, so a difference in flight is information and a reason to stop. The practice is described in public flight test references such as the FAA's Advisory Circular 90-89 for amateur-built aircraft. A common shortfall is cards with expected results too vague to fail, such as "aircraft flies normally".

One improvement: generate the expected numbers on the card directly from the simulator log, so the card and the simulation cannot drift apart. `fly_mission.py --log` gives you the file to do it from.

## 5. Log entry (5 min)

One line in [BUILD_LOG.md](../BUILD_LOG.md): the failure run that behaved least like your prediction. One photo: a screenshot of the SITL map during the wind run. Fill in the [PROGRESS.md](../PROGRESS.md) row with predictions right out of four and the wind run flight time.

### Sources

- [ArduPilot: Using simulation parameters to control the simulation](https://ardupilot.org/dev/docs/SITL_simulation_parameters.html)
- [ArduPilot: Using SITL](https://ardupilot.org/dev/docs/using-sitl-for-ardupilot-testing.html)
- [FAA Advisory Circular 90-89, Amateur-Built Aircraft and Ultralight Flight Testing Handbook](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_90-89C.pdf) (current revision 90-89C, 2/14/23)

The ArduPilot pages were read on 2026-12-06. See [TO-VERIFY.md](TO-VERIFY.md) for what was confirmed and what is still open.
