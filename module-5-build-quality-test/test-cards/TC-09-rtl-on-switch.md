# TC-09: Failsafe demonstration: RTL on the switch

Copy to `build-record/test-cards/` before writing on it. Everything above the line "Filled in during and after the test" is fixed before the test. Fill the blanks in that part in ink before you start.

|  |  |
| --- | --- |
| Card | TC-09 |
| Type | Flight |
| Mission requirements | MR-9, SAFETY.md flight check line 7 |
| Props | On |

## Objective

When the pilot selects return to launch (RTL), does the aircraft climb, come home and land by itself at the takeoff point?

## Configuration

|  |  |
| --- | --- |
| Takeoff weight (from weight and balance sheet) | ______ g |
| Firmware | ArduPilot Copter ______ |
| Parameter file | Baseline ______ . Changes for this card: none. Write down the RTL altitude from your parameters (`RTL_ALT_M`, in meters, on Copter 4.7 and later. `RTL_ALT`, in centimeters, on 4.6 and earlier): ______ m |
| Battery ID and starting voltage | ______ , ______ V |
| Payload | ______ |

## Preconditions

- [ ] TC-08 passed
- [ ] Design rule 4 gate met: certificate, registration and marking, Remote ID broadcasting, written site permission
- [ ] Power check and flight check from SAFETY.md done. Airspace checked today. Wind 8 m/s or less, no rain or snow
- [ ] Preflight inspection (checklist Part A, current revision) passed today, zero open NCRs
- [ ] Site is open ground away from wildlife and people, not the survey site. People behind the pilot and at least 10 m from the aircraft
- [ ] The path between the test point and home is clear of anything taller than the RTL altitude minus 10 m
- [ ] Home position on the ground station map matches the takeoff mark before arming

## Steps

1. Take off in Loiter. Climb to 10 m. Fly 30 m away from the takeoff mark.
2. Say aloud what you expect: climb to the RTL altitude, fly home, descend, land.
3. Move the RTL switch. Hands stay on the transmitter, thumbs near the sticks.
4. Watch the climb, the return and the descent. Do not touch the sticks unless a knock-it-off condition occurs.
5. After it lands and disarms itself, move the RTL switch back and select Loiter. Measure the distance from the landing spot to the takeoff mark.
6. Second run: take off, fly 30 m out, select RTL, and during the return switch back to Loiter. Confirm you have control at once. Fly back and land by hand.
7. Disconnect. Read voltages. Pull the log and review.

## Expected result (written before the test)

| Quantity or behavior | Expected | Source |
| --- | --- | --- |
| Mode on the ground station | Changes to RTL at once | Module 4 setup, TC-03 |
| Climb | Climbs to the RTL altitude before moving home (if already above it, returns at the current height) | ArduPilot RTL Mode page |
| Landing spot | Within 5 m of the takeoff mark | MR-6 position error. Home is the GPS position at arming |
| Motors after landing | Stop and disarm without pilot input | ArduPilot RTL Mode page |
| Taking back control | Switching to Loiter gives control at once | ArduPilot: change the flight mode to retake control |

## Limits and knock-it-off criteria

| Condition | Action |
| --- | --- |
| Aircraft does not respond as commanded, or oscillates | Land at once in the current mode. If control is doubtful, switch to Land |
| Any person, animal or other aircraft enters the area | Land at once. If an animal reacts, land and leave (MR-10) |
| Pack voltage on telemetry at or below 14.0 V, or battery failsafe triggers | Land at once |
| Telemetry or radio link warning | Bring the aircraft back and land |
| Wind rises above 8 m/s, or rain or snow starts | Land. Card ends |
| You lose sight of the aircraft's orientation | Switch to RTL |
| The aircraft heads anywhere other than home | Switch to Loiter, fly it back by hand, land. No-go |
| It descends toward an obstacle or a person | Switch to Loiter, move it clear, land |

---

**Filled in during and after the test**

Date: ________ Time: ________ Site: ________ Wind: ______ m/s Log file: ________

## Actual result

| Quantity or behavior | Actual | As expected? |
| --- | --- | --- |
| Mode on the ground station |  |  |
| Climb |  |  |
| Landing spot |  |  |
| Motors after landing |  |  |
| Taking back control |  |  |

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

Go for TC-10 requires an unassisted return and landing within 5 m, and control regained at once on the second run.

**Go / No-go.** Reason:

NCRs raised: ________

Signed: ________ Date: ________
