# To verify: Module 7

Written 2026-12-06. The authoring sandbox could reach GitHub and the Python package index. It could **not** open any page on nasa.gov (including standards.nasa.gov, ntrs.nasa.gov, sma.nasa.gov, workmanship.nasa.gov, nepp.nasa.gov, swehb.nasa.gov, fprime.jpl.nasa.gov), ardupilot.org, mavlink.io, ipc.org or everyspec.com. Web search worked and returned titles, links and short excerpts.

So there are three levels of confidence below. Nothing in the second or third group should be treated as checked.

## 1. Checked directly

| Claim | How it was checked |
| --- | --- |
| F Prime current release is v4.4.2 | `git ls-remote --tags https://github.com/nasa/fprime` on 2026-12-06, and the cloned repository |
| Install path is `pip install fprime-bootstrap` then `fprime-bootstrap project` | `docs/getting-started/installing-fprime.md` in the v4.4.2 repository, and run |
| Tool versions installed: fprime-tools 4.4.0, fprime-gds 4.4.0, fprime-fpp 3.4.0 | `pip list` in the generated project environment |
| The starter `DistanceTrigger` builds and passes 7 unit tests | `fprime-util generate --ut`, `fprime-util check`, on Ubuntu 24.04 x86_64, g++ 13.3, CMake 3.28, Python 3.13 |
| The Lesson 4 exercise (MIN_HEIGHT parameter, PhotoSkippedLow event, 8 tests) is achievable as described | Done once in a scratch copy, 8 tests passed, then discarded |
| `fprime-util new --deployment` prompts and the two topology edits in `code/README.md` | Run. The deployment built, ran under `fprime-gds`, accepted `START_SURVEY`, `STOP_SURVEY` and `TRIGGER_DISTANCE_PRM_SET`, and returned the expected events and telemetry |
| Raspberry Pi with Linux is on F Prime's supported platforms list, with `fprime-workshop-led-blinker` as its reference project | `docs/user-manual/framework/supported-platforms.md`, v4.4.2 |
| Cross-compilation uses the `aarch64-clang-linux` toolchain and a sysroot from `fprime-community/fprime-rpi-5-sysroot` | `docs/tutorials/cross-compilation.md`, v4.4.2. Read, **not run** |
| The UART driver component is `Drv.PosixUartDriver`. The byte stream client interface is `Drv.ByteStreamDriverClient` | Source files in v4.4.2 |
| Module 2 logger's required CSV columns are `time_utc, lat, lon, alt_m, filename` | Read from `module-2-sensing-payloads/code/payload_logger/payload_logger/csvlog.py` while Module 2 was still being written. Its README did not exist yet. Re-check when Module 2 is finished |
| Python tools: 25 tests pass | `python3 -m unittest discover` in `code/tools/` |

## 2. Seen only as web search results (title, link, excerpt). Open the document before citing

| Claim in the module | What the search showed | Where to check |
| --- | --- | --- |
| The handbook is "NASA Systems Engineering Handbook, NASA/SP-2016-6105 Rev 2" and is the current edition | NTRS record 20170001761 carries that number, dated February 2017, superseding SP-2007-6105 Rev 1. No result showed a Rev 3. Not confirmed that none exists | <https://ntrs.nasa.gov/citations/20170001761> and <https://www.nasa.gov/reference/systems-engineering-handbook/> |
| The handbook defines verification by test, analysis, inspection and demonstration, as paraphrased in Lesson 1 | Excerpts of the four definitions appeared in results for the product verification section (5.3). The Lesson 1 wording is a paraphrase of those excerpts | Section 5.3 of the handbook |
| The handbook has an appendix on how to write a good requirement and one with a requirements verification matrix | Appendix C, "How to Write a Good Requirement", appeared in results. The verification matrix appendix (recalled as Appendix D) did **not** appear. Lesson 1 says "an appendix" without a letter for that reason | Handbook table of contents |
| Review entrance and success criteria are published in NPR 7123.1, in an appendix of tables, and revision D is the newest | Results showed per-review tables in Appendix G of revision C, and a file named for revision D on a NASA Langley server. Whether D is current, and whether its appendix letter is still G, is not confirmed. The lessons name no appendix letter | NASA NODIS library, NPR 7123.1 |
| GSFC-HDBK-8004 is Goddard's FMECA handbook | A result on standards.nasa.gov with that number, described as a 2024 baseline, active, a Goddard-level guide and not a NASA-wide requirement | <https://standards.nasa.gov/> search for GSFC-HDBK-8004 |
| "Fault Tree Handbook with Aerospace Applications", Version 1.1, August 2002 | A copy on a Kennedy Space Center server and index listings with that title, version and date | The link in Lesson 2 |
| NASA-STD-8739.4 is at Revision A, with Change 4, and is active | The NASA standards page excerpt read "Version A, Change 4, ACTIVE". Revision A is dated 2016-06-30. A third-party index dates Change 4 to 2022-04-13. A NASA-hosted file name refers to "A with Change 3". Another excerpt mentioned a copy "with Change 6", which may be an older revision. **Current change number is not confirmed** | <https://standards.nasa.gov/standard/nasa/nasa-std-87394> |
| NASA accepts IPC/WHMA-A-620 with its Space addendum as an equivalent to NASA-STD-8739.4. It has not replaced it | A June 2023 NASA Safety and Mission Assurance news item excerpt says NASA adopted the A-620 Space standard as an equivalent "several years ago". No result said 8739.4 was cancelled or superseded | The SMA link in Lesson 3, and NASA-STD-8739.6 |
| NASA-STD-8739.6 is the implementation requirements document for workmanship standards, at Revision B | An SMA news excerpt says 8739.6B took effect 2021-02-04 and the standards site lists Version B | <https://standards.nasa.gov/node/285> |
| The current IPC/WHMA-A-620 is revision F with an F-S space addendum | Seller listings only. Earlier addenda seen: B-S, C-S, D-S (2020), E-S (2023). Which revision NASA currently calls out is **not known**. The lessons name no revision letter | ipc.org, and the applicable documents list in NASA-STD-8739.6 |
| The NASA workmanship pictorial reference exists at workmanship.nasa.gov with crimp and cable sections | Result links to section pages (crimp sections numbered 2.xx, cable and harness 4.xx), dated 2000 to 2002. Their clause references may predate Revision A | <https://workmanship.nasa.gov/> |
| The standard has a tie spacing table and a crimp pull force table | Excerpts mention "Table 9-1" for spot tie, strap and stitch spacing and "Table 12-1" (paragraph 12.3.5.a) for crimp pull force in Revision A. **No clause number is given in the lessons.** The learner reads and writes them | The standard |
| In Revision A, pull testing is for proving the crimp process on samples | One excerpt of a NASA summary of the Revision A changes. Paraphrased in Session 3A | The standard, crimping chapter |
| Solder joints are covered by a different standard than crimps | Excerpts indicate NASA uses J-STD-001 with its Space addendum for soldering, through NASA-STD-8739.6 | NASA-STD-8739.6 |
| F Prime flew on the Ingenuity Mars Helicopter, ISS-RapidScat and ASTERIA | JPL news article title and excerpts, and the F Prime projects page excerpt. Only these three are named in Lesson 4 | <https://fprime.jpl.nasa.gov/overview/projects> |
| `SIM_RC_FAIL` set to 1 simulates loss of RC input. `SIM_GPS1_ENABLE` set to 0 removes the first GPS | Excerpt of the ArduPilot simulation parameters page | <https://ardupilot.org/dev/docs/SITL_simulation_parameters.html> |

## 3. Not checked at all (author's recall). Check before relying on them

| Claim | Where to check |
| --- | --- |
| SITL parameter names `SIM_BATT_VOLTAGE` and `SIM_WIND_SPD` | `param show SIM_*` in MAVProxy. Session 2A tells the learner to do this first |
| SITL offers serial ports on TCP 5760, 5762 and 5763 | SITL start-up text, and the ArduPilot "Using SITL" page. The URL given in Session 4A for that page was not opened |
| How to set the position stream rate on a serial port (parameter family name differs between ArduPilot releases) | Module 2's lesson for TELEM2, and the current Copter parameter list |
| MAVLink `GLOBAL_POSITION_INT` units: latitude and longitude in degrees times 10 million, relative altitude in millimeters | <https://mavlink.io/en/messages/common.html#GLOBAL_POSITION_INT> |
| The MAVLink C headers are at `github.com/mavlink/c_library_v2` and provide `mavlink_parse_char` | That repository |
| cFS is NASA Goddard's C framework in which apps exchange messages on a software bus | <https://github.com/nasa/cFS> (returned HTTP 403 through the sandbox proxy) |
| ArduPilot keeps an automated SITL test suite in its repository | The ArduPilot repository, `Tools/autotest` |
| General statements in industry notes about spaceflight testbeds, fault-injection rehearsals, certified operators and inspectors, crimp force monitoring in production shops, and the rework against repair distinction | These describe common practice from the author's knowledge. Each note says so or cites a document from group 2. None names a company |
| The published URL of the F Prime cross-compilation tutorial, `https://fprime.jpl.nasa.gov/latest/docs/tutorials/cross-compilation/` | The file is `docs/tutorials/cross-compilation.md` in the repository. The web address was inferred from the install page's address |
| What the ground station shows when RC is lost while disarmed | Deliberately not stated. The learner records the exact text in Lesson 2 |
| Module 5 test card names and file paths | Module 5 was being written at the same time and its `test-cards/` folder was empty. Lesson 1 says "a Module 5 test card" without naming one. Add names to the matrix template once Module 5 is final |
| Whether the learner crimped the JST-GH terminals or used pre-crimped leads in Module 1 | Module 1 was not yet written. Lesson 3 says "the terminal type you crimped in Module 1" and tells the learner not to extract JST-GH terminals |

## Not built or tested

- **Nothing was run on a Raspberry Pi.** Session 4B's cross-compile, the PosixUartDriver swap, the native-build fallback and the `-j 1` advice are untested.
- **Nothing was run against ArduPilot SITL or a Pixhawk.** Sessions 1A, 2A, 2B and 4A's simulator steps are written from documentation excerpts and recall.
- **`MavlinkPositionSource`, `LogWriter` and `CameraManager` do not exist as code.** The designs in Sessions 4A and 4B come from reading F Prime v4.4.2 source. They are the learner's work, and the instructions for them have not been proven by building them.
- `camera_helper.py` was tested only with its fake camera.

## Where the course spec's NASA references were wrong or out of date

1. **NASA-STD-8739.4** was cited without a revision. Search results indicate the current document is Revision A (2016) with later changes, and that NASA also accepts IPC/WHMA-A-620 with its Space addendum as an equivalent. It was adopted alongside, not in its place.
2. **"fprime-tools" as the install step.** In v4.4.2 the documented entry point is `fprime-bootstrap`, which installs fprime-tools into a per-project environment.
3. **Raspberry Pi build.** Older F Prime material uses a `raspberrypi` toolchain and a Linux UART driver. v4.4.2's tutorial uses `aarch64-clang-linux` with a sysroot, and the driver is `PosixUartDriver`. (`fprime-util --help` in 4.4.0 still shows a `raspberrypi` example.)
4. **NASA/SP-2016-6105 Rev 2** appears to be right as recalled. No newer revision was found, and none was ruled out.
