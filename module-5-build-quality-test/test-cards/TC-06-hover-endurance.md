# TC-06: Hover endurance, MR-7

Copy to `build-record/test-cards/` before writing on it. Everything above the line "Filled in during and after the test" is fixed before the test. Fill the blanks in that part in ink before you start.

|  |  |
| --- | --- |
| Card | TC-06 |
| Type | Flight |
| Mission requirements | MR-7 |
| Props | On |

## Objective

Can the aircraft at takeoff weight, with the payload running, fly for 12 minutes and land with at least 30% of the battery left?

## Configuration

|  |  |
| --- | --- |
| Takeoff weight (from weight and balance sheet) | ______ g |
| Firmware | ArduPilot Copter ______ |
| Parameter file | Baseline ______ . Changes for this card: none |
| Battery ID and starting voltage | ______ , ______ V |
| Payload | ______ |

## Preconditions

- [ ] TC-05 passed
- [ ] Design rule 4 gate met: certificate, registration and marking, Remote ID broadcasting, written site permission
- [ ] Power check and flight check from SAFETY.md done. Airspace checked today. Wind 8 m/s or less, no rain or snow
- [ ] Preflight inspection (checklist Part A, current revision) passed today, zero open NCRs
- [ ] Site is open ground away from wildlife and people, not the survey site. People behind the pilot and at least 10 m from the aircraft
- [ ] Both batteries full: 16.8 V. Battery A for part 1, battery B for part 2
- [ ] Payload running and logging, so the current drawn is the survey current
- [ ] A watch or timer, and a helper to call out time and voltage if possible

## Steps

1. **Part 1, 4 minutes, battery A.** Take off, climb to 5 m, hold in Loiter. Start the timer at liftoff.
2. Every minute, note the pack voltage and the milliamp hours used from the ground station.
3. At 4 minutes, land. Disarm. Disconnect. Read pack and cell voltages. Feel the battery and motors.
4. Arithmetic: used at 4 minutes x 3 = predicted use at 12 minutes. Percent left = (5000 minus predicted use) / 5000 x 100. Write it down.
5. **Decision:** if predicted percent left is 30% or more, continue to part 2. If it is below 30%, stop: the card is no-go without flying part 2.
6. **Part 2, 12 minutes, battery B.** Take off, climb to 5 m, hold in Loiter. Start the timer at liftoff.
7. Every 2 minutes, note the pack voltage and the milliamp hours used.
8. Land at 12 minutes, or earlier at the first knock-it-off condition. Note the exact time.
9. Disconnect. Read pack and cell voltages at once and again after 5 minutes of rest. Feel the battery: warm is normal, hot is a finding.
10. Recharge battery B and note the milliamp hours the charger puts back. Compare with the log's figure.
11. Pull the log. Run `log_summary.py` including your `check_mr7()`.

## Expected result (written before the test)

| Quantity or behavior | Expected | Source |
| --- | --- | --- |
| Part 1: used at 4 minutes | ______ mAh (your prediction from TC-05 hover current: amps x 1000 x 4 / 60) | TC-05 log |
| Part 2: used at 12 minutes | 3500 mAh or less. Your prediction: ______ mAh | MR-7: 30% of 5000 mAh is 1500 mAh left |
| Part 2: percent left at landing | 30% or more. Your prediction: ______ % | MR-7 |
| Pack voltage at 12 minutes, under load | Above 14.0 V. Your prediction: ______ V | AIRCRAFT.md land-now level |
| Lowest cell after landing, at rest | Your prediction: ______ V. All cells within 0.1 V of each other | Course limit |
| Charger put-back against log milliamp hours | Within 10% of each other | Checks the current sensor calibration |

## Limits and knock-it-off criteria

| Condition | Action |
| --- | --- |
| Aircraft does not respond as commanded, or oscillates | Land at once in the current mode. If control is doubtful, switch to Land |
| Any person, animal or other aircraft enters the area | Land at once. If an animal reacts, land and leave (MR-10) |
| Pack voltage on telemetry at or below 14.0 V, or battery failsafe triggers | Land at once |
| Telemetry or radio link warning | Bring the aircraft back and land |
| Wind rises above 8 m/s, or rain or snow starts | Land. Card ends |
| You lose sight of the aircraft's orientation | Switch to RTL |
| Milliamp hours used reaches 3500 before 12 minutes | Land at once. Record the time. MR-7 is not met |
| Battery hot to the touch after part 1 | Do not fly part 2. NCR |

---

**Filled in during and after the test**

Date: ________ Time: ________ Site: ________ Wind: ______ m/s Log file: ________

## Actual result

| Quantity or behavior | Actual | As expected? |
| --- | --- | --- |
| Part 1: used at 4 minutes |  |  |
| Part 2: used at 12 minutes |  |  |
| Part 2: percent left at landing |  |  |
| Pack voltage at 12 minutes, under load |  |  |
| Lowest cell after landing, at rest |  |  |
| Charger put-back against log milliamp hours |  |  |

## Log review

| Check | Limit | Actual | OK |
| --- | --- | --- | --- |
| Vibration, worst axis peak (VIBE.VibeX, VibeY, VibeZ) | Below 30 m/s/s. 60 or more is no-go |  |  |
| Clipping (VIBE.Clip) | 0 |  |  |
| Lowest pack voltage (BAT.Volt) | Above 14.0 V |  |  |
| Hover throttle (CTUN.ThO, median while airborne) | 0.50 or less |  |  |
| GPS (GPS.NSats, GPS.HDop) | 12 or more satellites. HDop below 1.5 good, above 2.0 no-go |  |  |
| Board voltage swing (POWR.Vcc) | 0.15 V or less |  |  |
| ERR messages | None unexplained |  |  |
| Mean current while airborne (BAT.Curr) | 17.5 A or less |  |  |
| Consumed capacity (BAT.CurrTot) | 3500 mAh or less |  |  |

## Deviations

Anything not done as written, and why.

## Go or no-go

Go for TC-07 requires part 2 to reach 12 minutes with 30% or more left and pack voltage above 14.0 V throughout. If MR-7 is not met, the choices are less weight, a shorter survey flight (reduce the area per flight in MR-4 and in the Module 6 plan), or a different battery. Raise an NCR and decide in writing. Do not change the 30% reserve.

**Go / No-go.** Reason:

NCRs raised: ________

Signed: ________ Date: ________
