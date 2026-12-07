# Module 11: facts to verify

Written 2026-12-07.

This module rests on public sources about what states, forces and organizations do. Only a few hosts could be opened from the authoring environment: nasa.gov, ecfr.gov (through its API) and ardupilot.org. Every other source was found with a web search and read **as a search summary only**: a few sentences produced by the search tool, not the page itself. A summary can drop a date, merge two sources or get a number wrong.

So the module is built to be checked by you. Lesson 1 and Lesson 2 each have the build step "open the source and confirm", with a status column for confirmed, corrected or could not open. Nothing in the "Still unverified" table below should be repeated outside this course until you have opened its source.

## Confirmed with URL and date 2026-12-07

Read in full at the source on 2026-12-07.

| Claim | Source opened 2026-12-07 |
| --- | --- |
| The RAMI tool (Radar Mining Monitoring) tracks gold mining in the Peruvian Amazon using C-band synthetic aperture radar from the Copernicus Sentinel-1 satellite together with high resolution Planet data. Radar passes through cloud. The lead developer is the Peruvian non-profit Conservación Amazónica (ACCA). SERVIR-Amazonia is a joint initiative of NASA and USAID. The article is dated 16 June 2021 and includes a photo of a gold mine taken by an uncrewed plane in May 2018, credited to Conservación Amazónica | [NASA: Teaming up to Track Illegal Amazon Gold Mines in Peru](https://www.nasa.gov/missions/servir/teaming-up-to-track-illegal-amazon-gold-mines-in-peru) |
| ArduPilot's note: "The low cost IMUs (accelerometers, gyros, compass) used in most autopilots drift too quickly to allow position estimation without an external velocity or position source." The page lists camera, beacon, optical flow and motion capture options for navigation without GPS | [ArduPilot Copter: Non-GPS Navigation](https://ardupilot.org/copter/docs/common-non-gps-navigation-landing-page.html) |
| ITAR, 22 CFR 120.50(a)(2): export includes "Releasing or otherwise transferring technical data to a foreign person in the United States (a deemed export)". 120.50(a)(1) covers actual shipment or transmission out of the United States | eCFR API, Title 22 as of 2026-12-01: `https://www.ecfr.gov/api/versioner/v1/full/2026-12-01/title-22.xml?part=120&section=120.50` |
| ITAR, 22 CFR 120.33: technical data includes information "in the form of blueprints, drawings, photographs, plans, instructions, or documentation" and software directly related to defense articles. Paragraph (b) leaves out "general scientific, mathematical, or engineering principles commonly taught in schools, colleges, and universities" and information in the public domain as defined in 120.34 | Same API, `section=120.33` and `section=120.34` |
| ITAR, 22 CFR 121.1, US Munitions List Category VIII(a)(5): "Unmanned aerial vehicles (UAVs) specially designed to incorporate a defense article". Category VIII(a)(10): "Target drones" | Same API, `part=121&section=121.1` |
| ITAR, 22 CFR 120.12: on submission of a Commodity Jurisdiction Determination Form (Form DS-4076), the Directorate of Defense Trade Controls determines whether an article or service is covered by the US Munitions List | Same API, `section=120.12` |
| EAR, 15 CFR 734.13(a)(2): export includes "Releasing or otherwise transferring 'technology' or source code (but not object code) to a foreign person in the United States (a 'deemed export')" | eCFR API, Title 15 as of 2026-12-03: `https://www.ecfr.gov/api/versioner/v1/full/2026-12-03/title-15.xml?part=734&section=734.13` |
| EAR, 15 CFR 734.7: unclassified technology or software is "published", and so not subject to the EAR, when made available to the public without restrictions, including by "posting on the Internet on sites available to the public". Paragraphs (b) and (c) keep certain encryption software and certain firearm files under the EAR | Same API, `section=734.7` |
| EAR, 15 CFR part 774 Supplement No. 1, entry 9A012: covers "UAVs" or unmanned "airships" "designed to have controlled flight out of the direct 'natural vision' of the 'operator'". Item a.1 is a maximum endurance less than 3 hours, a.2 is 3 hours or greater. Reasons for control listed: NS, MT, AT. Related controls point to US Munitions List Category VIII and entry 9A610 | Same API, `part=774` |
| EAR, 15 CFR 748.3: "You may ask BIS to provide you with the correct Export Control Classification Number (ECCN)" | Same API, `part=748&section=748.3` |
| The arithmetic in Build Session A and the bench demos: 0.4 pixels and 6.25 hectares for a 250 m sensor, 12 lines, 274 m per flight, 73 flights, 13 days, the four monthly rates 9.9, 22.5, 36.0 and 17.8, and a 445% increase being a factor of 5.45 | Run on 2026-12-07 with `code/jungle_reqs/`. `python3 -m pytest -q`: 33 passed, 1 skipped. With a reference answer for the learner function in place: 34 passed |
| Camera numbers, overlaps, line spacing of 28 m, photo spacing of 11.5 m, the 3 hectare and 12 minute limits | [AIRCRAFT.md](../AIRCRAFT.md), [MISSION.md](../MISSION.md), [Module 6 Lesson 1](../module-6-field-mission/lesson-1-mission-planning.md), read in the repository |

The eCFR's ordinary web pages (the `ecfr.gov/current/...` links in Lesson 4) were not opened in a browser. The text was read through the API addresses above. If a section link fails, go to ecfr.gov, choose the title and type the section number.

## Still unverified, with why

### Matters for law, safety or money

| Claim | Why unverified | What covers it |
| --- | --- | --- |
| Entry 9A012 of the Commerce Control List was revised by a Federal Register interim final rule of 21 January 2026 and a final rule of 14 August 2026 ("Streamlining Export Controls for Drone Exports") | Read as a search summary only. The current text of 9A012 itself is confirmed above | Lesson 4 gives no classification and has you write questions for a qualified person. Read the two Federal Register notices before quoting the history |
| Brazil: ANAC's rule RBAC-E 94 is the civil drone rule and sits beside rules from DECEA (airspace) and ANATEL (radio). Aircraft are registered in a system called SISANT. An ANAC questions page, last changed in 2018 according to the summary, said autonomous operations were prohibited | Read as a search summary only, and the page may be years out of date | Lesson 4 Step 1: you open the ANAC pages, write down what they say today with the page date, and write "not found, ask" where they are silent. Nothing in the course relies on these rules, because nothing is flown abroad |
| Who gives permission for flights in Brazilian protected areas or Indigenous territories | Not found at all | Lesson 4 Step 1 has you write "not found, ask". Do not assume |
| The eCFR `current` page links in Lesson 4 resolve to the sections named | Link form not opened | The fallback route through the ecfr.gov home page is in the lesson |
| MIL-STD-810 has methods for high temperature, humidity, rain and fungus, and RTCA DO-160 covers environmental tests for airborne equipment | Stated from general knowledge of the two standards. Neither was opened | Lesson 3 industry note only. Open the current editions before citing a method number |

This module adds no purchases, so no price needs checking.

### Claims about states, forces and organizations: all read as search summaries only

For each of these, the lesson step named in the last column has you open the source.

| Claim as used in the module | Source the summary came from | Covered by |
| --- | --- | --- |
| INPE's PRODES has given yearly deforestation rates since 1988, DETER has sent alerts since 2004. DETER began on 250 m data and saw only clearings above about 25 hectares, newer data brought this to about 3 hectares. Both are hampered by cloud. The NASA page itself would not open (earthobservatory.nasa.gov did not answer) | NASA Earth Observatory, INPE, Diniz and others 2015 | Lesson 1 rows 1 and 2 |
| IBAMA had 163 drones and 192 trained operators in January 2025 | Brazilian government news | Lesson 1 row 4 |
| Peru's SERNANP has 86 drones in 77 protected areas, 80 multirotor and 6 fixed wing with vertical takeoff. The article date was not visible | El Peruano | Lesson 1 row 5 |
| Drone images were filed with the environmental prosecutor in Madre de Dios, case at preliminary investigation | MAAP 126 | Lesson 1 row 6 |
| WWF-Brazil and the Kanindé association have worked with the Uru-Eu-Wau-Wau since 2019. Truck seizures followed | WWF, CNN | Lesson 1 row 7 |
| Hutukara Yanomami Association drone workshops 2022 to 2024. Territory about 10 million hectares | Mongabay 2025 | Lesson 1 row 8, Lesson 3 |
| The PNAS study by Slough and others, 2021: 39 communities selected, 3 declined, 37 controls. A 52% fall in the first year is quoted in summaries. The paper was not read, and the summaries did not give the full comparison. One reported criticism: no Peruvian authors | Rainforest Foundation US, Global Forest Watch, WRI | Lesson 1 row 9, Lesson 4 dilemma C |
| Sinangoe: community drone footage, 52 mining concessions suspended, Constitutional Court decision of January 2022. Sources differ on the date of the first ruling. The role of drone footage rests on the advocacy group's account | Amazon Frontlines, Mongabay, Amnesty International | Lesson 1 row 10 |
| Rainforest Connection's sound recorders: solar powered, in the canopy, detect chainsaws, sites in Pará. Performance claims are the organization's own | rfcx.org | Lesson 1 row 11 |
| XPRIZE Rainforest finals in Amazonas in 2024: 24 hours, 100 hectares, 48 hours to report. Winner named in November 2024 | XPRIZE, Mongabay | Lesson 1 row 12 |
| Drone counts of river dolphins on 80 km of the Juruá River were more accurate than human observers, with no sign of disturbance. The author list was not read | Oryx paper | Lesson 1 row 13 |
| INPE fire hotspots are point detections and burned area is worked out later | Brazilian government pages | Lesson 1 row 14 |
| SIVAM: over 500 monitoring devices, about US$1.4 billion, US contractor Raytheon with Brazilian partners. SIPAM is the program, Censipam the agency. Its purpose was disputed. The dates of the articles were not confirmed | IEEE Spectrum, Wilson Center, Censipam reports | Lesson 2 table |
| SISFRON: Brazilian Army border program, 16,886 km of land border, slow rollout, first phase on the Paraguay border | Pesquisa FAPESP, Jane's | Lesson 2 table |
| The Brazilian Air Force operates Hermes 900 aircraft. The Amazon mission description is the vendor's | Jane's, vendor page | Lesson 2 table |
| Yanomami territory: government reports a 94.11% fall in illegal mining by early 2025. Mongabay (September 2024) reports the Air Force failed to stop illegal flights and barred monitoring flights, and quotes "We have no confidence in the military" | Brazilian government news, Mongabay | Lesson 2 table, Lesson 4 dilemma A |
| Illegal miners use satellite internet to share warnings. Antennas seized. Federal prosecutors reached an agreement with the provider | Dialogue Earth, Agência Pública, federal prosecutors | Lesson 2 table |
| An Indigenous leader said monitoring could be done in safer ways, perhaps with drones | Dialogue Earth | Build Session A |
| Colombia: 119 attacks in 2024 and 180 in 2025 as of August (NBC, citing the Defense Ministry). 252 from January to July 2025 (EUAA). More than 320 since April 2024 (War on the Rocks). A 445% increase between 2024 and 2025 (UNMAS, citing the Defense Ministry). The periods used in the bench demo (8 months for B, 18 months for D) are this module's reading of the summaries | NBC News, EUAA, War on the Rocks, UNMAS | Lesson 2 bench demo and table |
| Colombia: Navy and Air Force ScanEagle use (trade show report). Armed drones built by a state company (NPR, July 2025). Drone spraying of coca announced December 2025, aerial spraying banned in 2015 | Army Recognition, NPR, Associated Press | Lesson 2 table |
| Peru: Army border patrols with drones in 2024. Joint operation with Brazil in May 2026. OSINFOR drone use. 2019 operation in La Pampa and the Dartmouth study | Andina, OSINFOR, Dartmouth, InSight Crime | Lesson 2 table |
| InSight Crime: nearly all equipment and training for Indigenous monitoring came from outside groups. The article title was not seen | InSight Crime | Lesson 4 concept |
| Agência Pública, 2021: of 14 fines for herbicide clearing from aircraft, 3 had been paid | Agência Pública | Lesson 4 dilemma B |
| CARE Principles: Collective benefit, Authority to control, Responsibility, Ethics, including free, prior and informed consent. The author name "Carroll and others, 2020" was added from memory of the citation | Data Science Journal DOI, university summaries | Lesson 4 concept. Confirm the authors at the DOI |
| Sandbrook, Ambio, 2015: possible harms to safety, privacy, psychological wellbeing and data security, and little field evidence. University of Bristol guidelines exist | Springer, University of Bristol | Lesson 4 concept and industry note |
| Position error under forest canopy: 2 to 5 m for mapping grade receivers and 7 to 10 m for recreation grade, under a meter in the open. Temperate forests only. No tropical study was found | Papers on PubMed Central | Lesson 3 concept. Your own measurement in the bench demo |
| ITU-R P.833-10: 0.17 decibels per meter at 949 MHz in a mixed forest near St Petersburg, and wide variation with species, density and water content | ITU recommendation | Lesson 3 concept. Module 9 range tests are the real check |
| Research flights under canopy without GPS: Karjalainen and others 2025 (stereo camera, boreal forest), SLOAM 2019 (laser scanner), Chisholm and others 2021 (parkland) | arXiv, MDPI | Lesson 3 concept and sources |

### Candidate topics that were researched and left out

Left out because no solid source was found, or the summary was too thin to build on:

- Bolivia: only one drone project on fire risk was found (Bolivia Flying Labs). No state program was found.
- ICMBio (Brazil's protected areas agency): old news items about drone purchases, nothing current.
- Use of drones by illegal miners or loggers themselves: no source found. The module says only what was found, which is satellite internet.
- Riverine uncrewed vessels: not found.
- Ecuador's and Peru's military drone inventories: one unconfirmed procurement report from a secondary outlet, not used.
- Landsat and Sentinel pixel sizes: not stated as facts about those satellites. Lesson 1 uses 30 m and 10 m as example pixel sizes only.

## Report to the course builder

1. **AUTHORING.md design rule 10** says "Civil use only. Nothing about weapons, targeting or defense applications." Lesson 2 of this module describes, at survey level and from public sources, that military and security uses exist. It teaches nothing operational. If Module 11 stays, rule 10 needs a sentence allowing sourced description of such uses in this module only.
2. **AUTHORING.md design rule 1** asks for 60 of 90 minutes with tools or parts in hand. This module's hands-on time is data, code and one ground measurement. The module README says so.
3. **Modules 8, 9 and 10 did not exist** when this module was written. Build Session A refers to "your Module 8 fixed wing design sheet", "your Module 9 range log" and "your Module 10 simulator results" without file names. Once those modules exist, replace these with the real file paths.
4. `build-record/` has no `mission/jungle/` folder or `photos/module-11/` folder yet. The lessons have the learner create them.
5. README.md, AIRCRAFT.md and the site's module list do not mention Module 11.
