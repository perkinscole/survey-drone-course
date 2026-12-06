# The rules that bind this mission

The survey in [MISSION.md](../MISSION.md) is flown under 14 CFR Part 107, with registration under Part 48 and Remote ID under Part 89. This file lists each rule that touches the survey, where to read it, and how the course meets it.

**How to use this file.** The "What it requires" column is a short paraphrase written without access to the eCFR site. It is a reading guide, not the rule. In Week 1 of the [study plan](study-plan.md) you read each section on eCFR and correct this file where it is wrong. Every row is listed in [TO-VERIFY.md](TO-VERIFY.md) until you have done that. Section links use the form `https://www.ecfr.gov/current/title-14/section-107.51`.

Metric values are conversions for use with MISSION.md. The rule is written in feet, statute miles and knots, and the rule's units are the ones that count.

## Before the aircraft may fly at all

| Rule | Section | What it requires | How the course meets it |
| --- | --- | --- | --- |
| Remote pilot certificate | [107.12](https://www.ecfr.gov/current/title-14/section-107.12) | Whoever handles the controls holds a remote pilot certificate with a small UAS rating, or is directly supervised by a certificated remote pilot in command who can take over at once | MR-11. [README.md](README.md) steps 1 to 7. No outdoor flight before the temporary certificate |
| Knowledge recency | [107.65](https://www.ecfr.gov/current/title-14/section-107.65) | Initial test or recurrent training completed within the previous 24 calendar months | Due month written in your calendar in Week 10 |
| Show documents on request | [107.7](https://www.ecfr.gov/current/title-14/section-107.7) | Present the certificate and identification, and make the aircraft and required records available, when the FAA or law enforcement asks | Flight check item 1: certificate, registration and site permission "in the bag" |
| Registration | [107.13](https://www.ecfr.gov/current/title-14/section-107.13), [Part 48](https://www.ecfr.gov/current/title-14/chapter-I/subchapter-C/part-48) | The aircraft is registered before it flies. Part 107 registration is per aircraft | MR-11. Register in FAADroneZone in Week 10, or earlier once the aircraft exists. Number in `build-record/parts/` |
| Marking | [48.205](https://www.ecfr.gov/current/title-14/section-48.205) | The registration number is legible on an outside surface of the aircraft | Label on an arm or the top plate. Checked in the Module 5 inspection |
| Remote ID | [89.105](https://www.ecfr.gov/current/title-14/section-89.105), [89.115](https://www.ecfr.gov/current/title-14/section-89.115) | A registered aircraft must broadcast Remote ID in flight, by being a Standard Remote ID aircraft or carrying a Remote ID broadcast module, unless it flies inside an FAA-recognized identification area | See the next section |
| Safe condition | [107.15](https://www.ecfr.gov/current/title-14/section-107.15) | The pilot checks before each flight that the aircraft is in a condition for safe operation, and stops flying when it is not | Preflight inspection list from study Week 8. Module 5 inspections. `preflight_inspection_done` in the flight log |

## Remote ID on a home-built aircraft

Remote ID is a radio broadcast of the aircraft's identity, position and height, and the position of its takeoff point or control station, that people nearby can receive on a phone.

The FAA gives three ways to comply: fly an aircraft built with Standard Remote ID, attach a Remote ID broadcast module, or fly only inside an FAA-recognized identification area (a fixed site, usually a model flying club field or a school). This aircraft is built from a kit and an open-source autopilot and has no built-in Remote ID. A survey wetland is not an identification area. So this aircraft uses **a stand-alone broadcast module**, as [AIRCRAFT.md](../AIRCRAFT.md) specifies: a module with its own GPS, its own battery and its own serial number, not wired to the autopilot.

What that means in practice:

| Point | Source | How the course meets it |
| --- | --- | --- |
| The module must be one the FAA has accepted | The maker files a Declaration of Compliance. Accepted modules are on the [FAA list](https://uasdoc.faa.gov/listDocs) | Module 0 homework and study Week 2: find the exact model on the list before it is ordered or used. Screenshot in `build-record/parts/` |
| The module's serial number is on the aircraft's registration | [89.115](https://www.ecfr.gov/current/title-14/section-89.115) and the [FAA registration page](https://www.faa.gov/uas/getting_started/register_drone) | Serial number recorded in `build-record/parts/` and entered in FAADroneZone. `remote_id_serial` in the flight log |
| An aircraft using a broadcast module must stay within visual line of sight | 89.115 and the [FAA Remote ID page](https://www.faa.gov/uas/getting_started/remote_id) | MR-9 already requires this |
| It must broadcast from takeoff to shutdown. If it is not working, do not take off. If it stops in flight, land as soon as practicable | 89.115 | Flight check item 1: "Remote ID is broadcasting". The module is charged and switched on, and its ready indication is seen, before arming. `remote_id_broadcast_confirmed` in the flight log |
| The module needs a clear view of the sky and must stay attached | Maker's instructions | Mounted on top of the aircraft in Module 3, counted in the weight budget and the balance check, on the preflight list |

Because the module is stand-alone, the autopilot does not know whether it is working. Nothing in ArduPilot will stop a takeoff if the module is off or its battery is flat. The check is yours, every flight. A phone app that receives Remote ID broadcasts is a direct way to confirm it. Ask the tutor in Module 4 to help you choose one.

Building your own aircraft does not exempt it. The rule's exemption for home-built aircraft is from the rules on how manufacturers must produce aircraft, not from the rule on how you must operate one. Confirm this reading in Part 89 in study Week 2.

## In the air

| Rule | Section | What it requires | How the course meets it |
| --- | --- | --- | --- |
| Height | [107.51(b)](https://www.ecfr.gov/current/title-14/section-107.51) | Not above 400 ft above ground level, unless within 400 ft of a structure | MR-3: survey at 60 m (197 ft), never above 120 m (394 ft). Geofence ceiling set in Module 4. `max_height_agl_m` in the flight log |
| Speed | 107.51(a) | Not above 87 knots (100 mph) groundspeed | Survey speed is 5 m/s, about 10 knots |
| Visibility | 107.51(c) | At least 3 statute miles, seen from the control station | Not in the SAFETY.md flight check. Add it when you do item 3, and log `visibility_sm` |
| Cloud clearance | 107.51(d) | At least 500 ft below and 2,000 ft horizontally from cloud | Same. With a survey height of about 200 ft, the cloud base must be about 700 ft above the ground or higher. Log `cloud_base_ft_agl` |
| Visual line of sight | [107.31](https://www.ecfr.gov/current/title-14/section-107.31) | The pilot, or a visual observer, can see the aircraft with unaided eyes (glasses allowed) for the whole flight, well enough to know its position, height, direction and whether it endangers anything | MR-9. The survey block in Module 6 Lesson 1 is laid out from a standing point that can see all of it. Trees around a wetland can block the view of a low aircraft: walk the site first |
| Visual observer | [107.33](https://www.ecfr.gov/current/title-14/section-107.33) | Optional. If used, the observer and pilot stay in direct communication and coordinate | Recommended for the survey flight. Briefing written in study Week 7 |
| Daylight and twilight | [107.29](https://www.ecfr.gov/current/title-14/section-107.29) | Night flight needs anti-collision lighting visible for 3 statute miles and current training. Flight in civil twilight needs the same lighting | MR-9: daylight only. Plan takeoff after sunrise and landing before sunset, so that no lighting rule applies. Beaver are most active at dusk, and that is a reason to ask the biologist about time of day, not a reason to fly at twilight without lights |
| Over people | [107.39](https://www.ecfr.gov/current/title-14/section-107.39), Subpart D | No flight over a person who is not directly taking part, unless they are under cover or in a stationary vehicle, or the aircraft meets one of the Subpart D categories. This aircraft meets none | Flight check item 6: people behind you and 10 m or more from the aircraft, no one under the flight path. The 10 m distance is a course number, not an FAA one |
| Over moving vehicles | [107.145](https://www.ecfr.gov/current/title-14/section-107.145) | Restricted in a similar way | The survey block does not cross a road. Check this when you draw it |
| Airspace | [107.41](https://www.ecfr.gov/current/title-14/section-107.41) | No flight in Class B, C or D airspace, or in the surface area of Class E airspace designated for an airport, without authorization from air traffic control | Site permission checklist. Flight check item 2. Authorization through [LAANC](https://www.faa.gov/uas/getting_started/laanc) or FAADroneZone. Reference number in the flight log |
| Near airports | [107.43](https://www.ecfr.gov/current/title-14/section-107.43) | Do not interfere with operations or traffic patterns at any airport, heliport or seaplane base | Study Week 4: sketch the traffic pattern of the nearest airport relative to the site |
| Restricted areas and flight restrictions | [107.45](https://www.ecfr.gov/current/title-14/section-107.45), [107.47](https://www.ecfr.gov/current/title-14/section-107.47) | No flight in prohibited or restricted areas without permission, or against a restriction issued by NOTAM, including temporary flight restrictions | Flight check item 2, done on the day, because temporary restrictions appear at short notice |
| Right of way | [107.37](https://www.ecfr.gov/current/title-14/section-107.37) | Yield to all other aircraft. Do not fly so close as to create a collision hazard | Emergency card, study Week 7: if a crewed aircraft approaches low, descend and land. Low helicopters and seaplanes are the likely ones over a wetland |
| Hazardous operation | [107.23](https://www.ecfr.gov/current/title-14/section-107.23) | No careless or reckless operation. Nothing dropped in a way that creates a hazard | Design rule 3 (simulate first), failsafes, and the wildlife limits |
| One aircraft, standing still | [107.35](https://www.ecfr.gov/current/title-14/section-107.35), [107.25](https://www.ecfr.gov/current/title-14/section-107.25) | One pilot flies one aircraft at a time. No flying from a moving vehicle except over a sparsely populated area | One aircraft. You fly standing at the takeoff point |
| Fitness | [107.17](https://www.ecfr.gov/current/title-14/section-107.17), [107.27](https://www.ecfr.gov/current/title-14/section-107.27) | Not if you know of a physical or mental condition that would interfere. The alcohol and drug rules for pilots apply | Not in the SAFETY.md flight check. Add a line to your own flight card. Cold hands at a winter wetland count |
| Pilot in command | [107.19](https://www.ecfr.gov/current/title-14/section-107.19) | One named person is responsible for the flight and must make sure the aircraft is no undue hazard to people, aircraft or property if control is lost | `remote_pilot_in_command` in the flight log. Failsafes and geofence in Module 4 |
| Emergencies | [107.21](https://www.ecfr.gov/current/title-14/section-107.21) | In an emergency the pilot may deviate from a rule as far as needed, and reports it if the FAA asks | Emergency card, flight check item 8 |
| Accident reporting | [107.9](https://www.ecfr.gov/current/title-14/section-107.9) | Report to the FAA within 10 calendar days any operation that causes serious injury, loss of consciousness, or damage to property other than the aircraft above $500 | `reportable_event_107_9` in the flight log. Confirm the thresholds in the rule in study Week 2 |

## The SAFETY.md flight check, mapped to rules

The flight check in [SAFETY.md](../SAFETY.md) has eight items. This is what each one satisfies.

| # | Flight check item | Rule it serves | Notes |
| --- | --- | --- | --- |
| 1 | Certificate, registration and site permission are in the bag. Remote ID is broadcasting | 107.12, 107.7, 107.13 and Part 48, 89.105 and 89.115 | Site permission is not an FAA rule. It is the landowner's, and MR-11 requires it |
| 2 | Airspace is checked today in an FAA-approved app, and the result is noted in the flight log | 107.41, 107.43, 107.45, 107.47, and 107.49(a) (know the local airspace and flight restrictions before flight) | "FAA-approved app" means a [B4UFLY](https://www.faa.gov/uas/getting_started/b4ufly) provider. An authorization, when needed, comes from a LAANC provider or FAADroneZone |
| 3 | Wind is 8 m/s or less. No rain or snow is falling | 107.49(a) (know the local weather), 107.15 | The 8 m/s limit is the course's, from MR-9. The FAA's weather limits are visibility and cloud clearance in 107.51, which this item does not mention. Check them here too |
| 4 | The behavior to be flown has already run in the simulator | No rule requires it. Supports 107.19 and 107.23 | Course design rule 3 |
| 5 | Failsafes are set and were tested on the ground: lost radio link, low battery, geofence | 107.49(c) (control link works), 107.49(d) (enough power for the flight), 107.19 | The ground test is your evidence that the control link was checked |
| 6 | People are behind you and at least 10 m from the aircraft. No one is under the flight path | 107.39, 107.49(a) (know where people and property are), 107.49(b) (everyone taking part is briefed) | Brief anyone with you, including the biologist, before takeoff |
| 7 | Wildlife limits in MISSION.md are met. If an animal reacts, land and leave | Not Part 107. Wildlife and land rules, and the biologist's limits | See the site permission checklist in [mission-brief.md](../module-0-setup/mission-brief.md) |
| 8 | You have said aloud what you will do if it flies away, drops, or loses link | 107.49(b), 107.21, 107.19 | If something does go wrong, 107.9 decides whether a report is due |

## What the flight check does not cover

Part 107 asks for these and the eight items do not name them. Put them on your own flight card in Module 4, between items 3 and 4, and tell the tutor so the gap is raised with the course builder.

1. **Visibility of 3 statute miles and cloud clearance** (107.51). Read the nearest METAR and look at the sky.
2. **Preflight inspection of the aircraft** (107.15, 107.49): propellers undamaged and tight, arms locked, battery strapped, payload pod and Remote ID module secure, nothing loose. 107.49 specifically asks that anything attached is secure and does not upset the handling.
3. **Pilot fitness** (107.17, 107.27).
4. **Registration number legible on the aircraft** (48.205).
5. **Time of day**: landing before sunset, or the twilight lighting rule in 107.29 applies.
6. **Line of sight for the whole planned path** (107.31), checked by walking the site, not assumed from the map.

## Rules that are not the FAA's

Part 107 is only about the air. Three other things bind this survey and no FAA certificate satisfies them:

- **Landowner permission**, in writing (MR-11).
- **Land manager rules**: federal, state and local land can ban or restrict launching, landing or operating a drone. National Park Service land and national wildlife refuges are examples. State and local rules vary and must be checked for the chosen site.
- **Wildlife protection**: federal and state law protect some species from disturbance, and the biologist's limits in MR-10 apply everywhere.

All three are in the site permission checklist in [mission-brief.md](../module-0-setup/mission-brief.md).

## Rules on the way

In August 2025 the FAA proposed a new Part 108 for flights beyond visual line of sight. Search results from late 2026 say the final rule had not been published and was due around the end of 2026. It does not change what this course does: the survey stays within sight under Part 107. Check the FAA's [Part 107 page](https://www.faa.gov/newsroom/small-unmanned-aircraft-systems-uas-regulations-part-107) for news when you start Week 1, because a new rule can amend Part 107 sections quoted here.

### Sources

Found by web search or written from known addresses. Not opened during writing. See [TO-VERIFY.md](TO-VERIFY.md).

- 14 CFR Part 107, Small Unmanned Aircraft Systems: https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-107
- 14 CFR Part 89, Remote Identification of Unmanned Aircraft: https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-89
- 14 CFR Part 48, Registration and Marking Requirements for Small Unmanned Aircraft: https://www.ecfr.gov/current/title-14/chapter-I/subchapter-C/part-48
- FAA, Small Unmanned Aircraft Systems (UAS) Regulations (Part 107), summary: https://www.faa.gov/newsroom/small-unmanned-aircraft-systems-uas-regulations-part-107
- FAA, Remote Identification of Drones: https://www.faa.gov/uas/getting_started/remote_id
- FAA, How to Register Your Drone: https://www.faa.gov/uas/getting_started/register_drone
- FAA, Declaration of Compliance list: https://uasdoc.faa.gov/listDocs
- FAA, UAS Data Exchange (LAANC): https://www.faa.gov/uas/getting_started/laanc
- FAA, B4UFLY: https://www.faa.gov/uas/getting_started/b4ufly
- Federal Register, Normalizing Unmanned Aircraft Systems Beyond Visual Line of Sight Operations (proposed rule, August 7, 2025): https://www.federalregister.gov/documents/2025/08/07/2025-14992/normalizing-unmanned-aircraft-systems-beyond-visual-line-of-sight-operations
