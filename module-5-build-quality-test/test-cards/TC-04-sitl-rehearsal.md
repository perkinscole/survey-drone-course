# TC-04: SITL rehearsal of every flight card

Copy to `build-record/test-cards/` before writing on it. Everything above the line "Filled in during and after the test" is fixed before the test. Fill the blanks in that part in ink before you start.

|  |  |
| --- | --- |
| Card | TC-04 |
| Type | SITL |
| Mission requirements | Design rule 3, MR-3, MR-4, MR-7 |
| Props | Off |

## Objective

Has every behavior on TC-05 to TC-11 run in the simulator, from its card, with the same parameter baseline, before it runs on the aircraft?

## Configuration

|  |  |
| --- | --- |
| Takeoff weight (from weight and balance sheet) | ______ g |
| Firmware | ArduPilot Copter ______ |
| Parameter file | Baseline ______ . Changes for this card: per card: the same changes each flight card lists |
| Battery ID and starting voltage | ______ , ______ V |
| Payload | ______ |

## Preconditions

- [ ] TC-01 to TC-03 passed
- [ ] SITL installed and running the same Copter version as the aircraft, or the difference written down
- [ ] Baseline parameter file loaded into SITL. Parameters that describe hardware will not all apply. Note any SITL refuses

## Steps

1. For each flight card in turn, read its steps and fly them in SITL exactly as written, including its parameter changes.
2. For each, trigger at least one of its knock-it-off actions on purpose (for example switch to Land mid-hover, or switch to RTL mid-transect) and confirm the response.
3. After each, run `log_summary.py` on the SITL log and open the log in a viewer. Practice the full review.
4. For TC-10, confirm in SITL that the fence breach happens near the set radius and that the fence action is the one you set.
5. For TC-11, confirm the mission file is the reduced-size one and that the waypoints, height and speed shown in the ground station match the card.
6. Sign the line for each card in the table below.

## Expected result (written before the test)

| Quantity or behavior | Expected | Source |
| --- | --- | --- |
| TC-05 in SITL | Takes off, holds 2 m for 60 s, lands | Module 4 SITL results |
| TC-06 in SITL | Holds position for 12 minutes. (SITL battery numbers are a model. Do not use them for MR-7) | Module 4 |
| TC-07 in SITL | Flies the box at about 2 m/s and returns to the start | Module 4 |
| TC-08 in SITL | Holds each height step. Stops at or below 60 m | Module 4 |
| TC-09 in SITL | Climbs to the RTL altitude, returns, lands at home | ArduPilot RTL Mode page |
| TC-10 in SITL | Fence breach reported near 40 m from home. Action as set | ArduPilot Cylindrical Fence page |
| TC-11 in SITL | Flies all transects at 60 m and 5 m/s and returns. Flight time ______ min (write it down. It is your estimate for the real flight) | Module 4 mission |

## Limits and knock-it-off criteria

| Condition | Action |
| --- | --- |
| SITL behavior differs from the card's expected behavior | Do not fly that card outdoors. Find out whether the card, the parameters or your understanding is wrong |

---

**Filled in during and after the test**

Date: ________ Time: ________ Site: ________ Wind: ______ m/s Log file: ________

## Actual result

| Quantity or behavior | Actual | As expected? |
| --- | --- | --- |
| TC-05 in SITL |  |  |
| TC-06 in SITL |  |  |
| TC-07 in SITL |  |  |
| TC-08 in SITL |  |  |
| TC-09 in SITL |  |  |
| TC-10 in SITL |  |  |
| TC-11 in SITL |  |  |

## SITL sign-off per card

| Card | SITL date | SITL log file | Knock-it-off action tried | Signed |
| --- | --- | --- | --- | --- |
| TC-05 |  |  |  |  |
| TC-06 |  |  |  |  |
| TC-07 |  |  |  |  |
| TC-08 |  |  |  |  |
| TC-09 |  |  |  |  |
| TC-10 |  |  |  |  |
| TC-11 |  |  |  |  |


## Deviations

Anything not done as written, and why.

## Go or no-go

A flight card is go for outdoor flight only when its line below is signed. Unsigned lines are carried over with a date.

**Go / No-go.** Reason:

NCRs raised: ________

Signed: ________ Date: ________
