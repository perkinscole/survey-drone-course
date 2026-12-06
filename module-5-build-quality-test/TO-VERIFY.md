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

## Not checked at the source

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
