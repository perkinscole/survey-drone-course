# TC-05: First low hover

Copy to `build-record/test-cards/` before writing on it. Everything above the line "Filled in during and after the test" is fixed before the test. Fill the blanks in that part in ink before you start.

|  |  |
| --- | --- |
| Card | TC-05 |
| Type | Flight |
| Mission requirements | MR-7, MR-8, MR-2 |
| Props | On |

## Objective

Does the aircraft lift off, hold a 2 m hover for 60 seconds under control, and land, with vibration, hover throttle and battery sag inside limits?

## Configuration

|  |  |
| --- | --- |
| Takeoff weight (from weight and balance sheet) | ______ g |
| Firmware | ArduPilot Copter ______ |
| Parameter file | Baseline ______ . Changes for this card: none |
| Battery ID and starting voltage | ______ , ______ V |
| Payload | ______ |

## Preconditions

- [ ] TC-01 to TC-03 passed. TC-04 line for TC-05 signed
- [ ] Design rule 4 gate met: certificate, registration and marking, Remote ID broadcasting, written site permission
- [ ] Power check and flight check from SAFETY.md done. Airspace checked today. Wind 8 m/s or less, no rain or snow
- [ ] Preflight inspection (checklist Part A, current revision) passed today, zero open NCRs
- [ ] Site is open ground away from wildlife and people, not the survey site. People behind the pilot and at least 10 m from the aircraft
- [ ] Battery full: 16.8 V, cells within 0.05 V

## Steps

1. Place the aircraft on level ground at the takeoff mark, nose away from you. Stand at least 10 m back.
2. Connect the battery. Wait for GPS: 12 or more satellites and no pre-arm messages.
3. Select the mode you practiced for takeoff in Module 4 (AltHold or Loiter). Arm.
4. Raise the throttle smoothly. Lift off and climb to about 2 m. Do not linger just above the ground.
5. Hold the hover for 60 seconds. Small stick inputs only. Note any drift, wobble or sound.
6. If the takeoff was in AltHold, switch to Loiter for the last 20 seconds and take your thumbs nearly off the sticks. Note whether it holds position.
7. Land gently. Disarm. Disconnect the battery.
8. Read pack and cell voltages. Touch each motor, each ESC and the battery.
9. Pull the log. Run `log_summary.py`. Open the log in a viewer and check the script's numbers against the plots, because this is the script's first real log.

## Expected result (written before the test)

| Quantity or behavior | Expected | Source |
| --- | --- | --- |
| Hover throttle (CTUN.ThO) | ______ (your prediction from Module 3 thrust data and Lesson 2 weight). Must be 0.50 or less | AIRCRAFT.md design target. ArduPilot: usually 0.2 to 0.6 |
| Hover current (BAT.Curr) | ______ A (your prediction). Must be 17.5 A or less for MR-7: 3500 mAh in 12 minutes is 17.5 A | Module 3 thrust stand, MR-7 arithmetic |
| Voltage sag at takeoff | ______ V (your prediction) | Module 3 data |
| Position hold in Loiter | Stays within about 2 m of where you left it | MR-6 allows 5 m position error |
| Vibration | Below 30 m/s/s on every axis, clipping 0 | ArduPilot Measuring Vibration page |
| Motors, ESCs, battery after flight | Warm at most. All four motors alike | Course limit |

## Limits and knock-it-off criteria

| Condition | Action |
| --- | --- |
| Aircraft does not respond as commanded, or oscillates | Land at once in the current mode. If control is doubtful, switch to Land |
| Any person, animal or other aircraft enters the area | Land at once. If an animal reacts, land and leave (MR-10) |
| Pack voltage on telemetry at or below 14.0 V, or battery failsafe triggers | Land at once |
| Telemetry or radio link warning | Bring the aircraft back and land |
| Wind rises above 8 m/s, or rain or snow starts | Land. Card ends |
| You lose sight of the aircraft's orientation | Switch to RTL |
| The aircraft tips or slides on takeoff | Throttle to zero at once. Disarm. Check motor order and prop positions (TC-02) |
| Fast wobble that grows | Land at once. Do not try to fly through it |

---

**Filled in during and after the test**

Date: ________ Time: ________ Site: ________ Wind: ______ m/s Log file: ________

## Actual result

| Quantity or behavior | Actual | As expected? |
| --- | --- | --- |
| Hover throttle (CTUN.ThO) |  |  |
| Hover current (BAT.Curr) |  |  |
| Voltage sag at takeoff |  |  |
| Position hold in Loiter |  |  |
| Vibration |  |  |
| Motors, ESCs, battery after flight |  |  |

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

## Deviations

Anything not done as written, and why.

## Go or no-go

Go for TC-06 requires hover throttle 0.50 or less, vibration below 30 m/s/s with zero clipping, hover current 17.5 A or less, and stable position hold. Hover throttle above 0.50 means the aircraft is too heavy or the propulsion is weak: no-go, NCR, back to the Module 3 weight budget.

**Go / No-go.** Reason:

NCRs raised: ________

Signed: ________ Date: ________
