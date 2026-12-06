# Test card

Copy to `build-record/test-cards/YYYY-MM-DD-tc-NN-short-name.md`. Everything above the line "Filled in during and after the test" is written **before** the test.

| | |
| --- | --- |
| Card | TC-___ |
| Title | |
| Type | Ground / SITL / Flight |
| Mission requirements | |
| Written on | |

## Objective

The one question this card answers.

## Configuration

| | |
| --- | --- |
| Aircraft configuration | As weighed on (date). Takeoff weight ______ g |
| Firmware | ArduPilot Copter ______ |
| Parameter file | ______ . Changes from baseline for this card: |
| Battery ID | |
| Props | On / Off |
| Payload | Running / off |

## Preconditions

- [ ] Earlier cards passed: TC-___
- [ ] This card flown in SITL on (date): ______
- [ ] Preflight inspection passed today
- [ ] Flight cards only: design rule 4 gate met, SAFETY.md flight check done, wind ______ m/s (8 or less)

## Steps

| # | Action |
| --- | --- |
| 1 | |
| 2 | |

## Expected result (written before the test)

| Quantity or behavior | Expected | Acceptable range | Source of the expectation |
| --- | --- | --- | --- |
| | | | |

## Limits and knock-it-off criteria

If any of these happens, stop the test at once by the action shown.

| Condition | Action |
| --- | --- |
| | |

---

**Filled in during and after the test**

Date: ________ Time: ________ Site: ________ Wind: ______ m/s Log file: ________

## Actual result

| Quantity or behavior | Actual | In range? |
| --- | --- | --- |
| | | |

## Log review

| Check | Limit | Actual | OK |
| --- | --- | --- | --- |
| Vibration, worst axis peak (VIBE) | Below 30 m/s/s | | |
| Clipping (VIBE.Clip) | 0 | | |
| Lowest pack voltage (BAT.Volt) | Above 14.0 V | | |
| Hover throttle (CTUN.ThO) | 0.50 or less | | |
| GPS (NSats, HDop) | 12 or more, below 2.0 | | |
| Board voltage swing (POWR.Vcc) | 0.15 V or less | | |
| ERR messages | None unexplained | | |

## Deviations

Anything not done as written, and why.

## Go or no-go for the next card

**Go / No-go.** Reason:

NCRs raised: ________

Signed: ________ Date: ________
