# TC-10: Failsafe demonstration: geofence at a small radius

Copy to `build-record/test-cards/` before writing on it. Everything above the line "Filled in during and after the test" is fixed before the test. Fill the blanks in that part in ink before you start.

|  |  |
| --- | --- |
| Card | TC-10 |
| Type | Flight |
| Mission requirements | MR-9, MR-10 |
| Props | On |

## Objective

When the aircraft crosses a geofence, does it report the breach and take the set action by itself?

## Configuration

|  |  |
| --- | --- |
| Takeoff weight (from weight and balance sheet) | ______ g |
| Firmware | ArduPilot Copter ______ |
| Parameter file | Baseline ______ . Changes for this card: `FENCE_ENABLE` = 1, `FENCE_TYPE` = 3 (maximum altitude plus circle around home), `FENCE_RADIUS` = 40 (m), `FENCE_ALT_MAX` = 30 (m), `FENCE_ACTION` = 1 (RTL or Land). ArduPilot's lowest allowed radius is 30 m. Restore the baseline values afterward |
| Battery ID and starting voltage | ______ , ______ V |
| Payload | ______ |

## Preconditions

- [ ] TC-09 passed
- [ ] Design rule 4 gate met: certificate, registration and marking, Remote ID broadcasting, written site permission
- [ ] Power check and flight check from SAFETY.md done. Airspace checked today. Wind 8 m/s or less, no rain or snow
- [ ] Preflight inspection (checklist Part A, current revision) passed today, zero open NCRs
- [ ] Site has at least 100 m of clear open ground in every direction from the takeoff mark, away from wildlife and people
- [ ] A ground marker at 40 m from the takeoff mark in the direction you will fly, and one at 60 m
- [ ] Fence parameters set as above and read back from the aircraft
- [ ] `AVOID_ENABLE` read from the aircraft: ______ . ArduPilot's Fences page says that in Loiter the copter tries to stop at the fence, and declares a breach only if it still passes it. The Cylindrical Fence page says this stopping depends on avoidance being set up, and the fence bit of `AVOID_ENABLE` is bit 0, value 1. Write your expectation for run 1 to match what you read
- [ ] `FENCE_OPTIONS` read from the aircraft: ______ . Bit 0 (value 1) must be clear. If it is set, the autopilot refuses the pilot's mode changes after a breach until the aircraft is back inside the fence, and the Loiter fallback in the knock-it-off table would not work. On Copter 4.7 the default is 0

## Steps

1. **Run 1, Loiter.** Take off in Loiter. Climb to 15 m.
2. Fly slowly, about 2 m/s, toward the 40 m marker. Say aloud what you expect at the marker.
3. Keep a steady forward stick as it approaches the marker. Do not stop it yourself. Note whether it stops short of the fence by itself or crosses and changes mode.
4. If it stopped at the fence: release the stick, fly back to 20 m from home, and go on to run 2. If it breached and returned: let it land, and run 2 is optional.
5. **Run 2, AltHold.** At 15 m and 20 m from home, switch to AltHold. The aircraft now drifts with the wind and you hold position by hand. Fly slowly toward the 40 m marker with steady forward stick.
6. When the fence acts, release the sticks. Watch the ground station message and the mode. Let it return and land by itself.
7. Note where it turned around, by eye against the markers, and later from the log.
8. Disconnect. Restore all fence parameters to the baseline. Compare parameters against the baseline: zero differences. Write the restore in the deviations box if anything differs.
9. Pull the log. Find the fence breach in the messages and the ERR entries. Measure the distance from home at the breach.

## Expected result (written before the test)

| Quantity or behavior | Expected | Source |
| --- | --- | --- |
| Run 1, Loiter | Your expectation, from `AVOID_ENABLE`: stops just inside 40 m / crosses and returns: ______ | ArduPilot Fences page: in Loiter it tries to stop at the horizontal boundary, and declares a breach if it passes it |
| Run 2, AltHold: breach | Reported on the ground station when the aircraft reaches about 40 m from home | ArduPilot Fences page: in modes other than Loiter the fence action runs when the boundary is reached. `FENCE_RADIUS` |
| Action | Mode changes to RTL. The aircraft returns and lands | `FENCE_ACTION` = 1 |
| Distance from home at the turn | Between about 35 m and 45 m | GPS position error (MR-6) and stopping distance at 2 m/s |
| Furthest distance reached | Less than 60 m | ArduPilot creates a backup fence 20 m beyond the breached one |
| After the card | All fence parameters back to baseline, zero differences | Configuration control |

## Limits and knock-it-off criteria

| Condition | Action |
| --- | --- |
| Aircraft does not respond as commanded, or oscillates | Land at once in the current mode. If control is doubtful, switch to Land |
| Any person, animal or other aircraft enters the area | Land at once. If an animal reacts, land and leave (MR-10) |
| Pack voltage on telemetry at or below 14.0 V, or battery failsafe triggers | Land at once |
| Telemetry or radio link warning | Bring the aircraft back and land |
| Wind rises above 8 m/s, or rain or snow starts | Land. Card ends |
| You lose sight of the aircraft's orientation | Switch to RTL |
| The aircraft passes the 60 m marker without turning | Switch to RTL yourself. If that fails, switch to Loiter and fly it back. No-go: the fence is not working |

---

**Filled in during and after the test**

Date: ________ Time: ________ Site: ________ Wind: ______ m/s Log file: ________

## Actual result

| Quantity or behavior | Actual | As expected? |
| --- | --- | --- |
| Run 1, Loiter |  |  |
| Run 2, AltHold: breach |  |  |
| Action |  |  |
| Distance from home at the turn |  |  |
| Furthest distance reached |  |  |
| After the card |  |  |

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
| Fence breach entry | Present, at about 40 m from home |  |  |

## Deviations

Anything not done as written, and why.

## Go or no-go

Go for TC-11 requires the aircraft to be contained in both runs: stopped at the fence, or breach reported with an unassisted return. The parameter restore is part of the card: the card is not complete until the compare shows zero differences.

**Go / No-go.** Reason:

NCRs raised: ________

Signed: ________ Date: ________
