# To verify: faa-study

**Checked on 2026-12-06.** When this folder was written, no official page could be opened. On 2026-12-06 the rule text was read through the eCFR API (Title 14 as amended through 2026-11-23, Title 50 through 2026-12-03) and the FAA pages and PDFs were opened and read. Each item below is filed under Confirmed, Corrected or Still unverified. You do not need to re-check the Confirmed items. The Still unverified items each have a step in the lesson that makes them safe without a check.

eCFR API addresses used: `https://www.ecfr.gov/api/versioner/v1/full/2026-11-23/title-14.xml?part=107` (and `part=48`, `part=89`), and `https://www.ecfr.gov/api/versioner/v1/full/2026-12-03/title-50.xml?part=27`.

## Confirmed

### Numbers and steps

| Claim | Used in | Read at (2026-12-06) |
| --- | --- | --- |
| UAG test: 60 questions, 2 hours, 70% to pass | README step 4 | FAA testing matrix (revised 4/24/23), UAG row: https://www.faa.gov/sites/faa.gov/files/testing_matrix.pdf. Also ACS Appendix 1 |
| The test may include unscored validation questions. They are not in the 60, and the allotted time includes them | README step 4 | Same matrix, "Validation Questions" |
| 14 calendar day wait after a failed test | README step 4 | 14 CFR 107.71, and the matrix |
| Eligibility: age 16, English, no known physical or mental condition that would interfere | README step 1 | 14 CFR 107.61(a) to (c) |
| FTN comes from creating an IACRA profile, before registering for the test. Bring government photo identification | README step 2 | https://www.faa.gov/uas/commercial_operators/become_a_drone_pilot |
| Form 8710-13 in IACRA after the test, 17-digit exam ID, result may take up to 48 hours to appear, TSA security check, email with instructions to print the temporary certificate, permanent certificate by mail | README steps 6 and 7 | Same page, steps 4 to 6. Temporary certificate: 14 CFR 107.64 |
| Recurrent online training every 24 calendar months, no cost, "Part 107 Small UAS Recurrent (ALC-677)" | README step 10 | Same page, and 14 CFR 107.65 |
| "Part 107 Small UAS Initial (ALC-451)" is the course for existing Part 61 pilots | study-plan | Same page |
| Registration under Part 107: $5 per aircraft, valid 3 years, through FAADroneZone | README step 8 | https://www.faa.gov/uas/getting_started/register_drone, 14 CFR 48.30(a) and 48.100(c) |
| Registration certificate must be in your possession when you fly, paper or digital. Label the aircraft with the number | README step 8 | Same FAA page. Marking: 14 CFR 48.205 |
| Remote ID: three ways to comply. With a broadcast module the pilot must be able to see the aircraft at all times. The module serial number is listed on the registration, and a Part 107 pilot registers each device separately | README, rules file | https://www.faa.gov/uas/getting_started/remote_id, 14 CFR 89.110, 89.115, 48.110(a)(7) |
| Broadcast module must broadcast from takeoff to shutdown, must be checked before takeoff, and the aircraft must land as soon as practicable if it stops | rules file | 14 CFR 89.115(a)(2)(i), (a)(3), (a)(4) |
| Home-built aircraft are exempt from the production rules of Part 89 (Subpart F) but not from the operating rule (Subpart B) | rules file | 14 CFR 89.1, 89.101, 89.501(c) |
| UAG test has image-based chart questions, from the latest sectional charts, as of October 26, 2026. Printed supplements are still at test centers | README | FAA Airman Testing Community Advisory, October 2026: https://www.faa.gov/training_testing/testing/ATCA_October_2026.pdf |
| LAANC is available to Part 107 pilots through FAA-approved UAS service suppliers. Other requests go through FAADroneZone | README, rules file | https://www.faa.gov/uas/getting_started/laanc and https://www.faa.gov/uas/commercial_operators/part_107_airspace_authorizations |
| ACS (FAA-S-ACS-10B) has five areas: Regulations, Airspace Classification and Operating Requirements, Weather, Loading and Performance, Operations | README, study-plan | https://www.faa.gov/training_testing/testing/acs/uas_acs.pdf |
| The Remote Pilot Study Guide is FAA-G-8082-22, dated August 2016. The night and over-people rules date from Amendment 107-8 (2021) and Remote ID applies after September 16, 2023, so the guide predates them | study-plan | The guide's cover page, and the amendment notes in 14 CFR 107.29, 107.39 and 89.105 |
| The BlueMark db120 named in PARTS.md is on the FAA Declaration of Compliance list: type Broadcast Module, status accepted, tracking number RID000000058 | rules file, Module 0 homework | https://uasdoc.faa.gov/listDocs (the list's data service, searched for "db120") |
| Flying a survey whose data goes to a watershed association is not recreational. Research can use the recreational exception only for qualifying educational organizations | README | https://www.faa.gov/uas/recreational_flyers and https://www.faa.gov/uas/educational_users |

### Rule paraphrases

Every row of `rules-for-this-mission.md` was compared with the rule text.

| Section | Result |
| --- | --- |
| 107.12 | Confirmed: certificate, or direct supervision by a remote pilot in command who can take control immediately |
| 107.13, Part 48, 48.205 | Confirmed. 107.13 points to 91.203(a)(2). Marking is 48.205(a) to (c) |
| 107.15 | Confirmed |
| 107.17, 107.27 | Confirmed. 107.27 applies 91.17 and 91.19 |
| 107.19, 107.21 | Confirmed |
| 107.23, 107.25, 107.35 | Confirmed |
| 107.29 | Confirmed: lighting visible for at least 3 statute miles, training after April 6, 2021 for night, same lighting in civil twilight |
| 107.31, 107.33 | Confirmed |
| 107.37 | Confirmed |
| 107.39, Subpart D, 107.145 | Confirmed. Category 1 needs 0.55 lb or less (107.110), Categories 2 and 3 need an FAA-accepted declaration of compliance (107.115, 107.125), Category 4 needs an airworthiness certificate (107.140). A home-built 2.0 kg aircraft meets none |
| 107.41, 107.43, 107.45, 107.47 | Confirmed |
| 107.49 | Confirmed: (a)(1) weather, (a)(2) airspace and flight restrictions, (a)(3) people and property, (b) briefing, (c) control links, (d) power, (e) attached objects. The flight check mapping uses the right letters |
| 107.51 | Confirmed: (a) 87 knots (100 mph), (b) 400 ft and the structure exception, (c) 3 statute miles, (d) 500 ft below and 2,000 ft horizontally from cloud |
| 107.65 | Confirmed: 24 calendar months |
| 89.105, 89.115 | Confirmed |

### Document details

| Claim | Read at (2026-12-06) |
| --- | --- |
| Study Guide chapters: 1 regulations, 2 airspace, 3a and 3b weather, 4 loading, 5 emergency procedures, 6 crew resource management, 7 radio, 8 performance, 9 physiological factors, 10 decision-making, 11 airport operations, 12 maintenance and preflight | The guide's contents page: https://www.faa.gov/sites/faa.gov/files/uas/resources/policy_library/remote_pilot_study_guide.pdf |
| PHAK (FAA-H-8083-25C) chapters: 2 decision-making, 10 weight and balance, 11 performance, 12 weather theory, 13 weather services, 14 airport operations, 15 airspace | https://www.faa.gov/regulations_policies/handbooks_manuals/aviation/phak |
| The Supplement (FAA-CT-8080-2H) has a load factor chart (Figure 2). Its values match 1 / cosine of bank angle: 1.154 at 30 degrees, 1.414 at 45, 2.000 at 60 | https://www.faa.gov/training_testing/testing/supplements |
| Sectional charts mark wildlife areas, wilderness areas and national parks, with a request to fly 2,000 ft above them | Study Guide Chapter 2, and AIM 7-5-6: https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap7_section_5.html |
| METAR cloud heights are in hundreds of feet above ground level | Study Guide Chapter 3a |

### Links

These opened on 2026-12-06: the PHAK page, the Aeronautical Chart Users' Guide page, the VFR charts page, the testing supplements page, the advisory circular library, the UAS Facility Maps page, the Recreational Flyers page, the Declaration of Compliance list, the study materials FAQ, the ACS, the testing matrix, the UAG sample questions, the Study Guide PDF and AIM Chapter 11 Section 5.

eCFR path check: Part 48 is in Subchapter C and Parts 89 and 107 are in Subchapter F of Title 14, Chapter I, as the links say. The eCFR's HTML pages timed out, so the short section address form was not opened in a browser. If a section link fails, go to https://www.ecfr.gov, choose Title 14 and type the section number.

## Corrected

| What changed | Old | New | Source |
| --- | --- | --- | --- |
| Title of 107.9 in the rules table | "Accident reporting" | "Safety event reporting" | 14 CFR 107.9 |
| 107.9 property threshold wording | "damage ... above $500" | No report if the repair cost is $500 or less, or the fair market value is $500 or less in a total loss | 14 CFR 107.9(b) |
| Where the rule puts the module serial number on the registration | 89.115 only | 89.115(a)(1)(ii) and 48.110(a)(7) | Rule text |
| How a 107.9 report is filed (was not stated here) | none | Electronically starting from faa.gov/uas, or by phone to the FAA Regional Operations Center or the Flight Standards office | AC 107-2A paragraph 4.4.1 |
| NTSB reporting (was not stated here) | none | Separate duty under 49 CFR 830.5 | AIM 11-8-4 |
| Flight check item 1, in SAFETY.md and the mapping table | certificate, registration and site permission | adds photo identification | 14 CFR 107.7(a)(1) |
| Number of B4UFLY providers | five (as of August 2026) | six: Airspace Link, Aloft, AutoPylot, Avision, FlightLoop, UASidekick | https://www.faa.gov/uas/getting_started/b4ufly |
| Share of test questions per ACS area | not stated | Table added to study-plan.md (15 to 25, 15 to 25, 11 to 16, 7 to 11, 35 to 45 percent) | ACS Appendix 1 |
| AC 107-2 | "search for the current revision" | AC 107-2A, active, issued 2021-02-01 | FAA advisory circular library entry |
| Where the 2,000 ft request is documented | Chart Users' Guide | Study Guide Chapter 2 and AIM 7-5-6 | Those documents |
| Where the practice test is pointed to from | the sample question document | the FAA study materials FAQ page | https://www.faa.gov/faq/where-can-i-find-study-materials-part-107-aeronautical-knowledge-test |
| Part 108 status | "due around the end of 2026" from search results | No Part 108 in Title 14 on eCFR as amended through 2026-11-23 | eCFR structure for Title 14 |

## Still unverified

| Claim | Why | What the lesson does about it |
| --- | --- | --- |
| The exact knowledge test fee | The FAA pages read for this folder do not state a fee. The parts check found one FAA page that does: https://www.faa.gov/faq/how-much-does-it-cost-get-remote-pilot-certificate says testing centers charge "approximately $175" (read 2026-12-06). The vendor's site (faa.psiexams.com), which sets the exact figure, could not be opened | README step 4: read the price on the booking screen before paying |
| Whether FAASafety.gov lets someone without a certificate enroll in ALC-451 or ALC-677 as a review | FAASafety.gov could not be opened | study-plan: skip the review if enrollment is refused |
| The screens inside IACRA and FAADroneZone | Login-only sites that could not be opened. The steps are as the FAA's public pages describe them | Follow the on-screen prompts. The FAA page is linked beside each step |
| Whether a final Part 108 rule has been published with a later effective date | federalregister.gov could not be opened | rules file: the survey does not depend on it |
| https://tfr.faa.gov/, https://aviationweather.gov/, https://skyvector.com/ | Could not be opened. The FAA's own pages link to tfr.faa.gov | Used only as tools in study tasks. No rule, limit or fee in this folder depends on them. The flight-day airspace check uses a B4UFLY app, whose FAA page was read |
| The exact Chart Users' Guide page that shows the wildlife area symbol | The guide's PDF was not read | study-plan Week 3 points to the Study Guide and AIM text, which were read |

## Conflicts with shared course files, for the course builder

- The course README schedules outdoor test flights in Module 4 (Weeks 7 to 8) and Module 5, and also schedules the exam "before Module 6". With study finishing in Week 8 and the test in Week 10, the certificate arrives after those flights. See the timing note in study-plan.md.
- The SAFETY.md flight check now names visibility and cloud clearance (107.51), a preflight inspection of the aircraft (107.15, 107.49), pilot fitness (107.17, 107.27) and the registration marking. It still does not name time of day or line of sight for the whole path. See "What the flight check does not cover" in rules-for-this-mission.md.
