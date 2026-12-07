# Module 4: Flight control and autonomy (Weeks 7 to 8)

**Outcome.** You can set up, tune and program an autopilot.

**What gets built.** An autonomous survey mission, flown first in simulation and then in short test flights over the tarp test target.

**The gap this closes.** Autopilots, failsafes and onboard decision-making are where your software strength meets hardware. You already write state machines. Here one of them holds a 2 kg aircraft 60 m over a marsh.

## What you start with

From Modules 1 to 3: the airframe with motors, ESCs and props fitted and proven on the thrust stand, the harness (W2, W3, W8), and the payload pod with the Pi, camera and payload logger.

## The legal gate. Read this before anything else

Design rule 4: **no outdoor flight without the FAA remote pilot certificate, registration, Remote ID and written site permission** (MR-11).

You may not hold the certificate yet. The exam plan in [faa-study/](../faa-study/README.md) runs alongside Modules 1 to 4. So this module is written in two tracks:

| | Gate met | Gate not met yet |
| --- | --- | --- |
| Lessons 1 to 4 | All of it | All of it. Every step is in SITL or on the ground with props off |
| Build Session A (simulator) | All of it | All of it |
| Build Session B, fault hunt | All of it | All of it |
| Build Session B, first hover and tarp mission | Fly them | Do not fly. The two test cards go to the Module 5 flight session. M4-A is flown with TC-05 and M4-B after TC-10 has passed |

Nothing in the module's definition of done needs a flight. If the gate is not met you finish the module and lose nothing but the calendar order.

**The recreational exception is not a way around the gate.** The FAA lets people fly without a remote pilot certificate under the Exception for Limited Recreational Operations of Unmanned Aircraft (49 U.S.C. 44809). The FAA's list of its rules: fly only for recreational purposes (personal enjoyment), follow the safety guidelines of an FAA-recognized community-based organization, keep the aircraft in visual line of sight, give way to other aircraft, get authorization before flying in controlled airspace, stay at or below 400 feet in uncontrolled airspace, pass the free TRUST test and carry proof, register an aircraft of 250 g or more and mark it, broadcast Remote ID, and do not endanger the airspace. The FAA says payment is not what decides whether a flight is recreational, and gives this as an example of a flight that is not: "volunteering to use your drone to survey coastlines on behalf of a non-profit organization." Its advice is "When in doubt, assume Part 107." These test flights exist to qualify an aircraft for an invasive plant survey whose results go to a watershed association and the landowner. That is close to the FAA's own example, so they are Part 107 flights.

Research and education can count under 44809, but only for qualifying educational organizations: institutions of higher education, JROTC programs, and educational programs chartered by an FAA-recognized community-based organization. A private course of self-study is none of those. This course does not use the exception. This is a reading of the FAA's pages, not legal advice. Sources, read 2026-12-06: [FAA recreational flyers page](https://www.faa.gov/uas/recreational_flyers), [FAA educational users page](https://www.faa.gov/uas/educational_users) and [Advisory Circular 91-57D](https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC_91-57D.pdf) (dated 6/24/25).

**Where test flights happen.** In an open field, away from wildlife, over the 2 m x 2 m brown tarp. Never at the survey site. The survey site is Module 6.

## Session order

| Session | File | What you do |
| --- | --- | --- |
| Lesson 1 | [lesson-1-autopilot-setup.md](lesson-1-autopilot-setup.md) | Install ArduPilot Copter, calibrate, set up radio, ESCs, battery monitor, modes and Remote ID. Props off |
| Lesson 2 | [lesson-2-simulation.md](lesson-2-simulation.md) | Install SITL, build the survey grid two ways, fly it in simulation with the payload logger attached |
| Build Session A | [build-session-a.md](build-session-a.md) | Simulator session: the full mission end to end, one injected failure per run, then write the flight test cards |
| Lesson 3 | [lesson-3-tuning-failsafes.md](lesson-3-tuning-failsafes.md) | Tuning concepts, then radio, ground station, battery and fence failsafes, each triggered in SITL. RC failsafe ground test, props off |
| Lesson 4 | [lesson-4-onboard-autonomy.md](lesson-4-onboard-autonomy.md) | The Pi detects the tarp, pauses the mission, takes a burst at the same height, resumes. The pilot always overrides |
| Build Session B | [build-session-b.md](build-session-b.md) | Fault hunt in the configuration. Then, only if the gate is met, first hover and a short mission over the tarp |

## Tools and parts

- The aircraft from Module 3, **props off** for every session except the flight part of Build Session B.
- Laptop with a ground station (Mission Planner or QGroundControl) and, from Lesson 2, ArduPilot SITL. SITL needs Linux, Windows with WSL2, or macOS.
- ExpressLRS transmitter, charged.
- One 4S pack at storage voltage or above, the cell checker, the multimeter, the smoke stopper, the fire kit.
- USB cable for the Pixhawk.
- The Remote ID module, charged, and a phone with a Remote ID receiver app.
- The 2 m x 2 m brown tarp and four stakes.
- A strip of masking tape (motor direction check).
- Python 3 with `pymavlink`, `numpy`, `Pillow` and `pytest` on the laptop: `pip install pymavlink numpy Pillow pytest`.

## Code

[code/README.md](code/README.md). The survey grid generator, the SITL helper scripts, the tarp detector with its pause logic, and the fault planting script.

## A warning about parameter names

ArduPilot renames parameters between releases. Copter 4.7 renamed a batch of them and changed some units from centimeters to meters (for example `RTL_ALT` in cm became `RTL_ALT_M` in m, and `ARMING_CHECK` became `ARMING_SKIPCHK` with the meaning inverted). On 2026-12-06 every parameter name, value and unit in this module was checked against the [Copter 4.7.3 parameter list](https://ardupilot.org/copter/docs/parameters-Copter-stable-V4.7.3.html), which was the stable release that day, and against ArduPilot's [parameter name changes](https://ardupilot.org/copter/docs/common-param-name-changes.html) page. [TO-VERIFY.md](TO-VERIFY.md) lists what was confirmed, what was corrected and what is still open.

The lessons are written for Copter 4.7.3. Write down the version your Pixhawk reports in Lesson 1. If it is 4.7.x, use the names as written. If it is older or newer, the list in your ground station comes from the firmware on your Pixhawk and is the authority: find each name there and read its unit before you type a number. If a name in a lesson is not in your list, do not guess. Search the list for the last word of the name, or look it up on the name changes page.

## Definition of done for the module

1. Baseline parameter file saved in `build-record/parameters/`, with voltage reading within 0.1 V of the multimeter and all four motors correct in the motor test.
2. The survey mission flown end to end in SITL with the payload logger attached, and its flight time compared with MR-7 in writing.
3. Four SITL runs with one injected failure each, with the observed behavior recorded.
4. Radio, ground station, battery and fence failsafes each triggered in SITL, and the RC failsafe proven on the real aircraft on the ground.
5. The detector pauses, bursts and resumes in SITL without changing height, and stands down when you change mode.
6. The planted configuration fault found by measurement, and the aircraft back on its baseline with zero parameter differences.
7. Test cards M4-A and M4-B written. Flown, or marked "waiting on legal gate" and handed to Module 5.

## Other files

- [PHOTOS-NEEDED.md](PHOTOS-NEEDED.md): the shot list.
- [TO-VERIFY.md](TO-VERIFY.md): what was checked at the source on 2026-12-06, what was corrected, and what is still open.
- [tutor/](tutor/): one tutor prompt per lesson.
