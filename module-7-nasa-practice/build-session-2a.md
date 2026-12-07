# Module 7, Build Session 2A: Proving the mitigations in SITL

**This is the module's simulator session.**

**Goal:** inject the top failures from your FMEA into a simulated survey flight and show that each is detected and handled the way the table says.

**Mission requirements served:** MR-3 (height limits), MR-7 (battery reserve), MR-9 (in sight, pilot can take over), MR-10 (stop and leave).

**You need**

- Laptop with ArduPilot SITL, MAVProxy and your ground station, as set up in Module 4
- Your Module 4 survey mission and the parameter file from the real aircraft
- `build-record/verification/fmea.csv`
- A stopwatch

No aircraft, no battery. Everything in this session is simulated.

## 1. On the job (3 min)

Before a survey season, an operator updates the autopilot firmware. A failsafe parameter was renamed in the new release and their saved value was silently dropped. Nobody would find that at the bench with props off. A twenty-minute simulator run that pulls the pilot link in flight finds it at once: the aircraft keeps flying the mission where the table says it turns for home.

## 2. Build task (70 min)

### Step 1. Make the simulator match the aircraft (10 min)

1. Start SITL for a quadcopter at a location of your choice, the way Module 4 did.
2. Load the failsafe and fence parameters from the real aircraft's saved parameter file. The point is to test your settings, not the defaults. Then type `param set SIM_BATT_VOLTAGE 16.8` at the MAVProxy prompt. SITL's default pack is 12.6 V, which is already below your 14.4 V low level, and ArduPilot will not arm with a battery failsafe active (Module 4 Lesson 3). Repeat that line after every SITL restart.
3. Read back and write down the settings that matter today: the radio failsafe action, the battery failsafe voltages and actions, the fence type, ceiling, radius or polygon and action, the ground station failsafe, the return height (`RTL_ALT_M`, in meters, on Copter 4.7 and later) and `WP_SPD` (5 m/s). Use the names as your Module 4 lesson gave them.
4. In MAVProxy, list the simulation parameters you will use and confirm each exists in your version:

```
param show SIM_RC_FAIL
param show SIM_GPS1_ENABLE
param show SIM_BATT_VOLTAGE
param show SIM_WIND_SPD
```

`SIM_RC_FAIL`, `SIM_GPS1_ENABLE` and `SIM_WIND_SPD` are described on the ArduPilot simulation parameters page, and `SIM_BATT_VOLTAGE` is in the simulator's source (checked 2026-12-06 against the current development version). Names can differ in an older release. If one is missing in yours, run `param show SIM_*` and find its name there.

### Step 2. Pick the rows (5 min)

From `fmea.csv`, list every row with severity 5 or risk 10 or more whose proving test starts with `SITL:`. Order them by risk, highest first. You will get through about five. For each, copy the row's detection and mitigation claims onto a results sheet with three empty columns: predicted, observed, seconds.

### Step 3. Inject, one fault per flight (45 min, about 9 min each)

For each row:

1. **Predict.** Write what the flight mode will change to, what the aircraft will do, and how many seconds after injection.
2. Reset SITL parameters you changed in the last run. Arm, take off and start the survey mission. Wait until the aircraft is on a survey line at 60 m.
3. **Inject** and start the stopwatch. The usual ones:

| FMEA row | Injection in MAVProxy | Watch for |
| --- | --- | --- |
| Pilot link lost | `param set SIM_RC_FAIL 1` | Mode change, message on the ground station |
| GPS lost | `param set SIM_GPS1_ENABLE 0` | Position warnings, mode change, what the fence does |
| Battery low | `param set SIM_BATT_VOLTAGE 14.3` (below your 14.4 V low threshold, above the 14.0 V land-now level) | Battery failsafe message and action |
| Wind over limit | `param set SIM_WIND_SPD 12` | Drift off the line, ground speed, whether it can hold position |
| Fence breach | Switch to a manual mode and fly at the fence | Fence action, height and distance at which it acts |
| Animal reacts (abort drill) | Say "abort" aloud, then command your stop-and-leave action | Seconds from the call until the aircraft is leaving the area |

4. **Record** the mode change and the time to it. Let the response run to the end: does it land where you expect, with how much battery?
5. **Compare** with the FMEA row. Three outcomes:
   - As claimed: set `test_status` to `pass` and write the seconds in the detection column.
   - Detected but handled differently: correct the row to what happened, then decide whether what happened is acceptable.
   - Not detected, or handled badly: set `fail`. Go to Step 4 for that row.
6. Save the SITL log for the run into `build-record/verification/sitl/` with the FMEA row ID in the file name.

Run the GPS row with care and patience. Watch what the geofence does while position is lost. This is the common cause from your fault tree, and you are about to see whether the tree was right.

### Step 4. Add what is missing (10 min)

For each failed row, choose one: a parameter change, a new checklist line, a new limit, or accepting the risk with a reason. Then:

1. Make the change in SITL and re-run that injection.
2. If it passes, write the change into the FMEA mitigation column and onto a list headed "Changes to carry to the real aircraft". Do not change the real aircraft's parameters today. That is a bench job with its own check.
3. If you accept the risk, write who accepts it and why in the row. For any wildlife row, that person is you, and accepting a risk never means flying past a written MR-10 limit.

**Definition of done**

- At least **5 FMEA rows** have a SITL run behind them, each with a saved log, a predicted and an observed response, and a time in seconds from injection to response.
- Every row tested is `pass`, or is `fail` with a mitigation added and a passing re-run, or carries a written risk acceptance.
- The GPS loss run states in one sentence what the geofence did while position was lost.
- The list "Changes to carry to the real aircraft" exists, even if it is empty.

## 3. Predict and explain (10 min)

Your predictions are on the results sheet. Count how many of the five matched in both action and time to within 5 seconds.

Use [tutor/lesson-2.md](tutor/lesson-2.md) and explain the run that surprised you: what you expected, what the log shows, and which of the two was wrong, your model of the autopilot or its configuration.

## 4. Industry note (5 min)

Spacecraft teams commonly test fault responses on a testbed that runs the flight software against simulated sensors, and script the fault cases so they can be re-run for every software release. NASA's Software Engineering Handbook is the agency's public guidance on software testing. ArduPilot's own developers do the same thing at smaller scale: the project keeps an automated SITL test suite in its repository, under `Tools/autotest`. The first two sentences are from the author's knowledge. The handbook site could not be opened, see TO-VERIFY.md.

A small operator typically tests failsafes once, when the aircraft is new, by switching the transmitter off in the yard.

**One improvement.** Simulator tests check the autopilot's logic with your parameters. They do not check your wiring, your antenna placement or your receiver's failsafe setting. A stronger practice pairs each SITL row with the cheapest real-hardware check of the same thing, props off, and records both in the same FMEA row. Build Session 2B does that pairing.

## 5. Log entry (5 min)

- **BUILD_LOG.md:** one line. The fault response that did not match the table, and what you changed. Photo: a screenshot of the ground station at the moment of one failsafe.
- **PROGRESS.md:** rows tested, rows passed first time, rows changed.

### Sources

Opened and read on 2026-12-06, see [TO-VERIFY.md](TO-VERIFY.md):

- ArduPilot, Using Simulation Parameters to Control the Simulation: <https://ardupilot.org/dev/docs/SITL_simulation_parameters.html>
- ArduPilot simulator parameter table (`libraries/SITL/SITL.cpp`) and test suite (`Tools/autotest/`): <https://github.com/ArduPilot/ardupilot>

Not opened, the host could not be reached:

- NASA Software Engineering Handbook: <https://swehb.nasa.gov/>

Failsafe and fence parameter names are deliberately not repeated here. Use the names and values from your Module 4 lessons, which looked them up.
