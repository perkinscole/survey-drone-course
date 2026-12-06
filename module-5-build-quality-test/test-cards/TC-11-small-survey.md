# TC-11: Survey pattern at reduced size over the tarp

Copy to `build-record/test-cards/` before writing on it. Everything above the line "Filled in during and after the test" is fixed before the test. Fill the blanks in that part in ink before you start.

|  |  |
| --- | --- |
| Card | TC-11 |
| Type | Flight |
| Mission requirements | MR-2, MR-3, MR-4, MR-5, MR-6, MR-7 |
| Props | On |

## Objective

Does the aircraft fly the survey pattern by itself at 60 m and 5 m/s over the tarp target, with the payload logging a position for every photo?

## Configuration

|  |  |
| --- | --- |
| Takeoff weight (from weight and balance sheet) | ______ g |
| Firmware | ArduPilot Copter ______ |
| Parameter file | Baseline ______ . Changes for this card: none. Mission file: ______ (the reduced-size mission from Module 4) |
| Battery ID and starting voltage | ______ , ______ V |
| Payload | ______ |

## Preconditions

- [ ] TC-05 to TC-10 passed
- [ ] Design rule 4 gate met: certificate, registration and marking, Remote ID broadcasting, written site permission
- [ ] Power check and flight check from SAFETY.md done. Airspace checked today. Wind 8 m/s or less, no rain or snow
- [ ] Preflight inspection (checklist Part A, current revision) passed today, zero open NCRs
- [ ] Site is open ground away from wildlife and people, not the survey site. People behind the pilot and at least 10 m from the aircraft
- [ ] The 2 m x 2 m brown tarp is laid flat and weighted near the center of the pattern
- [ ] Mission: 3 parallel transects, each 60 m long, at 60 m above ground and 5 m/s, with the line spacing and photo interval from your Module 4 plan for 65% and 75% overlap (MR-5). Write them here: spacing ______ m, interval ______ s
- [ ] The whole pattern fits inside the survey fence and inside the clear area
- [ ] Battery full. Payload logger started, storage has room
- [ ] Mission flown in SITL (TC-04) with flight time ______ min

## Steps

1. Upload the mission. Read it back from the aircraft and check the waypoint count, height and speed on the ground station.
2. Take off in Loiter. Climb to 10 m. Check control.
3. Switch to Auto. Say aloud what you expect: climb to 60 m, fly three lines, return.
4. Watch the aircraft, not the screen. A helper watches the screen and calls out the transect number, height and battery.
5. When the mission ends, let it return and land, or take over in Loiter at 10 m and land by hand, whichever your Module 4 mission is built for.
6. Disconnect. Read voltages. Stop the payload logger and copy the photos and the CSV.
7. Pull the autopilot log and review.
8. Check the payload data: count the photos, check that every CSV row has latitude, longitude, height and time, and find the tarp in the photos.

## Expected result (written before the test)

| Quantity or behavior | Expected | Source |
| --- | --- | --- |
| Height during transects | 60 m, within 3 m. Never below 50 m | MR-3 |
| Ground speed on transects | 5 m/s, within 0.5 m/s | AIRCRAFT.md survey speed |
| Track | Three straight lines at the planned spacing | Module 4 plan |
| Flight time | ______ min (from SITL in TC-04). Well under 12 | MR-7 |
| Battery used | ______ mAh (flight time in minutes x your TC-06 current in amps x 1000 / 60) | TC-06 log |
| Photos | Count ______ (transect length / photo spacing, x 3). Every photo has a CSV row with position and time | MR-6, Module 2 logger |
| Tarp | Visible in at least 2 photos. Width about 2 m / 0.018 m per pixel = about 110 pixels | MR-1, MR-2: ground sample distance about 1.8 cm at 60 m |
| Photo position against the tarp's known position | Within 5 m | MR-6 |

## Limits and knock-it-off criteria

| Condition | Action |
| --- | --- |
| Aircraft does not respond as commanded, or oscillates | Land at once in the current mode. If control is doubtful, switch to Land |
| Any person, animal or other aircraft enters the area | Land at once. If an animal reacts, land and leave (MR-10) |
| Pack voltage on telemetry at or below 14.0 V, or battery failsafe triggers | Land at once |
| Telemetry or radio link warning | Bring the aircraft back and land |
| Wind rises above 8 m/s, or rain or snow starts | Land. Card ends |
| You lose sight of the aircraft's orientation | Switch to RTL |
| The aircraft leaves the planned track or height | Switch to Loiter, then RTL or fly it back |
| The payload stops logging (if you can see this on the ground) | Let the flight finish. The card is no-go for the payload result. NCR |

---

**Filled in during and after the test**

Date: ________ Time: ________ Site: ________ Wind: ______ m/s Log file: ________

## Actual result

| Quantity or behavior | Actual | As expected? |
| --- | --- | --- |
| Height during transects |  |  |
| Ground speed on transects |  |  |
| Track |  |  |
| Flight time |  |  |
| Battery used |  |  |
| Photos |  |  |
| Tarp |  |  |
| Photo position against the tarp's known position |  |  |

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

This is the last card. Go for Module 6 requires every row as expected, plus TC-06 passed. Any photo without a position, or the tarp not resolved, is an NCR that must be closed before the survey.

**Go / No-go.** Reason:

NCRs raised: ________

Signed: ________ Date: ________
