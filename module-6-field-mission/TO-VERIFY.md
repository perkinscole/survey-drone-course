# To verify: Module 6

**Checked on 2026-12-06.** When this module was written no web page could be opened. On 2026-12-06 the FAA pages, the regulations (eCFR API), the OpenDroneMap documentation, the ODM and WebODM repository files and the ArduPilot source were opened and read. Journals, crwa.org and the other mission research pages, mass.gov, nps.gov, fws.gov, QGIS, ExifTool, GitHub Docs, vendor battery pages and SORTEE could still not be opened. Each item is filed under Confirmed, Corrected or Still unverified. Every Still unverified item has a step in the lesson that makes it safe without a check.

## Confirmed

| Claim | Read at (2026-12-06) |
| --- | --- |
| 14 CFR 107.9 is titled "Safety event reporting". Report no later than 10 calendar days after an operation involving serious injury to any person or any loss of consciousness, or damage to property other than the aircraft unless the repair cost, or the fair market value in a total loss, does not exceed $500 | Rule text, eCFR API, Title 14 as amended through 2026-11-23, part 107 |
| NTSB notification under 49 CFR 830.5 is a separate duty from 107.9 | FAA Aeronautical Information Manual 11-8-4: https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap11_section_8.html |
| LAANC gives near real-time authorization in controlled airspace at or below the UAS Facility Map altitude, through FAA-approved service suppliers | https://www.faa.gov/uas/getting_started/laanc and https://www.faa.gov/uas/commercial_operators/part_107_airspace_authorizations |
| FAA Advisory Circular 120-51E, Crew Resource Management Training, status Active, issued 2004-01-22 | https://www.faa.gov/regulations_policies/advisory_circulars/index.cfm/go/document.information/documentid/22879 |
| A visual observer is optional under Part 107 ("If a visual observer is used"). Flight over people not taking part is barred unless they are under cover or a Subpart D category is met | 14 CFR 107.33, 107.39 |
| Federal land: landing an aircraft on National Park Service, Fish and Wildlife Service or Forest Service land is prohibited without the agency's authorization. On refuges, 50 CFR 27.34 and 27.51 | AIM 7-5-6: https://www.faa.gov/air_traffic/publications/atpubs/aim_html/chap7_section_5.html, and 50 CFR part 27 (eCFR API, 2026-12-03) |
| `sim_vehicle.py -l LAT,LON,ALT,HEADING` starts SITL at a custom location | `-l`, `--custom-location`, "set custom start location (lat,lon,alt,heading)" in https://github.com/ArduPilot/ardupilot/blob/master/Tools/autotest/sim_vehicle.py |
| The Module 4 commands quoted in Lesson 1 (`survey_grid.py` options, `sitl_helpers.position_logger`, `sitl_helpers.fly_mission`, ports 5762 and 5763) | Checked against `module-4-flight-control-autonomy/code/` as it is in the repository today |
| The logger column names (`alt_msl_m`, `fix_type`, `hdop`, `pos_age_s` and the others) | Checked against `module-2-sensing-payloads/code/payload_logger/payload_logger/csvlog.py` today |
| ODM reads `geo.txt` from the base of the project folder: first line the coordinate system (for example `EPSG:4326`), then `image_name geo_x geo_y [geo_z]`, with x as longitude in the documentation's example | https://docs.opendronemap.org/geo/ |
| ODM runs from Docker: `docker pull opendronemap/odm`, photos in a folder named `images` inside the project folder, `docker run -ti --rm -v PATH:/datasets opendronemap/odm --project-path /datasets PROJECT`, orthomosaic at `odm_orthophoto/odm_orthophoto.tif` | ODM repository README: https://github.com/OpenDroneMap/ODM |
| Memory needed: 4 GB for 40 photos, 16 GB for 250 (RAM or RAM plus swap). Minimum 20 GB of disk | https://docs.opendronemap.org/installation/ |
| WebODM starts with `./webodm.sh start` and listens on port 8000 by default | `webodm.sh` and `.env` in the WebODM repository |
| The NASA Systems Engineering Handbook page exists at the cited address | https://www.nasa.gov/reference/systems-engineering-handbook/ (page opened. The flight readiness review text itself was not re-read here) |

## Corrected

| What changed | Old | New | Source |
| --- | --- | --- | --- |
| How a 107.9 report is filed (Lesson 2) | "filed through FAA DroneZone" | Electronically starting from faa.gov/uas, or by phone to the FAA Regional Operations Center or the responsible Flight Standards office | AC 107-2A paragraph 4.4.1. DroneZone is not named there, and the DroneZone site could not be opened |
| 107.9 property wording (Lesson 2) | "costs more than $500 to repair or replace" | no report if the repair cost or the market value is $500 or less | 14 CFR 107.9(b) |
| NTSB duty (Lesson 2) | not mentioned | one sentence added | AIM 11-8-4 |
| Grid altitude below the survey height (Lesson 1, tutor prompt 1) | "ask the FAA through DroneZone, well ahead" | file a further coordination request through the LAANC app, at least 72 hours and up to 90 days ahead. DroneZone is for airports without LAANC and has historically taken up to eight weeks | FAA Part 107 Airspace Authorizations page |
| Federal land row (Lesson 1) | "have their own aircraft rules" | the AIM 7-5-6 and 50 CFR part 27 rules, stated | Those sources |
| Stitching tool and install steps (Lesson 3, module README, tutor prompt 3, field report template, pipeline diagram) | WebODM, installed by cloning its repository, per docs.opendronemap.org | ODM run from Docker, with the exact folder layout and command. The OpenDroneMap installation page no longer gives WebODM steps. It points to paid installers or the ODM repository. WebODM's README says it is now a separate project that processes with a different engine, not ODM. WebODM is kept as an option, marked as unchecked | https://docs.opendronemap.org/installation/, ODM README, WebODM README |
| WebODM repository address | github.com/OpenDroneMap/WebODM | github.com/WebODM/WebODM | The old raw-file address serves the new repository's files |

## Still unverified

### Research sources for the mission (MISSION.md, Lesson 1 step 8, Lesson 4). Search summaries only

| Claim in the module | Why | What the lesson does about it |
| --- | --- | --- |
| Everything under "What the research showed" in MISSION.md: the Charles River Watershed Association's water chestnut work and its iNaturalist project, the Army Corps draft master plan listing Phragmites, Evans and others (2024), Brooks and others (2021), the NEIWPCC article on winter Phragmites mapping, and the University of Vermont water chestnut mapping | None of these pages could be opened from the course build environment. Each line in MISSION.md comes from a search summary of the page, not the full text | Lesson 1 step 8 has you open and read each source yourself and log it in `build-record/mission/sources.md`. The field report cites only sources marked as read. Where a page and MISSION.md differ, the page wins |
| The routes in "Who gets the data": the association's iNaturalist project and fieldwork staff email, and the Massachusetts aquatic plant sighting report asking for 2 to 3 photos with the waterbody, town and location | Same. No address or form was opened | Lesson 4 and Build Session B have you find the address and the form on the organization's own pages before sending |
| How Phragmites looks from above in late winter (tan standing stems against flattened marsh) and that short young stands may be missed | From the NEIWPCC search summary, about a different river | The Lesson 3 ground check tests it at your site, and the report gives the result |
| That length x width is a fair measure of a stand's area | A choice made for this course, not from a source. It overstates ragged stands | The report's Limits section says so, and the rehearsal checks the method on the 2 m x 2 m tarp |

### Wildlife papers (Lesson 1). Abstract-level summaries only

| Claim in the module | Why | What the lesson does about it |
| --- | --- | --- |
| Hodgson and Koh (2016) recommend a precautionary approach, following aviation rules, ethics approval where appropriate, launch and recovery away from animals, stopping if flights are disruptive, and full reporting. The list comes from press summaries, not the paper (https://doi.org/10.1016/j.cub.2016.04.001) | doi.org and the journal could not be opened | The lesson says the summary is abstract-level. No number in MR-3 or MR-10 comes from the paper. You apply the MR-10 limits yourself and may only make them stricter |
| Mulero-Pázmány and others (2017): target-oriented flight patterns, larger aircraft and fuel engines drew the strongest reactions, and birds reacted more than other groups. Abstract only. Whether the paper gives a distance that agrees with the 200 m in MR-10 is unchecked. The abstract is also reported to say animals outside the breeding period and in large groups were more likely to react (https://doi.org/10.1371/journal.pone.0178448) | Journal and PubMed Central could not be opened | Same. The 200 m is a conservative starting value, and the stop rule ends the flight if any animal reacts |
| No published nest distance that is safe for every large bird at this site was found | An absence of a search result, not a finding | MR-10 as written, the walk along the edge before each flight, and the stop rule |

### Massachusetts and other land rules (Lesson 1)

| Claim | Why | What the lesson does about it |
| --- | --- | --- |
| 302 CMR 12.00 governs conduct on DCR property, and drone use there needs a special use permit | mass.gov could not be opened. Secondary sites disagree | The row is marked not verified, and MISSION.md says to avoid launching from DCR land without a permit. The owner's written permission must name the rule that applies. No written statement, no flight planning |
| 321 CMR 3.01 holds the rules for wildlife management areas | Same | Same |
| Town conservation land, and land owned by conservation groups and sanctuaries, have their own rules | Varies by owner | Same |
| National Park Service's own drone policy wording | nps.gov could not be opened | Federal land is treated as closed without written authorization |
| Massachusetts privacy or trespass law as it applies to drones | Not looked up | MR-11 requires written permission from the owner of the launch spot. The law on flying over other people's land was not looked up. Keep the flight lines over the marsh and the river, away from houses and yards |

### Other

| Claim | Why | What the lesson does about it |
| --- | --- | --- |
| Whether the FAA's online 107.9 report form sits inside FAADroneZone | Login-only site, could not be opened | Lesson 2 gives the phone and Flight Standards routes from AC 107-2A as well |
| Cold raises a lithium polymer pack's internal resistance, so voltage sags further under load. Practical rules (keep packs warm, hover 30 to 60 seconds and watch voltage, expect less flight time, do not charge a cold pack) | Vendor pages could not be opened | The rules are conservative, and the hover check measures the sag on your own pack before the aircraft leaves |
| The go or no-go sheet's pack limits (16.6 V or more, cells within 0.05 V) | The author's starting values, not from a source | Read your own pack's voltages with the cell checker and compare with your Module 5 records |
| Whether WebODM reads `geo.txt` uploaded with the photos | Its documentation site could not be opened | Lesson 3 uses ODM, whose `geo.txt` handling was read. The landmark offset check in step 4 catches a misplaced map with either tool |
| How long a stitch of about 200 twelve-megapixel photos takes on a laptop | Not measured | Lesson 3 has you carry on with marking single photos while it runs. Run the synthetic or rehearsal set once before the session |
| Whether the logger or picamera2 writes a time into each photo's EXIF, and in which time zone | Not confirmed in Module 2's code here | `geotag.py` matches each photo to its position by the `filename` column of the log, not by a time stored in the photo, so the pipeline does not depend on it |
| QGIS: copy coordinate from the right-click menu, and the measure tool. Menu names vary by version | docs.qgis.org could not be opened | Lesson 3 tells you to check which order the copied coordinate uses |
| `exiftool -gps:all= -overwrite_original FILE` removes GPS tags, and `exiftool -gps:all FILE` lists them. Video files carry location in other tags | exiftool.org could not be opened | Lesson 4 runs the listing command after cleaning, and the publication checklist requires that it prints nothing |
| The GitHub page on removing sensitive data from history | docs.github.com could not be opened | The publication checklist is done before the first public push, so history rewriting is not relied on |
| `geotag.py` writes GPS tags that Pillow reads back correctly (tested). Whether ODM and QGIS read them the same way was not tested | Needs the tools | Lesson 3 step 2 has you open one tagged photo and confirm the position, and step 4 measures the map offset |
| Pre-registration in ecology, as described by SORTEE | sortee.org could not be opened | Industry note only |
| Statements about what field teams, flight test organizations and mapping teams "usually" do | General descriptions with no single source | None needed |
