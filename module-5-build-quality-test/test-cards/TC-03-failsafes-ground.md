# TC-03: Failsafes on the ground

Copy to `build-record/test-cards/` before writing on it. Everything above the line "Filled in during and after the test" is fixed before the test. Fill the blanks in that part in ink before you start.

|  |  |
| --- | --- |
| Card | TC-03 |
| Type | Ground |
| Mission requirements | MR-9, MR-11, SAFETY.md flight check line 7 |
| Props | Off |

## Objective

Does each failsafe do what its setting says, shown on the ground with props off, before it is ever needed in the air?

## Configuration

|  |  |
| --- | --- |
| Takeoff weight (from weight and balance sheet) | ______ g |
| Firmware | ArduPilot Copter ______ |
| Parameter file | Baseline ______ . Changes for this card: none. Fence values are set per card in TC-10 |
| Battery ID and starting voltage | ______ , ______ V |
| Payload | ______ |

## Preconditions

- [ ] TC-02 passed
- [ ] Props **off**
- [ ] Aircraft outdoors or by a window with a GPS position. With the fence enabled, ArduPilot refuses to arm without one, and position modes cannot be selected
- [ ] Power check from SAFETY.md done

## Steps

1. Read back and write down these parameters from the aircraft: `FS_THR_ENABLE`, `BATT_LOW_VOLT`, `BATT_LOW_MAH`, `BATT_CRT_VOLT`, `BATT_FS_LOW_ACT`, `BATT_FS_CRT_ACT`, `FENCE_ENABLE`, `FENCE_TYPE`, `FENCE_RADIUS`, `FENCE_ALT_MAX`, `FENCE_ACTION`, `FENCE_OPTIONS` (bit 0 clear, so the pilot can change mode during a fence recovery), `WP_SPD` (5 m/s, the survey speed the aircraft resumes at after a Brake pause), and the RTL altitude (`RTL_ALT_M` in meters on Copter 4.7 and later, which is the current stable release. Copter 4.6 and earlier call it `RTL_ALT`, in centimeters). Compare each with the baseline.
2. Radio failsafe, disarmed: with the aircraft disarmed, switch the transmitter off. Watch the ground station for 10 seconds. Switch it back on.
3. Radio failsafe, armed on the ground: select Stabilize. Arm. Keep the throttle at zero. Switch the transmitter off. Watch the motors and the ground station.
4. Switch the transmitter on. Confirm the link returns. Confirm the aircraft is still disarmed.
5. RTL switch: disarmed, move the RTL switch. Read the mode on the ground station. Move it back.
6. Mode switch: step through every position. Read each mode.
7. Battery failsafe values: confirm by arithmetic that the low settings land the aircraft with 30% left (MR-7): `BATT_LOW_MAH` should be 1500 or more for a 5000 mAh pack, and `BATT_LOW_VOLT` should be at or above 14.4 V (AIRCRAFT.md), with `BATT_CRT_VOLT` at 14.0 V. Write your values and reasoning.
8. Ground station link loss: disconnect the telemetry radio at the laptop for 10 seconds. Note what the aircraft does (per your Module 4 setting) and reconnect.

## Expected result (written before the test)

| Quantity or behavior | Expected | Source |
| --- | --- | --- |
| Parameters | All match the baseline | Module 4 |
| Transmitter off while disarmed | Ground station reports loss of radio. No failsafe action, because the aircraft is disarmed | ArduPilot Radio Failsafe page: if disarmed, no failsafe takes place |
| Transmitter off while armed, landed, Stabilize, zero throttle | Motors stop. The aircraft disarms immediately | ArduPilot Radio Failsafe page |
| RTL switch | Ground station shows RTL (it may refuse RTL without a good position. Then it must say so) | Module 4 setup, `RCx_OPTION` = 4 |
| Mode switch | Position 1: ______ Position 2: ______ Position 3: ______ (fill from Module 4) | Module 4 setup |
| Low battery action | `BATT_FS_LOW_ACT` = ______ (RTL is 2, Land is 1) | ArduPilot Battery Failsafe page |
| Fence | `FENCE_ENABLE` = 1 with the survey values from your baseline | Module 4 |

## Limits and knock-it-off criteria

| Condition | Action |
| --- | --- |
| Motors do not stop when the transmitter is switched off while armed | Disconnect the battery by hand from behind the aircraft. No flight card until fixed. NCR |
| The receiver keeps sending normal throttle after the transmitter is off | Stop. The receiver's own failsafe setting is wrong. Fix per Module 4 and the ExpressLRS documentation. NCR |
| Any parameter differs from the baseline without a written reason | Stop. NCR |

---

**Filled in during and after the test**

Date: ________ Time: ________ Site: ________ Wind: ______ m/s Log file: ________

## Actual result

| Quantity or behavior | Actual | As expected? |
| --- | --- | --- |
| Parameters |  |  |
| Transmitter off while disarmed |  |  |
| Transmitter off while armed, landed, Stabilize, zero throttle |  |  |
| RTL switch |  |  |
| Mode switch |  |  |
| Low battery action |  |  |
| Fence |  |  |

## Deviations

Anything not done as written, and why.

## Go or no-go

Go for TC-04 and for any flight card requires the armed radio failsafe result exactly as expected. This card is repeated after any change to the receiver, transmitter or failsafe parameters.

**Go / No-go.** Reason:

NCRs raised: ________

Signed: ________ Date: ________
