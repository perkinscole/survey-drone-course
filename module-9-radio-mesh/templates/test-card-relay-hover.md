# TC-M9-1: Relay hover at 30 m

Copy to `build-record/test-cards/YYYY-MM-DD-tc-m9-1-relay-hover.md` before writing on it. Everything above the line "Filled in during and after the test" is fixed before the test. Fill the blanks in that part in ink before you start. The layout follows the Module 5 test card.

|  |  |
| --- | --- |
| Card | TC-M9-1 |
| Type | Flight |
| Mission requirements | MR-7, MR-8, MR-9, MR-11 |
| Props | On |

## Objective

With Node A and Node B fixed, how many of 15 probes are delivered from A to B and back while Node M hangs under the aircraft at 30 m over the launch spot, compared with Node M on the ground and on a 3 m pole?

## Configuration

|  |  |
| --- | --- |
| Takeoff weight with Node M fitted (weight and balance sheet dated ______ ) | ______ g (2000 g or less) |
| CG offset with Node M fitted | ______ mm front to back, ______ mm left to right (5 mm or less) |
| Firmware | ArduPilot Copter ______ |
| Parameter file | Baseline ______ . Changes for this card: none |
| Battery ID and starting voltage | ______ , ______ V |
| Payload | Camera payload as flown on TC-08. Node M in its pouch under the front of the rails, strap and lanyard, on its own battery, **no wire to the aircraft** |
| Mesh settings | Short range test settings on all three nodes: `SHORT_TURBO`, `lora.tx_power` 1, region `US`, stock antennas |
| Node positions | A: ______ B: ______ Distance A to B: ______ m. Between them: ______ |

## Preconditions

- [ ] TC-05 to TC-08 passed. Zero open NCRs
- [ ] Lesson 4 integration test passed with Node M in this position: satellites, `remnoise`, heading and telemetry within limits
- [ ] This card flown in SITL on (date): ______ , including return to launch from 30 m (the aircraft climbs to 60 m first)
- [ ] Design rule 4 gate met: certificate, registration and marking, Remote ID broadcasting, written site permission
- [ ] Power check and flight check from SAFETY.md done. Airspace checked today. Wind 8 m/s or less, no rain or snow
- [ ] Preflight inspection passed today, **including**: pouch strap tight, lanyard tied and too short to reach a propeller, Node M switched on, T114 antenna connectors pressed down
- [ ] Launch spot is dry open ground. Wildlife limits of MR-10 met today. People behind the pilot and 10 m or more from the aircraft
- [ ] Ground conditions `down` and `mast` already run today, direct check with Node M off was 0 of 6
- [ ] Laptop and Node A 10 m or more from the aircraft, ground station connected, probe run started
- [ ] A visual observer is strongly preferred, to note times and watch the laptop

## Steps

1. Start the probe run: 40 probes, 10 seconds apart, label `flight`.
2. Take off in Loiter. Hold at 2 m for 30 seconds. Check that the aircraft holds position and answers each stick normally at the new weight. If not, land.
3. Climb straight up to 30 m over the launch spot. Note the time on reaching 30 m.
4. Hold for 4 minutes. Do not move the aircraft sideways. Do not look at the laptop: the pilot watches the aircraft.
5. Note the time. Descend straight down slowly, with a little forward motion if it wobbles in its own downwash. Land. Disarm. Disconnect. Read voltages.
6. Pull the autopilot log. Relabel the probes sent during the hold as `up`.

## Expected result (written before the test)

| Quantity or behavior | Expected | Source |
| --- | --- | --- |
| Height during the hold | 30 m, within 3 m | TC-08 result |
| Position during the hold | Within about 3 m of the launch spot | TC-08 result |
| Time airborne | 6 minutes or less | Steps above. MR-7 allows 12 |
| Battery at landing | ______ % (must be 30% or more) | Your TC-06 hover endurance result, scaled to 6 minutes |
| Hover throttle against TC-08 | Slightly higher: ______ | Added mass ______ g on ______ g |
| Telemetry link | Connected, no dropouts | Lesson 4 integration test |
| Probes delivered during the hold | ______ of about 15 | Your prediction in Build Session B |

## Limits and knock-it-off criteria

| Condition | Action |
| --- | --- |
| Aircraft does not respond as commanded, or oscillates | Land at once in the current mode. If control is doubtful, switch to Land |
| Anything hangs or swings below the aircraft | Descend straight down and land at once |
| Any person, animal or other aircraft enters the area | Land at once. If an animal reacts, land and leave (MR-10) |
| Pack voltage on telemetry at or below 14.0 V, or battery failsafe triggers | Land at once |
| Telemetry or radio link warning | Descend and land |
| Wind rises above 8 m/s, or rain or snow starts | Land. Card ends |
| You cannot tell the aircraft's orientation | Descend until you can. Land |
| The probe run fails or the laptop needs attention | Ignore it. Finish the flight. The mesh result can be repeated, the flight attention cannot |

---

**Filled in during and after the test**

Date: ________ Time: ________ Site: ________ Wind: ______ m/s Log file: ________

Reached 30 m at (UTC): ________ Left 30 m at (UTC): ________

## Actual result

| Quantity or behavior | Actual | As expected? |
| --- | --- | --- |
| Height during the hold |  |  |
| Position during the hold |  |  |
| Time airborne |  |  |
| Battery at landing |  |  |
| Hover throttle against TC-08 |  |  |
| Telemetry link |  |  |
| Probes delivered during the hold |  |  |

| Condition | Sent | Delivered | Relayed | Delivery % |
| --- | --- | --- | --- | --- |
| down |  |  |  |  |
| mast |  |  |  |  |
| up |  |  |  |  |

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

Compare satellites and HDop with your TC-08 log. A drop with Node M on board is a finding: raise an NCR and repeat the Lesson 4 integration test.

## Deviations

Anything not done as written, and why.

## Go or no-go

**Go / No-go** for carrying Node M on any later flight. Reason:

NCRs raised: ________

Signed: ________ Date: ________
