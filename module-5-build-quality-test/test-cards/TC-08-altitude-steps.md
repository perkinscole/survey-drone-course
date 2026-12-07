# TC-08: Altitude steps to 60 m

Copy to `build-record/test-cards/` before writing on it. Everything above the line "Filled in during and after the test" is fixed before the test. Fill the blanks in that part in ink before you start.

|  |  |
| --- | --- |
| Card | TC-08 |
| Type | Flight |
| Mission requirements | MR-3, MR-9 |
| Props | On |

## Objective

Does the aircraft hold position and stay controllable and visible at each height up to the 60 m survey height?

## Configuration

|  |  |
| --- | --- |
| Takeoff weight (from weight and balance sheet) | ______ g |
| Firmware | ArduPilot Copter ______ |
| Parameter file | Baseline ______ . Changes for this card: `FENCE_ALT_MAX` = 80 (m) for this card. Restore the baseline value afterward |
| Battery ID and starting voltage | ______ , ______ V |
| Payload | ______ |

## Preconditions

- [ ] TC-07 passed
- [ ] Design rule 4 gate met: certificate, registration and marking, Remote ID broadcasting, written site permission
- [ ] Power check and flight check from SAFETY.md done. Airspace checked today. Wind 8 m/s or less, no rain or snow
- [ ] Preflight inspection (checklist Part A, current revision) passed today, zero open NCRs
- [ ] Site is open ground away from wildlife and people, not the survey site. People behind the pilot and at least 10 m from the aircraft
- [ ] Airspace check confirms flight to 60 m above ground is allowed at this site today
- [ ] Wind checked at ground level. Expect more wind higher up
- [ ] A visual observer is strongly preferred for this card

## Steps

1. Take off in Loiter. Climb to 10 m directly above the takeoff area. Hold 30 seconds. Note the height shown on the ground station, satellites, and telemetry link quality.
2. Climb to 20 m. Hold 30 seconds. Note the same three things. Yaw slowly through a full turn and confirm you can always tell which way the nose points.
3. Climb to 40 m. Hold 30 seconds. Note the same. Check that you can still see the orientation. If not, this is your visual limit for this aircraft: stop here.
4. Climb to 60 m. Hold 60 seconds. Note the same. Note how far it leans into the wind.
5. Descend to 40 m, 20 m, 10 m with a 10 second hold at each. Descend straight down slowly, and add a little forward motion if it wobbles in its own downwash.
6. Land. Disarm. Disconnect. Read voltages.
7. Restore `FENCE_ALT_MAX` to the baseline. Compare parameters against the baseline: zero differences.
8. Pull the log and review.

## Expected result (written before the test)

| Quantity or behavior | Expected | Source |
| --- | --- | --- |
| Height hold at each step | Within 2 m of the commanded height | Course limit |
| Position hold at 60 m | Within about 3 m, leaning into the wind | MR-6 allows 5 m |
| Telemetry link at 60 m | Connected, no dropouts | Module 4 range check |
| Orientation visible at 60 m | Yes, by eye, without the screen | MR-9: aircraft in sight at all times |
| Throttle at 60 m against 10 m (CTUN.ThO) | About the same, slightly higher in wind | Reasoning: same weight, same air density at this small height change |
| Highest altitude in the log | 60 m, never above 80 m | Fence setting. MR-3 limit is 120 m |

## Limits and knock-it-off criteria

| Condition | Action |
| --- | --- |
| Aircraft does not respond as commanded, or oscillates | Land at once in the current mode. If control is doubtful, switch to Land |
| Any person, animal or other aircraft enters the area | Land at once. If an animal reacts, land and leave (MR-10) |
| Pack voltage on telemetry at or below 14.0 V, or battery failsafe triggers | Land at once |
| Telemetry or radio link warning | Bring the aircraft back and land |
| Wind rises above 8 m/s, or rain or snow starts | Land. Card ends |
| You lose sight of the aircraft's orientation | Switch to RTL |
| You cannot tell the aircraft's orientation | Stop climbing. Descend until you can. That height is your limit |
| The aircraft cannot hold position against the wind at any step | Descend to the last good height, return and land |

---

**Filled in during and after the test**

Date: ________ Time: ________ Site: ________ Wind: ______ m/s Log file: ________

## Actual result

| Quantity or behavior | Actual | As expected? |
| --- | --- | --- |
| Height hold at each step |  |  |
| Position hold at 60 m |  |  |
| Telemetry link at 60 m |  |  |
| Orientation visible at 60 m |  |  |
| Throttle at 60 m against 10 m (CTUN.ThO) |  |  |
| Highest altitude in the log |  |  |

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

Go for TC-09 requires stable hold and clear visibility at 60 m. If your visual limit is below 60 m, raise an NCR against MR-3 and decide the survey height in writing. It may not go below the 50 m floor in MR-3. Do not fly a survey higher than you can see.

**Go / No-go.** Reason:

NCRs raised: ________

Signed: ________ Date: ________
