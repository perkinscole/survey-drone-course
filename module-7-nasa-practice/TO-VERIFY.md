# To verify: Module 7

First written 2026-12-06 in a sandbox that could not open nasa.gov, ardupilot.org or mavlink.io. Later the same day the network was opened and every item below was checked against its source. Documents were downloaded and their text read. Nothing in "Confirmed" or "Corrected" rests on memory or on a search result.

Hosts that still could not be reached: workmanship.nasa.gov, sma.nasa.gov, swehb.nasa.gov, fprime.jpl.nasa.gov, www.jpl.nasa.gov, extapps.ksc.nasa.gov, explorers.larc.nasa.gov, the NASA NODIS directives library, ipc.org. Items that depend on them are under "Still unverified".

## Confirmed

All checked on 2026-12-06.

| Claim | Source read |
| --- | --- |
| F Prime current release is v4.4.2 | `git ls-remote --tags https://github.com/nasa/fprime`: v4.4.2 is the highest tag |
| Install path is `pip install fprime-bootstrap` then `fprime-bootstrap project`. Needs Linux, macOS or WSL, git, a C and C++ compiler, Python 3.10 or newer | `docs/getting-started/installing-fprime.md` at tag v4.4.2, <https://github.com/nasa/fprime>, and run again |
| Tool versions installed: fprime-tools 4.4.0, fprime-gds 4.4.0, fprime-fpp 3.4.0 | `pip list` in a fresh project made with `fprime-bootstrap project --tag v4.4.2` |
| The starter `DistanceTrigger` builds and passes 7 unit tests | `fprime-util generate --ut`, `fprime-util check`, re-run in a fresh project: `[  PASSED  ] 7 tests.` and `100% tests passed` |
| The Lesson 4 exercise (8 tests) and the deployment steps in `code/README.md` | Done by the author when the module was written. Not repeated in the re-check |
| Raspberry Pi with Linux (ARMv8) is on F Prime's supported platforms list, reference project `fprime-workshop-led-blinker` | `docs/user-manual/framework/supported-platforms.md`, v4.4.2 |
| Cross-compilation uses the `aarch64-clang-linux` toolchain, `AARCH64_SYSROOT`, and a sysroot from `fprime-community/fprime-rpi-5-sysroot`. Section names "Cross-Compilation Setup" and "Obtaining a Sysroot". Output path `build-artifacts/aarch64-clang-linux/<deployment>/bin/<deployment>` | `docs/tutorials/cross-compilation.md`, v4.4.2. Read, **not run** |
| The UART driver component is `Drv.PosixUartDriver`, with `open` declared in `PosixUartDriver.hpp`. The client interface `Drv.ByteStreamDriverClient` has ports `drvConnected`, `drvReceiveIn`, `drvReceiveReturnOut`, `drvSendOut` | `Drv/PosixUartDriver/PosixUartDriver.hpp` and `Drv/Interfaces/ByteStreamDriver.fpp`, v4.4.2 |
| Component kinds passive and active as described in Lesson 4 (there is also a third kind, queued) | `docs/user-manual/overview/03-port-comp-top.md`, v4.4.2 |
| F Prime's documentation says unit tests should cover component requirements and a record of that coverage should be kept | `docs/user-manual/overview/unit-testing.md`, v4.4.2 |
| F Prime flew on the Ingenuity Mars Helicopter, on ISS-RapidScat (from 2014) and on the ASTERIA CubeSat (2017) | <https://www.nasa.gov/solar-system/meet-the-open-source-software-powering-nasas-ingenuity-mars-helicopter/> |
| cFS is NASA's C framework, maintained from Goddard, in which apps use a software bus | README at <https://github.com/nasa/cFS> (team and website links are on gsfc.nasa.gov), the cFE Application Developer's Guide, and the language column of the table at <https://www.nasa.gov/smallsat-institute/sst-soa/small-spacecraft-avionics/> |
| The handbook is "NASA Systems Engineering Handbook", NASA/SP-2016-6105 Rev 2, superseding SP-2007-6105 Rev 1 | NTRS record <https://ntrs.nasa.gov/citations/20170001761> and the PDF's own front matter. The NASA web edition at <https://www.nasa.gov/reference/systems-engineering-handbook/> shows no later revision |
| Appendix C is "How to Write a Good Requirement - Checklist": shall for a requirement, will for a fact, should for a goal. One thought per statement. Verifiable | Appendix C of the PDF, sections C.1 to C.4. Also <https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/> |
| Appendix D is "Requirements Verification Matrix", with Table D-1 | Appendix D of the PDF |
| Test and demonstration as paraphrased in Lesson 1 | Section 5.3, box "Methods of Verification", page 107 of the PDF. Also <https://www.nasa.gov/reference/5-3-product-verification/> |
| The handbook describes technical reviews with entrance and success criteria, and points to NPR 7123.1 for them. It defines a Standing Review Board as the board that conducts independent reviews. It names a Request for Action process | Sections 3.11.4.3 and 6.7 (Table 6.7-1) and the Appendix B glossary of the PDF. Also <https://www.nasa.gov/reference/6-7-technical-assessment/> |
| GSFC-HDBK-8004 exists, is a Goddard handbook for failure mode, effects and criticality analysis, baseline approved 2024-08-20, active | <https://standards.nasa.gov/standard/GSFC/GSFC-HDBK-8004> and the PDF's cover and foreword |
| NASA-STD-8739.4 title is "Workmanship Standard for Crimping, Interconnecting Cables, Harnesses, and Wiring". Version A, Change 4, document date 2016-06-30, change date 2022-04-13, active | <https://standards.nasa.gov/standard/nasa/nasa-std-87394> and the cover of the PDF, <https://standards.nasa.gov/sites/default/files/standards/NASA/A/4/nasa-std-87394a_w_change_4_0.pdf> |
| NASA-STD-8739.6 is "Implementation Requirements for NASA Workmanship Standards", Version B, 2021-02-04, active. It carries the training requirements (chapter 5) | <https://standards.nasa.gov/standard/nasa/nasa-std-87396> and the PDF. Section 5 of NASA-STD-8739.4A points to it |
| NASA accepts the IPC/WHMA-A-620 space addendum in place of NASA-STD-8739.4, and 8739.4 has not been cancelled | NASA-STD-8739.6B section 10.1.1: a supplier uses either one. <https://nepp.nasa.gov/pages/workmanship.cfm> calls it "an equivalent alternative standard" |
| Solder joints are under a different standard than crimps | NASA-STD-8739.6B Table 1 and section 10.4: IPC J-STD-001GS |
| The standard has a tie spacing table and a crimp pull table | Table 9-1 and Table 12-1 of NASA-STD-8739.4A Change 4 |
| Pull testing proves the crimp process on samples. Finished crimps are inspected, not pulled | Clauses 12.1.1 and 12.3.5 |
| Rework returns an item to its requirements. Repair makes it usable but nonconforming and needs approval | Definitions in section 3.2 of NASA-STD-8739.4A. Section 6.8 of NASA-STD-8739.6B |
| "Analysis of Pull Force Test Results for Crimped Connections" exists on NTRS and reviews 780 pull results | <https://ntrs.nasa.gov/citations/20210025663>, abstract read |
| `SIM_RC_FAIL` set to 1 simulates complete loss of RC input. `SIM_GPS1_ENABLE` set to 0 removes the first GPS. `SIM_WIND_SPD` sets wind speed | <https://ardupilot.org/dev/docs/SITL_simulation_parameters.html> |
| `SIM_BATT_VOLTAGE` exists | `libraries/SITL/SITL.cpp` on the ArduPilot master branch, <https://github.com/ArduPilot/ardupilot> |
| SITL's first serial port is on TCP 5760 | <https://ardupilot.org/dev/docs/using-sitl-for-ardupilot-testing.html> |
| MAVLink `GLOBAL_POSITION_INT` (33): `lat` and `lon` in degE7, `relative_alt` in mm | <https://mavlink.io/en/messages/common.html#GLOBAL_POSITION_INT> |
| The MAVLink C headers at `github.com/mavlink/c_library_v2` provide `mavlink_parse_char` | `mavlink_helpers.h` in that repository |
| ArduPilot keeps an automated SITL test suite in its repository | `Tools/autotest/arducopter.py` on the master branch |
| Python tools: 25 tests pass | `python3 -m pytest -q` in `code/tools/` |

## Corrected

All on 2026-12-06. Each row says what the module said before and what it says now.

| Was | Now | Source |
| --- | --- | --- |
| Lesson 1 said analysis is "used when testing the real thing is not possible or not needed" | The handbook says analysis is generally used when a prototype, engineering model or the built product "is not available". Lesson 1 now says that | Handbook section 5.3, "Methods of Verification" |
| Lesson 1 said inspection is looking at "the built product or its documents" | The handbook defines it as "visual examination" of the built product, which can include drawings and records. Lesson 1 reworded | Same |
| Lesson 1 said "an appendix" for the requirement checklist and the matrix example | Appendix C and Appendix D (Table D-1) | Handbook table of contents and appendices |
| Lesson 1 told the learner to write TBD for unknown numbers, with no mention of TBR, and to start rows with "The pilot shall" with no caveat | Added the handbook's preference for a best estimate marked TBR (C.3), and its warning that "The operator shall" sentences are usually operations and not product requirements (C.2) | Handbook Appendix C |
| Lesson 1 linked the handbook PDF at an old nasa.gov path and the web section at `/seh/5-3-product-verification` | Links now go to the NTRS PDF and to `/reference/5-3-product-verification/`, where the old addresses redirect | The pages |
| Session 1B said NASA reviews "take days" and named no appendix | Now cites the handbook: appendix G of NPR 7123.1 for criteria, a formal RFA process over several weeks on large projects, a tabletop review of a few hours on small ones | Handbook sections 3.11.4.3 and 6.7 |
| Lesson 2 described GSFC-HDBK-8004 without its title | Title added: "Guideline for Failure Modes and Effects Analysis and Risk Assessment", approved 2024-08-20 | The document cover |
| Lesson 3 said "the revision to look for is A ... with later numbered changes" and told the learner to check the status himself | Revision A with Change 4, changed 2022-04-13, active | standards.nasa.gov record and PDF cover |
| Lesson 3 linked a copy of the standard on nepp.nasa.gov | That copy is Revision A with **Change 1**, out of date. The link now goes to the Change 4 PDF on standards.nasa.gov | Cover of each PDF |
| Lesson 3 named no revision of the IPC standard and cited a news item for "equivalent" | NASA-STD-8739.6B names IPC/WHMA-A-620C-S and says a supplier uses either standard (section 10.1.1). Lesson 3 now says this and cites it | NASA-STD-8739.6B |
| Lesson 3 said only that hobby connectors are outside the standard's coverage | Added the reason: the crimp criteria assume a closed barrel with an inspection hole, and NASA-STD-8739.6B Table 4 lists "Stamped and Formed, Open Barrel" crimps as a nonstandard type | NASA-STD-8739.4A section 20.5.1.c, NASA-STD-8739.6B Table 4 |
| Lesson 3, Session 3A, the findings template and the tutor prompt gave no clause numbers and no pull force numbers. The learner was told to find them | Clause and table numbers are now in the template for C1 to C9, and in the tutor prompt. C4 (insulation grip) has no clause in the standard and now points to the terminal maker's guide. Table 12-1 minimum pull forces are in Lesson 3 Stage 2 and the template: 28 AWG 22 N, 26 AWG 36 N, 24 AWG 36 N, 22 AWG 57 N, 20 AWG 92 N, 18 AWG 142 N. Sizes not listed: 60 percent of wire tensile strength, clause 12.3.5.c(4) | NASA-STD-8739.4A Change 4: 6.4.2, 7.2.19, 7.2.20, 7.2.28, 7.2.30, 7.2.31, 9.6, 10.1.4.b, 12.1, 12.3.5, 14.1.1, 20.5, Tables 7-1, 9-1, 9-2, 12-1 |
| Lesson 3 Stage 2 presented the hand pull as if comparable with the standard's number | Added that the standard's method is a tensile tester at 25.4 mm per minute (12.3.5.c), so the hand pull must be recorded as a hand pull | Same |
| Lesson 3 industry note said each tool and contact combination is "proven on pull-tested samples" | Now gives the rule: three samples at the start and end of each shift or production run, zero failures (12.3.5.b) | Same |
| Session 3B paraphrased rework and repair from memory | Now uses the standard's definitions and cites the approval rule | NASA-STD-8739.4A section 3.2, NASA-STD-8739.6B section 6.8 |
| Lesson 3 presented the pictorial reference as the fastest way to learn the criteria | Removed from the concept section, because the site could not be opened. It is now an optional second reference | See below |
| Session 2A said the battery and wind simulation parameter names "were not checked" | Both confirmed. Text updated | ArduPilot pages above |
| Lesson 4 cited "JPL's public project pages" for the missions | Now cites the NASA article that was actually read, with the dates it gives | The NASA article above |
| README "About the sources" and every lesson's "Not opened by the author" heading | Rewritten to say what was opened and what was not | This file |

## Still unverified

| Item | Why | What the lessons do about it |
| --- | --- | --- |
| NPR 7123.1 current revision letter (a search result shows revision D, effective 2023-07-05), and whether its criteria tables are still in appendix G | NODIS and the Langley copy could not be reached. Appendix G comes from the handbook, which was written against an earlier revision | No lesson step depends on it. Session 1B's success criteria are the course's own. The sources lists say the NPR was not opened |
| "Fault Tree Handbook with Aerospace Applications", Version 1.1, August 2002 | The only copy found is on extapps.ksc.nasa.gov, which could not be reached. No NTRS record was found. Title, version and date are from search results | Cited in the Lesson 2 industry note only. The fault tree method in the lesson does not depend on it |
| NASA Software Engineering Handbook links (swehb.nasa.gov) | Host could not be reached | Named in two industry notes as general guidance, marked not opened |
| NASA workmanship pictorial reference at workmanship.nasa.gov, and its section numbers | Host could not be reached. Search results show it exists, that its crimp pages date from 2001, and that it says it is not to be applied as requirements | Removed from the Lesson 3 concept. No limit comes from it. Listed as an optional second reference |
| Current IPC/WHMA-A-620 revision sold by IPC | ipc.org could not be reached. The revision NASA calls out is C-S, confirmed above | The lessons name only C-S, with its source |
| F Prime website addresses: the projects page and the published address of the cross-compilation tutorial | fprime.jpl.nasa.gov could not be reached | Lessons point to the same files in the repository, which were read |
| SITL offers further serial ports on TCP 5762 and 5763 | Not read by the Module 7 check. **Closed by the Module 4 check on 2026-12-06**: ArduPilot's SITL serial mapping page gives 5760 for SERIAL0, 5762 for SERIAL1 and 5763 for SERIAL2, one client each. See [Module 4 TO-VERIFY](../module-4-flight-control-autonomy/TO-VERIFY.md) | Session 4A now states the three ports and the one-client rule |
| How to set the position stream rate on a serial port | Session 4A names no parameter and sends the learner to the method used in Module 2. The Module 2 and Module 4 checks confirmed that `SRn_` became `MAVn_` in Copter 4.7, and that both loggers request each message with `MAV_CMD_SET_MESSAGE_INTERVAL` instead of relying on a stream parameter | Use the name your ground station's parameter list shows for your firmware version |
| The wire gauge of W2, W3 and W8 | **Closed on 2026-12-06**: AIRCRAFT.md now gives it (W2 is 20 AWG to the BEC and 22 AWG to the Pi, W3 and W8 are 28 AWG). Your own wire may differ | Lesson 3 and Session 3A still tell the learner to read the gauge printed on the wire or reel before picking the Table 12-1 row |
| What the ground station shows when RC is lost while disarmed | Deliberately not stated | The learner records the exact text in Lesson 2 |
| Module 5 test card names, Module 2 CSV columns, and whether the JST-GH leads were hand-crimped in Module 1 | Other modules' files, not re-read here | Lesson 1 says "a Module 5 test card" without a name. `code/README.md` says where the column list came from. Lesson 3 says "the terminal type you crimped in Module 1" |
| General statements in industry notes about spaceflight testbeds, fault-injection rehearsals and crimp force monitoring in production shops | Common practice from the author's knowledge, with no single public source | Each note says so. None names a company |

## Not built or tested

- **Nothing was run on a Raspberry Pi.** Session 4B's cross-compile, the PosixUartDriver swap, the native-build fallback and the `-j 1` advice are untested.
- **Nothing was run against ArduPilot SITL or a Pixhawk.** Sessions 1A, 2A, 2B and 4A's simulator steps are written from documentation.
- **`MavlinkPositionSource`, `LogWriter` and `CameraManager` do not exist as code.** The designs in Sessions 4A and 4B come from reading F Prime v4.4.2 source. They are the learner's work, and the instructions for them have not been proven by building them.
- `camera_helper.py` was tested only with its fake camera.

## Where the course spec's NASA references were wrong or out of date

1. **NASA-STD-8739.4** was cited without a revision. The current document is Revision A with Change 4 (2022-04-13). NASA also accepts IPC/WHMA-A-620C-S in its place. Neither covers open-barrel hobby crimps as a standard type.
2. **"fprime-tools" as the install step.** In v4.4.2 the documented entry point is `fprime-bootstrap`, which installs fprime-tools into a per-project environment.
3. **Raspberry Pi build.** Older F Prime material uses a `raspberrypi` toolchain and a Linux UART driver. v4.4.2's tutorial uses `aarch64-clang-linux` with a sysroot, and the driver is `PosixUartDriver`. (`fprime-util --help` in 4.4.0 still shows a `raspberrypi` example.)
4. **NASA/SP-2016-6105 Rev 2** is right. No newer revision is listed on NTRS or on the NASA web edition.
