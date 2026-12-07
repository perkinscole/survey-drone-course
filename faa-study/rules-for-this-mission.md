# The rules that bind this mission

The survey in [MISSION.md](../MISSION.md) is flown under 14 CFR Part 107, with registration under Part 48 and Remote ID under Part 89. This file lists each rule that touches the survey, where to read it, and how the course meets it.

**How to use this file.** The "What it requires" column is a short paraphrase. It is a reading guide, not the rule. Every row was checked on 2026-12-06 against the rule text from eCFR (Title 14 as amended through 2026-11-23), and the corrections are recorded in [TO-VERIFY.md](TO-VERIFY.md). In Week 1 of the [study plan](study-plan.md) you read each section yourself, because the test asks for them. Section links use the form `https://www.ecfr.gov/current/title-14/section-107.51`.

Metric values are conversions for use with MISSION.md. The rule is written in feet, statute miles and knots, and the rule's units are the ones that count.

## Before the aircraft may fly at all

| Rule | Section | What it requires | How the course meets it |
| --- | --- | --- | --- |
| Remote pilot certificate | [107.12](https://www.ecfr.gov/current/title-14/section-107.12) | Whoever handles the controls holds a remote pilot certificate with a small UAS rating, or is directly supervised by a certificated remote pilot in command who can take over at once | MR-11. [README.md](README.md) steps 1 to 7. No outdoor flight before the temporary certificate |
| Knowledge recency | [107.65](https://www.ecfr.gov/current/title-14/section-107.65) | Initial test or recurrent training completed within the previous 24 calendar months | Due month written in your calendar in Week 10 |
| Show documents on request | [107.7](https://www.ecfr.gov/current/title-14/section-107.7) | Have the certificate and identification on you and within reach whenever you fly. Present them when the FAA, the NTSB, the TSA or any federal, state or local law enforcement officer asks. Make required records, and the aircraft for inspection, available to the FAA | Flight check item 1: certificate, photo identification, registration and site permission "in the bag" |
| Registration | [107.13](https://www.ecfr.gov/current/title-14/section-107.13), [Part 48](https://www.ecfr.gov/current/title-14/chapter-I/subchapter-C/part-48) | The aircraft is registered before it flies (107.13 points to 91.203(a)(2), and Part 48 is how a small aircraft is registered). Part 107 registration is per aircraft, costs $5 and lasts 3 years (48.30, 48.100) | MR-11. Register in FAADroneZone in Week 10, or earlier once the aircraft exists. Number in `build-record/parts/` |
| Marking | [48.205](https://www.ecfr.gov/current/title-14/section-48.205) | The registration number is legible, fixed so that it stays on for the whole flight, and displayed on an outside surface of the aircraft (48.205(a) to (c)) | Label on an arm or the top plate. Checked in the Module 5 inspection |
| Remote ID | [89.105](https://www.ecfr.gov/current/title-14/section-89.105), [89.115](https://www.ecfr.gov/current/title-14/section-89.115) | An aircraft that is registered, or must be, may fly only as a Standard Remote ID aircraft (89.110), or with a Remote ID broadcast module (89.115(a)), or inside an FAA-recognized identification area (89.115(b)) | See the next section |
| Safe condition | [107.15](https://www.ecfr.gov/current/title-14/section-107.15) | The pilot checks before each flight that the aircraft is in a condition for safe operation, and stops flying when it is not | Preflight inspection list from study Week 8. Module 5 inspections. `preflight_inspection_done` in the flight log |

## Remote ID on a home-built aircraft

Remote ID is a radio broadcast of the aircraft's identity, position and height, and the position of its takeoff point or control station, that people nearby can receive on a phone.

The FAA gives three ways to comply: fly an aircraft built with Standard Remote ID, attach a Remote ID broadcast module, or fly only inside an FAA-recognized identification area (a fixed site, usually a model flying club field or a school). This aircraft is built from a kit and an open-source autopilot and has no built-in Remote ID. A river marsh is not an identification area. So this aircraft uses **a stand-alone broadcast module**, as [AIRCRAFT.md](../AIRCRAFT.md) specifies: a module with its own GPS, its own battery and its own serial number, not wired to the autopilot.

What that means in practice:

| Point | Source | How the course meets it |
| --- | --- | --- |
| The module must be one the FAA has accepted | 89.115(a)(1)(i): the module's serial number must be listed on an FAA-accepted declaration of compliance, which the maker files. Accepted modules are on the [FAA list](https://uasdoc.faa.gov/listDocs) | The module named in PARTS.md, the BlueMark db120, was found on the list on 2026-12-06: make BlueMark, model db120, type Broadcast Module, status accepted, tracking number RID000000058. When the module arrives, read the make and model printed on its label and on the box. If it does not say db120, stop: a different model needs its own entry on the list. Photo of the label in `build-record/parts/` |
| The module's serial number is on the aircraft's registration | 89.115(a)(1)(ii), [48.110(a)(7)](https://www.ecfr.gov/current/title-14/section-48.110) and the [FAA registration page](https://www.faa.gov/uas/getting_started/register_drone). A module serial number can be on only one registration at a time | Serial number read off the module's own label, recorded in `build-record/parts/` and entered in FAADroneZone. `remote_id_serial` in the flight log |
| An aircraft using a broadcast module must stay within visual line of sight | 89.115(a)(2)(ii) and the [FAA Remote ID page](https://www.faa.gov/uas/getting_started/remote_id): the person at the controls must be able to see the aircraft at all times | MR-9 already requires this |
| It must broadcast from takeoff to shutdown. Before takeoff you must make sure it is working. If it stops in flight, land as soon as practicable | 89.115(a)(2)(i), (a)(3) and (a)(4) | Flight check item 1: "Remote ID is broadcasting". The module is charged and switched on, and its ready indication is seen, before arming. `remote_id_broadcast_confirmed` in the flight log |
| The module needs a clear view of the sky and must stay attached | Maker's instructions | Mounted on top of the aircraft in Module 3, counted in the weight budget and the balance check, on the preflight list |

Because the module is stand-alone, the autopilot does not know whether it is working. Nothing in ArduPilot will stop a takeoff if the module is off or its battery is flat. The check is yours, every flight. A phone app that receives Remote ID broadcasts is a direct way to confirm it. Ask the tutor in Module 4 to help you choose one.

Building your own aircraft does not exempt it. Part 89 defines a home-built unmanned aircraft as one "that an individual built solely for education or recreation" (89.1), and exempts it only from Subpart F, the design and production rules (89.501(c)). The operating rule in Subpart B applies to anyone flying an aircraft that is registered or must be registered (89.101), and this one must be.

## In the air

| Rule | Section | What it requires | How the course meets it |
| --- | --- | --- | --- |
| Height | [107.51(b)](https://www.ecfr.gov/current/title-14/section-107.51) | Not above 400 ft above ground level, unless within a 400 ft radius of a structure and no more than 400 ft above its top | MR-3: survey at 60 m (197 ft), never above 120 m (394 ft). Geofence ceiling set in Module 4. `max_height_agl_m` in the flight log |
| Speed | 107.51(a) | Not above 87 knots (100 mph) groundspeed | Survey speed is 5 m/s, about 10 knots |
| Visibility | 107.51(c) | Flight visibility of at least 3 statute miles, as observed from the control station | SAFETY.md flight check item 5. Log `visibility_sm` |
| Cloud clearance | 107.51(d) | At least 500 ft below and 2,000 ft horizontally from cloud | Same. With a survey height of about 200 ft, the cloud base must be about 700 ft above the ground or higher. Log `cloud_base_ft_agl` |
| Visual line of sight | [107.31](https://www.ecfr.gov/current/title-14/section-107.31) | The pilot, or a visual observer, can see the aircraft with unaided eyes (glasses allowed) for the whole flight, well enough to know its position, height, direction and whether it endangers anything | MR-9. The survey block in Module 6 Lesson 1 is laid out from a standing point that can see all of it. Trees around a marsh can block the view of a low aircraft: walk the site first |
| Visual observer | [107.33](https://www.ecfr.gov/current/title-14/section-107.33) | Optional. If used, the observer and pilot keep effective communication at all times, the observer can see the aircraft as 107.31 requires, and both scan for collision hazards | Recommended for the survey flight. Briefing written in study Week 7 |
| Daylight and twilight | [107.29](https://www.ecfr.gov/current/title-14/section-107.29) | Night flight needs anti-collision lighting visible for at least 3 statute miles, with a flash rate sufficient to avoid a collision, and a knowledge test or training completed after April 6, 2021. Flight in civil twilight (the 30 minutes before official sunrise and the 30 minutes after official sunset) needs the same lighting | MR-9: daylight only. Plan takeoff after sunrise and landing before sunset, so that no lighting rule applies. Low sun also puts long shadows across the reed stands, which is one more reason to fly nearer midday |
| Over people | [107.39](https://www.ecfr.gov/current/title-14/section-107.39), Subpart D | No flight over a person who is not directly taking part, unless they are under cover or in a stationary vehicle, or the aircraft meets one of the Subpart D categories. This aircraft meets none | Flight check item 8: people behind you and 10 m or more from the aircraft, no one under the flight path. The 10 m distance is a course number, not an FAA one |
| Over moving vehicles | [107.145](https://www.ecfr.gov/current/title-14/section-107.145) | No flight over a person inside a moving vehicle unless a Subpart D category is met, and then only inside a closed or restricted-access site or without sustained flight over the vehicles. This aircraft meets no category | The survey block does not cross a road. Check this when you draw it |
| Airspace | [107.41](https://www.ecfr.gov/current/title-14/section-107.41) | No flight in Class B, C or D airspace, or in the surface area of Class E airspace designated for an airport, without authorization from air traffic control | Site permission checklist. Flight check item 4. Authorization through [LAANC](https://www.faa.gov/uas/getting_started/laanc) or FAADroneZone. Reference number in the flight log |
| Near airports | [107.43](https://www.ecfr.gov/current/title-14/section-107.43) | Do not interfere with operations or traffic patterns at any airport, heliport or seaplane base | Study Week 4: sketch the traffic pattern of the nearest airport relative to the site |
| Restricted areas and flight restrictions | [107.45](https://www.ecfr.gov/current/title-14/section-107.45), [107.47](https://www.ecfr.gov/current/title-14/section-107.47) | No flight in prohibited or restricted areas without permission, or against a restriction issued by NOTAM, including temporary flight restrictions | Flight check item 4, done on the day, because temporary restrictions appear at short notice |
| Right of way | [107.37](https://www.ecfr.gov/current/title-14/section-107.37) | Yield to all other aircraft: give way, and do not pass over, under or ahead unless well clear. Do not fly so close as to create a collision hazard | Emergency card, study Week 7: if a crewed aircraft approaches low, descend and land. Low helicopters and seaplanes are the likely ones over a river marsh |
| Hazardous operation | [107.23](https://www.ecfr.gov/current/title-14/section-107.23) | No careless or reckless operation. Nothing dropped in a way that creates a hazard | Design rule 3 (simulate first), failsafes, and the wildlife limits |
| One aircraft, standing still | [107.35](https://www.ecfr.gov/current/title-14/section-107.35), [107.25](https://www.ecfr.gov/current/title-14/section-107.25) | One pilot flies one aircraft at a time. No flying from a moving aircraft. No flying from a moving land or water vehicle except over a sparsely populated area | One aircraft. You fly standing at the takeoff point |
| Fitness | [107.17](https://www.ecfr.gov/current/title-14/section-107.17), [107.27](https://www.ecfr.gov/current/title-14/section-107.27) | Not if you know of a physical or mental condition that would interfere. The alcohol and drug rules for pilots apply | SAFETY.md flight check item 2. Cold hands at a late winter marsh count |
| Pilot in command | [107.19](https://www.ecfr.gov/current/title-14/section-107.19) | One named person is responsible for the flight and must make sure the aircraft is no undue hazard to people, aircraft or property if control is lost | `remote_pilot_in_command` in the flight log. Failsafes and geofence in Module 4 |
| Emergencies | [107.21](https://www.ecfr.gov/current/title-14/section-107.21) | In an emergency the pilot may deviate from a rule as far as needed, and reports it if the FAA asks | Emergency card, flight check item 10 |
| Safety event reporting | [107.9](https://www.ecfr.gov/current/title-14/section-107.9) | Report to the FAA no later than 10 calendar days after any operation involving (a) serious injury to any person or any loss of consciousness, or (b) damage to property other than the aircraft, unless the repair cost is $500 or less or the property's fair market value is $500 or less in a total loss | `reportable_event_107_9` in the flight log. How to file: [AC 107-2A](https://www.faa.gov/regulations_policies/advisory_circulars/index.cfm/go/document.information/documentID/1038977) paragraph 4.4.1 says electronically starting from faa.gov/uas, or by phone to the FAA Regional Operations Center or the Flight Standards office. A death, a serious injury or a midair collision must also be reported to the NTSB under 49 CFR 830.5, a separate duty ([AIM 11-8-4](https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap11_section_8.html)) |

## The SAFETY.md flight check, mapped to rules

The flight check in [SAFETY.md](../SAFETY.md) has ten items. This is what each one satisfies.

| # | Flight check item | Rule it serves | Notes |
| --- | --- | --- | --- |
| 1 | Certificate, photo identification, registration and site permission are in the bag. The registration number is marked on the outside of the aircraft. Remote ID is broadcasting | 107.12, 107.7, 107.13 and Part 48 (48.205 for the marking), 89.105 and 89.115 | Site permission is not an FAA rule. It is the landowner's, and MR-11 requires it |
| 2 | You are fit to fly: rested, not ill, no alcohol or impairing medicine | 107.17, 107.27 | |
| 3 | The aircraft has passed its preflight inspection checklist today | 107.15, 107.49 | 107.49(e) asks that anything attached is secure and does not upset the handling |
| 4 | Airspace is checked today in an FAA-approved app, and the result is noted in the flight log | 107.41, 107.43, 107.45, 107.47, and 107.49(a)(2) (assess the local airspace and flight restrictions before flight) | "FAA-approved app" means a [B4UFLY](https://www.faa.gov/uas/getting_started/b4ufly) provider. The FAA page listed six on 2026-12-06: Airspace Link, Aloft, AutoPylot, Avision, FlightLoop and UASidekick. An authorization, when needed, comes from a LAANC provider or FAADroneZone |
| 5 | Wind is 8 m/s or less. No rain or snow is falling. Visibility and distance from clouds meet the Part 107 minimums | 107.49(a)(1) (assess the local weather), 107.15, 107.51(c) and (d) | The 8 m/s limit is the course's, from MR-9. The FAA's weather limits are visibility and cloud clearance in 107.51. Read the nearest METAR and look at the sky |
| 6 | The behavior to be flown has already run in the simulator | No rule requires it. Supports 107.19 and 107.23 | Course design rule 3 |
| 7 | Failsafes are set to the values in the AIRCRAFT.md settings table: lost radio link, lost ground station link, low battery, geofence, with the return height at 60 m. Lost radio link was tested on the ground with props off. The others were tested in the simulator. The laptop is connected before takeoff. With the fence on, the aircraft will not arm until the GPS has a position | 107.49(c) (control link works), 107.49(d) (enough power for the flight), 107.19 | The ground test is your evidence that the control link was checked |
| 8 | People are behind you and at least 10 m from the aircraft. No one is under the flight path | 107.39, 107.49(a)(3) (know where people and property are), 107.49(b) (everyone taking part is briefed) | Brief anyone with you, including a visual observer, before takeoff |
| 9 | The wildlife limits in MR-10 of MISSION.md are met. If any animal reacts to the aircraft, land and leave | Not Part 107. Wildlife and land rules, and the MR-10 limits you apply on site | See the site permission checklist in [mission-brief.md](../module-0-setup/mission-brief.md) |
| 10 | You have said aloud what you will do if it flies away, drops, or loses link | 107.49(b), 107.21, 107.19 | If something does go wrong, 107.9 decides whether a report is due |

## What the flight check does not cover

Part 107 asks for these and the ten items do not name them. Put them on your own flight card in Module 4, and tell the tutor so the gap is raised with the course builder.

1. **Time of day**: landing before sunset, or the twilight lighting rule in 107.29 applies.
2. **Line of sight for the whole planned path** (107.31), checked by walking the site, not assumed from the map.

## Rules that are not the FAA's

Part 107 is only about the air. Three other things bind this survey and no FAA certificate satisfies them:

- **Landowner permission**, in writing (MR-11).
- **Land manager rules**: federal, state and local land can ban or restrict launching, landing or operating a drone. The FAA's own manual says landing an aircraft on land or water run by the National Park Service, the Fish and Wildlife Service or the Forest Service is prohibited without that agency's authorization ([AIM 7-5-6](https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap7_section_5.html)), and 50 CFR 27.34 bans unauthorized takeoff and landing on a national wildlife refuge. State and local rules vary. The land manager's written permission must name the rule that applies to the chosen site.
- **Wildlife protection**: federal and state law protect some species from disturbance, and the limits in MR-10 apply everywhere. You apply them yourself by looking at the site before each flight.

All three are in the site permission checklist in [mission-brief.md](../module-0-setup/mission-brief.md).

## Rules on the way

In August 2025 the FAA proposed a new Part 108 for flights beyond visual line of sight. On 2026-12-06 the eCFR's Title 14 (amended through 2026-11-23) had no Part 108, so no final rule was in force. The Federal Register site could not be opened to see whether one has been published with a later effective date. It does not change what this course does: the survey stays within sight under Part 107. If a tutor or a news item tells you Part 107 has been amended, read the section on eCFR before the next flight, because a new rule can amend Part 107 sections quoted here.

### Sources

The rule text of Parts 48, 89 and 107 was read through the eCFR's API on 2026-12-06 (Title 14 as amended through 2026-11-23). The FAA pages below were opened and read the same day. The Federal Register page could not be opened. See [TO-VERIFY.md](TO-VERIFY.md).

- FAA, Advisory Circular 107-2A (how to file a 107.9 report, paragraph 4.4.1): https://www.faa.gov/regulations_policies/advisory_circulars/index.cfm/go/document.information/documentID/1038977
- FAA, Aeronautical Information Manual, 7-5-6 (federal wildlife refuges, parks and forests) and 11-8-4 (accidents and incidents): https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap7_section_5.html and https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap11_section_8.html
- 50 CFR 27.34, Aircraft (national wildlife refuges): https://www.ecfr.gov/current/title-50/section-27.34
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
