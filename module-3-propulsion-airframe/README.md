# Module 3: Propulsion and airframe

Weeks 5 to 6. Six sessions of 90 minutes.

## Outcome

You can size a propulsion system and build structure. In plain terms: you can say, with your own measurements, whether these four motors can carry this aircraft for this mission, and whether the parts you made are strong enough to fly.

## What gets built

- The **weight budget**: every part weighed, added up and checked against MR-8.
- The **thrust stand**: a 5 kg bar load cell, an HX711 amplifier, a Raspberry Pi Pico and an inline watt meter. It stays on your bench as test equipment.
- The **finished airframe**: arms, motors, ESCs, landing gear, GPS mast and Remote ID module in place, motor order and direction proven with the props off.
- The **payload pod**, made two ways: a 3D-printed tray and a fiberglass plate. You break test coupons of both and choose the one that flies.
- A **static load test** at twice takeoff weight, a final weigh-in and a center of gravity check.

There is **no free flight in this module**. The first hover is in Module 4. Every motor run with a propeller on happens on the thrust stand under the stand rules in Lesson 2.

## Where you start

Module 1 built the power distribution and the harness (W2, W3, W8). Module 2 built the payload electronics and logger on a temporary plate. The ARF kit may be partly assembled so the wiring could be done. This module finishes the airframe and gives the payload its real housing.

Before Lesson 2 the autopilot needs ArduPilot Copter firmware loaded, the frame set to quad X (`FRAME_CLASS` = 1, `FRAME_TYPE` = 1) and the radio control calibrated. ArduPilot refuses a motor test until the radio is calibrated. If Module 1 or 2 did not get that far, do it first with the [ArduPilot first-time setup pages](https://ardupilot.org/copter/docs/initial-setup.html).

## Session order

| Session | File | What you leave with |
| --- | --- | --- |
| Lesson 1 | [Lift, thrust and the weight budget](lesson-1-weight-budget.md) | Weight budget, hover thrust and endurance estimate against MR-7 and MR-8 |
| Lesson 2 | [Motors, ESCs and propellers on a thrust stand](lesson-2-thrust-stand.md) | Calibrated thrust stand and a measured thrust table |
| Build Session A | [Finish the airframe](build-session-a.md) | Assembled airframe, motor order and direction recorded |
| Lesson 3 | [Structures: layup, printed parts, fasteners](lesson-3-structures.md) | Fiberglass plate curing, payload pod printing |
| Lesson 4 | [Loading a part to failure](lesson-4-load-to-failure.md) | Coupon results and the pod decision |
| Build Session B | [Fault hunt, load test, weigh-in](build-session-b.md) | Faults found and cleared, 2 x load test passed, final weight and balance |

Build Session B is this module's fault hunt.

## Prepare ahead

These take clock time, not bench time. Do them between sessions.

- **Before Lesson 2:** cut the stand's wood parts (list in Lesson 2) and collect calibration weights: sealed water bottles or bags of rice weighed on the 1 g scale to about 200 g, 500 g and 1000 g.
- **Before Lesson 3:** install [OpenSCAD](https://openscad.org/) on the laptop. Find a sheet of glass or a smooth board about 300 x 250 mm for the layup.
- **After Lesson 3:** the plate cures for the time on the epoxy label, usually a day or more. The pod and coupons print between Lesson 3 and Lesson 4. Follow the rules of the printer you use about leaving it running.

## Tools and parts

From [PARTS.md](../PARTS.md): the X500 V2 ARF kit, one battery, the spare propellers, the thrust stand group (load cell, HX711, Pico, breadboard, inline watt meter, stand hardware), filament, the fiberglass and epoxy kit, nitrile gloves, thread locker, the hex key set, paint marker, dust mask. From the "Use what you own" list there: a digital kitchen scale with 1 g steps, and calipers if you can borrow them (a steel ruler works but is slower).

Also needed, mostly household: two bench clamps, a 12 mm or thicker plywood offcut about 600 x 400 mm for the shield, a bucket of about 12 litres with a handle, a measuring jug, string, a 10 mm rod or dowel, cable ties, a hand drill with bits and a fine-tooth saw.

## Code and CAD

- [`code/`](code/README.md): weight budget arithmetic, thrust stand firmware and analysis, the fault picker. All tests run without hardware.
- [`cad/payload_pod.scad`](cad/payload_pod.scad): the pod as an editable OpenSCAD file.

## Definition of done for the module

All of these are in the build record, each with its number:

1. Weight budget with every line measured. Takeoff weight is 2000 g or less (MR-8).
2. Thrust table from your own stand for one kit motor. Thrust to weight at the top step is 2 to 1 or more, or the shortfall is written down with what you will do about it.
3. Hover time to the 30% reserve, worked from measured weight and measured grams per watt, compared with MR-7. If it is under 12 minutes, the planned flight time is cut to fit and the decision is written down. The reserve is not cut.
4. Motor order and spin direction match the ArduPilot QUAD X diagram, tested with props off, signed.
5. Coupon results for both ways of making the pod, and a written decision on which pod flies.
6. Fault hunt: every planted fault found by a measurement or inspection step, every one restored and re-checked.
7. Static load test at 2 x takeoff weight: no cracks, no joint movement, plate height back to within 1 mm.
8. Center of gravity within 10 mm of the point where the motor diagonals cross.

[TO-VERIFY.md](TO-VERIFY.md) lists what was checked at its source on 2026-12-06, what was corrected, and what is still open, with the lesson step that covers each open item. Photos to take are in [PHOTOS-NEEDED.md](PHOTOS-NEEDED.md).
