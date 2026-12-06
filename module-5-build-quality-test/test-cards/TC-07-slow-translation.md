# TC-07: Slow translation

Copy to `build-record/test-cards/` before writing on it. Everything above the line "Filled in during and after the test" is fixed before the test. Fill the blanks in that part in ink before you start.

|  |  |
| --- | --- |
| Card | TC-07 |
| Type | Flight |
| Mission requirements | MR-4, MR-6 |
| Props | On |

## Objective

Does the aircraft fly straight lines at low speed and hold its height and heading while moving?

## Configuration

|  |  |
| --- | --- |
| Takeoff weight (from weight and balance sheet) | ______ g |
| Firmware | ArduPilot Copter ______ |
| Parameter file | Baseline ______ . Changes for this card: none |
| Battery ID and starting voltage | ______ , ______ V |
| Payload | ______ |

## Preconditions

- [ ] TC-06 passed
- [ ] Design rule 4 gate met: certificate, registration and marking, Remote ID broadcasting, written site permission
- [ ] Power check and flight check from SAFETY.md done. Airspace checked today. Wind 8 m/s or less, no rain or snow
- [ ] Preflight inspection (checklist Part A, current revision) passed today, zero open NCRs
- [ ] Site is open ground away from wildlife and people, not the survey site. People behind the pilot and at least 10 m from the aircraft
- [ ] Four ground markers set as a 20 m square, with the takeoff point at one corner

## Steps

1. Take off in Loiter. Climb to 10 m.
2. Fly forward along the first side of the square at about 2 m/s (a slow walk is about 1.4 m/s). Stop at the corner. Hold 5 seconds.
3. Fly the second side moving sideways to the right, nose still pointing the original way. Stop. Hold.
4. Fly the third side backward. Stop. Hold.
5. Fly the fourth side sideways to the left, back to the start. Hold 10 seconds.
6. Repeat the square once, turning the nose to face along each side before flying it.
7. Land. Disarm. Disconnect. Read voltages.
8. Pull the log and review.

## Expected result (written before the test)

| Quantity or behavior | Expected | Source |
| --- | --- | --- |
| Stops at corners | Stops within about 3 m and holds without drifting | Loiter behavior in SITL (TC-04) |
| Height while moving | Stays within 2 m of 10 m | Course limit |
| Heading in the first square | Nose stays within about 10 degrees of the original direction | Course limit |
| Attitude following in the log (ATT: DesRoll against Roll, DesPitch against Pitch) | Actual follows desired closely, no growing oscillation | ArduPilot Diagnosing problems using Logs page |
| Vibration while moving | Below 30 m/s/s, clipping 0 | ArduPilot Measuring Vibration page |

## Limits and knock-it-off criteria

| Condition | Action |
| --- | --- |
| Aircraft does not respond as commanded, or oscillates | Land at once in the current mode. If control is doubtful, switch to Land |
| Any person, animal or other aircraft enters the area | Land at once. If an animal reacts, land and leave (MR-10) |
| Pack voltage on telemetry at or below 14.0 V, or battery failsafe triggers | Land at once |
| Telemetry or radio link warning | Bring the aircraft back and land |
| Wind rises above 8 m/s, or rain or snow starts | Land. Card ends |
| You lose sight of the aircraft's orientation | Switch to RTL |
| The aircraft keeps drifting after the sticks are centered | Fly it back, land. Check compass and GPS in the log |

---

**Filled in during and after the test**

Date: ________ Time: ________ Site: ________ Wind: ______ m/s Log file: ________

## Actual result

| Quantity or behavior | Actual | As expected? |
| --- | --- | --- |
| Stops at corners |  |  |
| Height while moving |  |  |
| Heading in the first square |  |  |
| Attitude following in the log (ATT: DesRoll against Roll, DesPitch against Pitch) |  |  |
| Vibration while moving |  |  |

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

Go for TC-08 requires stable stops, height held within 2 m, and vibration inside limits while moving.

**Go / No-go.** Reason:

NCRs raised: ________

Signed: ________ Date: ________
