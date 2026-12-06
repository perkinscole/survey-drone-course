# TC-02: Motor run, props off

Copy to `build-record/test-cards/` before writing on it. Everything above the line "Filled in during and after the test" is fixed before the test. Fill the blanks in that part in ink before you start.

|  |  |
| --- | --- |
| Card | TC-02 |
| Type | Ground |
| Mission requirements | MR-7, MR-2 |
| Props | Off |

## Objective

Is each motor in the right position, turning the right way, running smoothly, and staying cool, with the props off?

## Configuration

|  |  |
| --- | --- |
| Takeoff weight (from weight and balance sheet) | ______ g |
| Firmware | ArduPilot Copter ______ |
| Parameter file | Baseline ______ . Changes for this card: none |
| Battery ID and starting voltage | ______ , ______ V |
| Payload | ______ |

## Preconditions

- [ ] TC-01 passed
- [ ] Props **off**. Check all four shafts are bare
- [ ] Aircraft held down: straps or sandbags over the landing gear onto a heavy board
- [ ] Power check from SAFETY.md done
- [ ] Safety glasses on
- [ ] For step 6: aircraft outdoors or by a window with a GPS position. With the fence enabled, ArduPilot refuses to arm until the GPS has a position (ArduPilot Cylindrical Fence page)

## Steps

1. Connect the battery. Connect the ground station.
2. Use the ground station's motor test (Mission Planner: Setup, Optional Hardware, Motor Test). Run motor A at a low percentage for 2 seconds. Motor test letters go clockwise from front right when seen from above: A front right, B rear right, C rear left, D front left.
3. For each motor, watch a piece of tape on the bell to see the direction. Compare with the diagram in Lesson 2: front right and rear left turn counterclockwise, front left and rear right turn clockwise, seen from above.
4. Run all four together at the lowest setting that spins them steadily for 60 seconds. Listen for a motor that sounds different. Read pack voltage on the ground station at the start and end.
5. Disconnect the battery. Within 30 seconds, touch each motor and each ESC.
6. Arm with the transmitter (safety switch pressed, throttle low, per Module 4). Confirm the motors spin at arming speed. Raise the throttle slightly, lower it, disarm. This makes an armed log.
7. Download the log. Run `log_summary.py`. It should report no airborne segment. Note the VIBE levels as the props-off baseline.

## Expected result (written before the test)

| Quantity or behavior | Expected | Source |
| --- | --- | --- |
| Motor positions | A, B, C, D spin front right, rear right, rear left, front left | ArduPilot Connect ESCs and Motors page |
| Directions seen from above | Front right and rear left counterclockwise. Front left and rear right clockwise | ArduPilot Quad X layout |
| Sound | All four alike. No grinding, clicking or stutter | Judgment, compare the four |
| Temperature after 60 s | Each motor and ESC cool enough to hold a finger on. All four alike | Course limit |
| Pack voltage drop while running, props off | ______ V (your prediction: small, because unloaded motors draw little current) | Your Lesson 3 prediction |
| Props-off vibration (VIBE) | ______ m/s/s (your prediction). Well below 30 | Your Lesson 3 prediction |

## Limits and knock-it-off criteria

| Condition | Action |
| --- | --- |
| A motor does not start, stutters or runs backward | Stop the test. Disconnect. Raise an NCR |
| A motor or ESC is hot, or one is clearly warmer than the others | Stop. Disconnect. NCR |
| The aircraft moves against its restraint | Stop. Improve the restraint |
| Anything loose near a motor | Stop. Disconnect before reaching in |

---

**Filled in during and after the test**

Date: ________ Time: ________ Site: ________ Wind: ______ m/s Log file: ________

## Actual result

| Quantity or behavior | Actual | As expected? |
| --- | --- | --- |
| Motor positions |  |  |
| Directions seen from above |  |  |
| Sound |  |  |
| Temperature after 60 s |  |  |
| Pack voltage drop while running, props off |  |  |
| Props-off vibration (VIBE) |  |  |

## Log review

| Check | Limit | Actual | OK |
| --- | --- | --- | --- |
| VIBE levels, props off (baseline for later cards) | Record. Expect far below 30 m/s/s |  |  |
| Clipping (VIBE.Clip) | 0 |  |  |
| Board voltage swing (POWR.Vcc) | 0.15 V or less |  |  |
| ERR messages | None unexplained |  |  |

## Deviations

Anything not done as written, and why.

## Go or no-go

Go for TC-03 requires correct position and direction on all four and no heat or sound finding. A wrong direction is fixed and this card is repeated in full.

**Go / No-go.** Reason:

NCRs raised: ________

Signed: ________ Date: ________
