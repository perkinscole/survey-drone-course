# Inspection checklists

Two checklists. Part A is the preflight inspection, done before every flight session. Part B is the conformity inspection, done once in Module 5 Lesson 1 and again after any change to the aircraft.

Copy the part you need to `build-record/inspections/YYYY-MM-DD-preflight.md` or `YYYY-MM-DD-conformity.md`.

Rule for both: a line is passed only when you have looked at or touched the thing it names. Any line that fails gets a nonconformance report. No flight with an open failure.

---

## Part A: Preflight inspection

Checklist revision: **Rev A** (Build Session A produces Rev B)

Date: ________ Site: ________ Inspector: ________ Battery ID: ________

This checklist covers the aircraft. The power check and flight check in [SAFETY.md](../../SAFETY.md) still apply and are done as well.

**Start state:** battery disconnected, props off or on as noted.

### A1. Structure and fasteners

| # | Item | Action | Acceptable | Pass |
| --- | --- | --- | --- | --- |
| 1 | Motor screws, 4 per motor | Look at each stripe | 16 of 16 stripes intact and aligned | |
| 2 | Arm clamp screws and locknuts | Look at each stripe, top and bottom | 16 of 16 intact. Screw end shows past each nylon ring | |
| 3 | Arms | Twist each arm by hand | No movement in the plates | |
| 4 | Motors | Wiggle each motor on its mount. Turn each by hand | No play. Turns freely, no grinding | |
| 5 | Landing gear | Push and pull each leg | No play. Stripes intact | |
| 6 | Plates and arms | Look for cracks, whitening or splitting, especially around screws | None | |
| 7 | Payload pod | Pull down on it. Check its screws and stripes | No movement. Camera lens clean and pointing straight down | |
| 8 | GPS mast | Push sideways. Check the arrow | Firm. Arrow points forward | |

### A2. Propellers

| # | Item | Action | Acceptable | Pass |
| --- | --- | --- | --- | --- |
| 9 | Each propeller blade | Run a fingernail along both edges, look at the hub | No chips, cracks or white stress marks | |
| 10 | Propeller position | Compare each with the motor direction diagram | Clockwise props on clockwise motors (3 and 4), counterclockwise on 1 and 2 | |
| 11 | Propeller attachment | Try to lift and turn each propeller against its lock (or check its nut) | Fully locked, 4 of 4. No rock on the shaft | |

### A3. Wiring

| # | Item | Action | Acceptable | Pass |
| --- | --- | --- | --- | --- |
| 12 | Connectors on the autopilot: GPS1 (W6), TELEM1 (W7), TELEM2 (W3), TELEM3 (W8), power (PM02), outputs 1 to 4 (W9) | Press each one in. Light tug on the housing, not the wires | Each latched and seated | |
| 13 | W2: fuse holder, BEC, Pi power | Look and press | Fuse present, 3 A. Connectors seated | |
| 14 | W4 camera ribbon | Look at both ends | Seated square, latch closed, no kink | |
| 15 | Wire routing | Follow each wire with your eyes from end to end | No wire touching a plate edge, a prop arc, or a motor. Ties in place | |
| 16 | Wire labels | Read them | Label present at both ends of W2, W3 and W8 | |
| 17 | Antennas: telemetry, receiver, GPS | Look | Attached, undamaged, clear of props | |

### A4. Battery and balance

| # | Item | Action | Acceptable | Pass |
| --- | --- | --- | --- | --- |
| 18 | Battery condition | Look and feel | Not swollen, dented or torn. Leads and XT60 clean | |
| 19 | Battery voltage | Cell checker | Pack ____ V, lowest cell ____ V. Full for a flight card: 16.8 V, cells within 0.05 V of each other | |
| 20 | Battery position | Compare with the painted mark | On the mark | |
| 21 | Battery strap | Pull on the battery | Does not slide | |

### A5. Remote ID and records

| # | Item | Action | Acceptable | Pass |
| --- | --- | --- | --- | --- |
| 22 | Remote ID module | Check charge, switch on, check mount | Charged, secure, status light shows broadcasting (confirm with a phone app if the maker provides one) | |
| 23 | Remote ID serial number | Compare with the registration | Same module as registered | |
| 24 | Registration number | Look at the aircraft | Marked on the outside, readable | |
| 25 | Open NCRs | Read the NCR list | None open, or flight is inside the stated restriction | |

### A6. Powered checks

Connect the autopilot. For a bench inspection use USB only. At the field: props on, everyone clear, battery connected, do not arm.

| # | Item | Action | Acceptable | Pass |
| --- | --- | --- | --- | --- |
| 26 | Parameters | Ground station compare against the saved baseline file | Zero differences, or each difference is listed on today's test card | |
| 27 | Pre-arm status | Read ground station messages | No pre-arm failures | |
| 28 | GPS | Read satellites and HDop | 12 or more satellites, HDop below 1.5 before a flight in a GPS mode | |
| 29 | Battery reading | Compare ground station voltage with the cell checker | Within 0.2 V | |
| 30 | Mode switch and RTL switch | Move each, read the mode on the ground station | Each position gives the expected mode | |
| 31 | Payload | Check the Pi has booted and the logger is running (per Module 2) | Logging, storage has room | |
| 32 | Telemetry link | Read link quality at the ground station | Connected, no dropouts while standing at the takeoff point | |

**Result:** Pass / Fail. NCRs raised: ________ Signed: ________ Time: ________

### Revision notes

| Rev | Date | What changed and why |
| --- | --- | --- |
| A | | Course template |

---

## Part B: Conformity inspection

Date: ________ Inspector: ________ Drawing set: wire list rev ___ , harness schematic rev ___ , pod drawing rev ___

Work with the drawing in one hand. For each line, find the item on the drawing first, then on the aircraft.

### B1. Wires

For each wire check: (1) from end matches the drawing: connector, port, pin order, (2) to end matches, (3) color and gauge match the wire list, (4) label at both ends, (5) length and routing as drawn, clear of edges, heat and props, (6) strain relief or tie as drawn.

| Wire | From (per AIRCRAFT.md) | To | 1 | 2 | 3 | 4 | 5 | 6 | NCR |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| W1 | Battery (XT60) | PM02, then power distribution board | | | | | | | |
| W2 | Power distribution board output | Inline fuse 3 A, then 5 V BEC, then Pi | | | | | | | |
| W3 | Pixhawk TELEM2 | Pi GPIO header: TX, RX, ground only | | | | | | | |
| W4 | Pi camera port | Camera Module 3 | | | | | | | |
| W5 | Retired. Not used | Confirm no W5 wire or label remains on the aircraft | | | | | | | |
| W6 | Pixhawk GPS1 | M10 GPS on its mast | | | | | | | |
| W7 | Pixhawk TELEM1 | SiK telemetry radio | | | | | | | |
| W8 | Pixhawk TELEM3: 5 V, TX, RX, ground | ExpressLRS receiver | | | | | | | |
| W9 | Pixhawk main outputs 1 to 4 | ESC signal leads, motor 1 to 4 in order | | | | | | | |

Special checks:

| Check | Acceptable | Result | NCR |
| --- | --- | --- | --- |
| W3 has no wire in the 5 V position at either end | True | | |
| Pi 5 V and Pixhawk 5 V are not connected to each other (continuity test, battery disconnected) | No continuity | | |
| W2 fuse rating | 3 A | | |
| TX and RX cross over on W3 and W8 as drawn | As drawn | | |
| Any wire on the aircraft that is not on the wire list | None | | |

### B2. Parts

| Item | Drawing or AIRCRAFT.md says | Installed | Serial recorded | NCR |
| --- | --- | --- | --- | --- |
| Frame | Holybro X500 V2 ARF kit | | n/a | |
| Motors, 4 | 2216, 920 KV | | | |
| ESCs, 4 | 20 A | | | |
| Propellers, 4 | 1045, two clockwise, two counterclockwise | | n/a | |
| Autopilot | Pixhawk 6C | | | |
| Power module | PM02 | | | |
| GPS | M10 | | | |
| Telemetry radio | SiK, 915 MHz | | | |
| Receiver | ExpressLRS | | | |
| Remote ID | Stand-alone broadcast module, not wired to the aircraft | | | |
| Companion computer | Raspberry Pi 4 Model B, 2 GB | | | |
| Camera | Camera Module 3, pointing straight down | | | |
| BEC | 5 V, 3 A | | | |
| Payload pod | Per pod drawing rev ___ | | n/a | |

### B3. Fasteners and structure

| Check | Acceptable | Result | NCR |
| --- | --- | --- | --- |
| Every fastener on the pod drawing is present | Count matches: ___ of ___ | | |
| Every fastener in the frame is present | Arm screws 16 of 16, motor screws 16 of 16 | | |
| Fasteners added by you appear on a drawing | All | | |
| Autopilot orientation | Arrow forward, as configured | | |

### B4. Software configuration

| Check | Acceptable | Result | NCR |
| --- | --- | --- | --- |
| Firmware version | Recorded: ________ | | |
| Parameter file | Saved baseline name: ________ . Compare shows zero differences | | |
| Payload logger version | Recorded (git commit or date) | | |

**Result:** ___ lines checked, ___ NCRs raised, ___ closed, ___ open. Signed: ________
