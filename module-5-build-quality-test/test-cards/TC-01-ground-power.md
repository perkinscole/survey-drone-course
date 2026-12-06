# TC-01: Ground power and configuration

Copy to `build-record/test-cards/` before writing on it. Everything above the line "Filled in during and after the test" is fixed before the test. Fill the blanks in that part in ink before you start.

|  |  |
| --- | --- |
| Card | TC-01 |
| Type | Ground |
| Mission requirements | MR-6, MR-11 |
| Props | Off |

## Objective

Does the aircraft power up cleanly, match its saved parameter baseline, and report the battery voltage correctly?

## Configuration

|  |  |
| --- | --- |
| Takeoff weight (from weight and balance sheet) | ______ g |
| Firmware | ArduPilot Copter ______ |
| Parameter file | Baseline ______ . Changes for this card: none |
| Battery ID and starting voltage | ______ , ______ V |
| Payload | ______ |

## Preconditions

- [ ] Conformity inspection complete with zero open NCRs (Lesson 1)
- [ ] Torque sign-off and weight and balance complete (Lesson 2)
- [ ] Power check from SAFETY.md done. Props off
- [ ] Smoke stopper in line

## Steps

1. Read pack and cell voltages with the cell checker. Write them down.
2. Connect the battery through the smoke stopper. Watch the smoke stopper's indicator for 5 seconds.
3. Measure pack voltage at the PM02 input with the multimeter.
4. Connect the ground station by telemetry radio. Read the reported battery voltage.
5. Measure the BEC output voltage with the Pi running. Confirm the Pi has booted and the payload logger is running.
6. Compare all parameters against the saved baseline file with the ground station's compare function. Write down every difference.
7. Read the firmware version and write it in the configuration block.
8. Confirm the ground station shows GPS status, the receiver link, and the flight mode changing with the mode switch.
9. Check the Remote ID module: charged, switched on, broadcasting.
10. Remove the smoke stopper, reconnect directly, and confirm the same readings. Disconnect.

## Expected result (written before the test)

| Quantity or behavior | Expected | Source |
| --- | --- | --- |
| Smoke stopper | No trip, no hot parts, no smell | Module 1 power-up result |
| Ground station voltage against multimeter | Within 0.2 V | Course limit. Recalibrate the battery monitor if outside |
| BEC output with Pi running | Inside your Module 1 limits. If none, 4.9 V to 5.3 V | Module 1 test card |
| Parameter differences from baseline | Zero unexplained | Module 4 baseline |
| Cell voltages | All cells within 0.05 V of each other | Course limit |
| Remote ID | Broadcasting, serial matches registration | MR-11 |
| Mode switch | Each position shows the expected mode | Module 4 setup |

## Limits and knock-it-off criteria

| Condition | Action |
| --- | --- |
| Smoke stopper trips, or anything gets hot or smells | Disconnect the battery at once. No further power until the cause is found |
| Any cell below 3.30 V | Disconnect. Follow SAFETY.md for the pack |
| Battery swelling or damage found | Stop. Retire the pack per SAFETY.md |

---

**Filled in during and after the test**

Date: ________ Time: ________ Site: ________ Wind: ______ m/s Log file: ________

## Actual result

| Quantity or behavior | Actual | As expected? |
| --- | --- | --- |
| Smoke stopper |  |  |
| Ground station voltage against multimeter |  |  |
| BEC output with Pi running |  |  |
| Parameter differences from baseline |  |  |
| Cell voltages |  |  |
| Remote ID |  |  |
| Mode switch |  |  |

## Deviations

Anything not done as written, and why.

## Go or no-go

Go for TC-02 requires every expected result met and every parameter difference explained in writing.

**Go / No-go.** Reason:

NCRs raised: ________

Signed: ________ Date: ________
