# Sol plan card

One card per sol. Fill in the top half before you send. Fill in the bottom half only from the downlink.

**Sol number:** ____  **Sequence number:** ____  **Date and time sent:** ____

## Before uplink

| Item | Value |
| --- | --- |
| Where the last downlink says the rover is (x, y, heading) | |
| Rover mode in the last downlink (NOMINAL or SAFE) and fault, if any | |
| Goal of this sol, in one sentence | |
| Known hazards from earlier downlinks (x, y each) | |
| Sequence file name | |
| Passed validation (yes or no) | |
| Simulator result: commands done, final (x, y, heading), mode | |
| What could go wrong, and what the rover will do about each | |
| Estimated run time (s) and drive time (s) | |
| Uplink size (bytes). Downlink budget (bytes) | |
| One-way delay (s) and bit rate (bit/s) set at the ground | |
| Predicted time from send to downlink (s) | |
| Motor pack voltage in the last downlink (V) | |

**Go or no go:** ____  A plan that ended in safe mode in the simulator is no go.

## After downlink

| Item | Value |
| --- | --- |
| Time from send to downlink (s) | |
| Commands done of total. Mode. Fault | |
| Reported (x, y, heading). Odometer (m) | |
| Events that were not in the simulator run | |
| New hazards reported (x, y each) | |
| Science data received (readings, photo yes or no) | |
| Bytes up. Bytes down | |
| What you now believe that you did not before | |
| What the next sol must do first | |

Do not write a tape measurement on this card. The tape comes out once, after the last sol.
