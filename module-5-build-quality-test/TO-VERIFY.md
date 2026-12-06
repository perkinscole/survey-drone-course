# To verify

Claims in this module that the author could not check at the original source. The authoring session (2026-12-06) could run web searches and read files on GitHub. It could not open ardupilot.org, faa.gov, ecfr.gov, holybro.com, nasa.gov or sae.org pages directly.

## What was checked, and how

These were read in full in the ArduPilot wiki source and firmware source on GitHub, which the ardupilot.org pages are built from. They are checked against the development (master) branch on 2026-12-06. Your stable release may differ, so confirm each against your own firmware's parameter list.

- Vibration limits (30 and 60 m/s/s), clipping guidance, GPS HDop and NSats guidance, board voltage guidance, ERR message guidance: wiki source for "Measuring Vibration" and "Diagnosing problems using Logs".
- Hover throttle guidance (usually 0.2 to 0.6, read from CTUN.ThO) and `MOT_THST_HOVER`, `MOT_HOVER_LEARN`: wiki source for "Setting Hover Throttle" and the motors library source.
- Log message and field names VIBE (VibeX, VibeY, VibeZ, Clip), BAT (Volt, Curr, CurrTot), CTUN (ThO, ThH, Alt), GPS (NSats, HDop), POWR (Vcc): firmware LogStructure files.
- Fence parameters `FENCE_ENABLE`, `FENCE_TYPE` bits, `FENCE_RADIUS` (range 30 to 10000 m), `FENCE_ACTION` values: fence library source and wiki source.
- Radio failsafe behavior on the ground (immediate disarm when landed, or in Stabilize with throttle at minimum) and `FS_THR_ENABLE` values: wiki source for "Radio Failsafe".
- Battery failsafe parameter names `BATT_LOW_VOLT`, `BATT_LOW_MAH`, `BATT_CRT_VOLT`, `BATT_FS_LOW_ACT`, `BATT_FS_CRT_ACT`: wiki source and battery monitor source.
- Auxiliary function 4 = RTL for an `RCx_OPTION` switch: wiki source for "Auxiliary Functions".
- X500 V2 fastener sizes and assembly order, and the fact that the build guide gives no torque value and no thread locker instruction: PX4 documentation source on GitHub, which reproduces Holybro's assembly steps.

## Update, 2026-12-06: checked at the source

The network was opened and each item below was checked again by opening the real page. Item numbers are the ones from the original table, which is kept at the end of this file so nothing is lost. The current stable release on firmware.ardupilot.org that day was **ArduPilot Copter 4.7.3**, and the complete parameter list on ardupilot.org matches it.

### Confirmed

| # | What was confirmed | Source opened 2026-12-06 |
| --- | --- | --- |
| (list above) | Vibration: below 30 m/s/s normally acceptable, above 60 nearly always a problem. Clipping should be zero. HDop below 1.5 very good, over 2.0 suspect, below 12 satellites bad. Board voltage variations of 0.10 to 0.15 V normal | [Measuring Vibration](https://ardupilot.org/copter/docs/common-measuring-vibration.html), [Diagnosing problems using Logs](https://ardupilot.org/copter/docs/common-diagnosing-problems-using-logs.html) |
| (list above) | Hover throttle usually 0.2 to 0.6, read from CTUN.ThO. `MOT_THST_HOVER`, `MOT_HOVER_LEARN` (0 disabled, 1 learn, 2 learn and save) | [Setting Hover Throttle](https://ardupilot.org/copter/docs/ac_throttlemid.html), [parameter list](https://ardupilot.org/copter/docs/parameters.html) |
| (list above) | Log fields `log_summary.py` reads: VIBE (IMU, VibeX, VibeY, VibeZ, Clip), BAT (Inst, Volt, Curr, CurrTot), CTUN (ThO, ThH, Alt), GPS (I, NSats, HDop), POWR (Vcc). ATT has DesRoll, Roll, DesPitch, Pitch | [Onboard Message Log Messages](https://ardupilot.org/copter/docs/logmessages.html) |
| (list above) | `FENCE_ENABLE`, `FENCE_TYPE` bits (0 max altitude, 1 circle, so 3 is both), `FENCE_RADIUS` 30 to 10000 m, `FENCE_ALT_MAX` 10 to 1000 m, `FENCE_ACTION` 1 is RTL or Land. Backup fence 20 m further out. With the fence enabled the copter needs a GPS position to arm | [parameter list](https://ardupilot.org/copter/docs/parameters.html), [Fences](https://ardupilot.org/copter/docs/common-geofencing-landing-page.html), [Cylindrical Fence](https://ardupilot.org/copter/docs/common-ac2_simple_geofence.html) |
| (list above) | Radio failsafe: no action when disarmed. Immediate disarm when armed and landed, or in Stabilize or Acro with throttle at minimum. `FS_THR_ENABLE` values | [Radio Failsafe](https://ardupilot.org/copter/docs/radio-failsafe.html) |
| (list above) | `BATT_LOW_VOLT`, `BATT_LOW_MAH` (remaining capacity), `BATT_CRT_VOLT`, `BATT_FS_LOW_ACT` and `BATT_FS_CRT_ACT` (1 Land, 2 RTL) | [Battery Failsafe](https://ardupilot.org/copter/docs/failsafe-battery.html), [parameter list](https://ardupilot.org/copter/docs/parameters.html) |
| (list above) | Auxiliary function 4 is RTL. Motor test order A to D runs clockwise from front right on a Quad X | [Auxiliary Functions](https://ardupilot.org/copter/docs/common-auxiliary-functions.html), [Connect ESCs and Motors](https://ardupilot.org/copter/docs/connect-escs-and-motors.html) |
| 1 | Holybro's X500 V2 pages (overview, build guide, propeller retainer guide, downloads) give no torque value and no thread locker instruction. The build guide page is only embedded videos, which were not watched. The reference torque method in Lesson 2 stays | [docs.holybro.com X500 V2](https://docs.holybro.com/drone-development-kit/px4-development-kit-x500v2) |
| 4 | AC 43.13-1B chapter 7: paragraph 7-40 is "Torques", table 7-1 is "Recommended torque values (inch-pounds)", and at least one thread must show past a self-locking nut | [AC 43.13-1B chapter 7](https://www.faa.gov/sites/faa.gov/files/2023-08/AC_43.13-1B_Ch7.pdf) |
| 5 | 14 CFR 21.137 lists design data control, document control, supplier control, manufacturing process control, inspecting and testing, nonconforming product and article control, handling and storage, control of quality records and more, (a) to (o) | eCFR API, title 14 as of 2026-11-23, [section 21.137](https://www.ecfr.gov/current/title-14/chapter-I/subchapter-C/part-21/subpart-G/section-21.137) |
| 7 | NASA-STD-8739.4A (change 4, active): 12.3.1 requires a full-cycle ratcheting mechanism on crimp tools. 12.3.5 requires a three-sample pull test at each tool setting for a new crimp process, against table 12-1, Crimp Tensile Strength | [standards.nasa.gov](https://standards.nasa.gov/standard/NASA/NASA-STD-87394) |
| 9 | `RTL_ALT_M` is the name on Copter 4.7, in meters, range 0.3 to 3000, default 15 m. It was `RTL_ALT` in centimeters up to 4.6 | [parameter list](https://ardupilot.org/copter/docs/parameters.html), [Parameter Name Changes](https://ardupilot.org/copter/docs/common-param-name-changes.html), [RTL Mode](https://ardupilot.org/copter/docs/rtl-mode.html) |
| 10 | BAT.CurrTot is in mAh | [Onboard Message Log Messages](https://ardupilot.org/copter/docs/logmessages.html) |
| 12 | The copter stops climbing at `FENCE_ALT_MAX` in Loiter, PosHold and AltHold | [Fences](https://ardupilot.org/copter/docs/common-geofencing-landing-page.html) |
| 17 | AC 90-89C, dated 2/14/23: the flight test plan should contain flight test cards, with a sample card in figure 2-2 | [AC 90-89C](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_90-89C.pdf) |
| 18 | The FAA page "Human Factors in Aviation Maintenance" exists at the linked address | [faa.gov](https://www.faa.gov/about/initiatives/maintenance_hf) |
| 19 | Part 107 contains no flight test or test program requirement (full text searched) | eCFR API, title 14 as of 2026-11-23, [part 107](https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-107) |
| 20 | In Loiter the copter tries to stop at the horizontal fence boundary and declares a breach if it passes it. In other modes, AltHold included, the fence action runs when the boundary is reached. TC-10 already records either result for run 1 | [Fences](https://ardupilot.org/copter/docs/common-geofencing-landing-page.html), [Cylindrical Fence](https://ardupilot.org/copter/docs/common-ac2_simple_geofence.html) |

### Corrected

| What changed | Where | Source |
| --- | --- | --- |
| New precondition: the aircraft needs a GPS position for the arming step, because with the fence enabled ArduPilot will not arm without one. The card did not say so, and indoors the arming step would have failed | TC-02 | [Cylindrical Fence](https://ardupilot.org/copter/docs/common-ac2_simple_geofence.html) |
| New precondition: read `FENCE_OPTIONS` and confirm bit 0 is clear. If it is set, the autopilot refuses the pilot's mode changes during fence recovery, and the card's Loiter fallback would not work. The Copter 4.7.3 firmware source sets the Copter default to 0 | TC-10 | [Fences](https://ardupilot.org/copter/docs/common-geofencing-landing-page.html), `AC_Fence.cpp` and `ArduCopter/mode.cpp` at tag Copter-4.7.3 on GitHub |
| The sources for the run 1 and run 2 expectations now quote what the Fences page says for Loiter and for other modes | TC-10 | [Fences](https://ardupilot.org/copter/docs/common-geofencing-landing-page.html) |
| RTL altitude wording now says which release uses which name: `RTL_ALT_M` (meters) on 4.7 and later, `RTL_ALT` (centimeters) on 4.6 and earlier | TC-03 | [Parameter Name Changes](https://ardupilot.org/copter/docs/common-param-name-changes.html) |
| "Unit unverified" removed from the consumed capacity line and comment. The unit is mAh | `code/log_summary.py`, `code/README.md` | [Onboard Message Log Messages](https://ardupilot.org/copter/docs/logmessages.html) |
| Source lists now say what was opened and when | Lessons 1 to 4, Build Sessions A and B | As linked in each |

Note added in the final alignment pass, 2026-12-06: the Module 4 check found that the unversioned page `parameters.html` shows the development release, and that the list for the stable release is `parameters-Copter-stable-V4.7.3.html`. The parameter names and values confirmed above (`FENCE_`, `BATT_`, `MOT_`, `RTL_ALT_M`) were also read by the Module 4 check on the 4.7.3 list and in the 4.7.3 source, and they agree. Lesson 3 now links the versioned list.

One thing to know that needed no change: the Cylindrical Fence page says the radius "should normally be at least 50 m" and must be greater than 30 m. TC-10 uses 40 m on purpose, to keep the test close. It is inside the allowed range.

### Still unverified

| # | Claim | Why it is still open | What the lesson has you do instead |
| --- | --- | --- | --- |
| 2 | Whether the kit's motor screws have thread locker from the factory | Not stated on any Holybro page | Lesson 2 has you write the thread condition "as received" on the sign-off sheet after looking at a screw |
| 3 | The propellers lock with a twist-lock hub | Holybro's propeller retainer page is pictures only, with no text | Look at your kit. The checklist tells you to change its line to match the hardware you have |
| 6 | AS9100D clause content | Paid standard, not readable | Described in general terms only |
| 8 | Loctite 243 caution on plastics | The Henkel data sheet host is not reachable from the authoring network | Read the caution on the data sheet for the exact bottle you bought. Lesson 2 keeps thread locker off plastic in any case |
| 11 | `log_summary.py` has never read a real flight log | No real log exists yet | Lesson 3 and TC-05 have you compare every number with a log viewer first |
| 13, 14 | W2 details, switch assignments, baseline file name, mission file | These come from your own Module 1 and Module 4 records | The cards have blanks for them |
| 15 | The ExpressLRS receiver's own failsafe setting | Outside the sources checked for this module | TC-03 step 3 proves the behavior on the ground with props off, and has a knock-it-off row for a receiver that keeps sending throttle |
| 16 | The 5 mm center of gravity tolerance and the "half of damage torque" rule | Course choices, no source exists | Tighten or loosen with your own logs |

## Original list, as written before the network was opened

Kept for the record. The sections above replace it.

### Not checked at the source (original)

| # | Claim | Used in | Where to check |
| --- | --- | --- | --- |
| 1 | Holybro publishes no torque value for the X500 V2 frame screws or motor screws. Only the PX4 copy of the build steps was read. The Holybro PDF assembly guide and support pages were not opened | Lesson 2, torque sign-off template | Holybro X500 V2 documentation at docs.holybro.com, and ask Holybro support by email. If they give a value, it replaces the reference torque method in Lesson 2 |
| 2 | Whether the ARF kit's motor screws have thread locker applied at the factory | Lesson 2 | Remove one screw and look. Ask Holybro |
| 3 | The ARF kit propellers lock onto the motors with a twist-lock hub marked "lock" and "unlock" rather than a prop nut. The PX4 build guide says locking and unlocking "is indicated on the propeller itself". Not confirmed for the ARF kit as shipped | Lesson 1 checklist, Build Session A, preflight checklist | Your kit. Change the checklist line to match what you have |
| 4 | FAA AC 43.13-1B, chapter 7: the wording of paragraph 7-40 on torque, table 7-1, and the rule that a bolt end must show through a self-locking nut. Known from search snippets and memory, not read today | Lesson 2 concept and industry note | FAA advisory circular library, AC 43.13-1B chapter 7 |
| 5 | 14 CFR 21.137 list of quality system elements. Search snippets confirmed design data control, document control, supplier control, nonconforming product, handling and storage, quality records. The full list was not read | Lesson 1 concept and industry note | ecfr.gov, title 14, part 21, section 21.137 |
| 6 | AS9100D clause content (identification and traceability, configuration management, control of nonconforming outputs, first article inspection). The standard is sold by SAE and was not read. Described only in general terms | Lesson 1 | SAE AS9100D, or the IAQG public overview |
| 7 | NASA-STD-8739.4A: full-cycle ratcheting crimp tools are required (section 12.3.1), and crimp pull strength must meet its table 12-1. Known from a search summary of a NASA paper. A trade article quotes section 12.3.5 as requiring a three-sample pull test at each tool setting for a new crimp process. No pull force number from the table is used in this module | Lesson 4 | standards.nasa.gov, NASA-STD-8739.4A |
| 8 | Loctite 243 data sheet: "not normally recommended for use on plastics" because of stress cracking. From a search snippet of the Henkel data sheet | Lesson 2 | Henkel technical data sheet for the exact thread locker you bought |
| 9 | `RTL_ALT_M` is the return altitude parameter name in the current wiki source (default 15 m). Older Copter releases use `RTL_ALT` in centimeters | TC-09 | Your firmware's parameter list |
| 10 | BAT.CurrTot is stored in milliamp hours in the .bin file. The source comment says amp hours with a 0.001 multiplier. `log_summary.py` assumes milliamp hours | code/log_summary.py, TC-06 | Compare the script's number with Mission Planner and with the charger's put-back after TC-06 |
| 11 | `log_summary.py` has never read a real flight log. It was tested against a synthetic log built from the firmware's format strings | code/ | Your first real log, at TC-05 |
| 12 | In Loiter and AltHold the copter stops climbing at `FENCE_ALT_MAX` instead of breaching. From a search snippet | TC-08, TC-10 | ArduPilot "Cylindrical Fence" page |
| 13 | W2's wire gauge (PARTS.md lists 20 AWG), contact type and the Pi power pins. Module 1 was not yet written when this module was authored | Lesson 1, Lesson 4, W2 diagram | Your own Module 1 wire list. The wire list wins |
| 14 | Mode switch and RTL switch assignments, the saved parameter baseline file name, and the survey mission file from Module 4 | TC-03 to TC-11 | Module 4 and your build record |
| 15 | The ExpressLRS receiver's own failsafe setting (what it sends to the autopilot when the link drops) | TC-03 | ExpressLRS documentation and Module 4 |
| 16 | The 5 mm center of gravity tolerance and the "half of damage torque" rule are course choices, not published limits | Lesson 2 | No source. Tighten or loosen them with evidence from your own logs |
| 17 | FAA AC 90-89C (issued 2023) recommends flight test cards that document procedures and record data. From search results, PDF not opened | Lesson 3 industry note | FAA advisory circular library, AC 90-89C chapter 2 |
| 18 | The FAA publishes maintenance human factors guidance that covers inspection error and independent inspection. Named from memory. The link in Build Session A was not opened | Build Session A industry note | faa.gov, search "Human Factors in Aviation Maintenance" |
| 19 | 14 CFR Part 107 requires no test flight program for a small uncrewed aircraft. From the author's knowledge of the rule, not read today | Build Session B industry note | ecfr.gov, title 14, part 107, and your `faa-study/` notes |
| 20 | How the fence behaves in Loiter against AltHold. The fence page says the copter stops at the fence "in some modes if object avoidance is set up", and `AVOID_ENABLE` bit 0 is "UseFence". Whether AltHold lets the aircraft cross and trigger `FENCE_ACTION` on your firmware was not confirmed. TC-10 is written so that either behavior is recorded | TC-10 | ArduPilot "Simple Object Avoidance" and fence pages. Try it in SITL in TC-04 first |
