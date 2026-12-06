# To verify: Module 6

When this module was written, the authoring environment could run web searches but could **not open any web page** (FAA, eCFR, journals, mass.gov, OpenDroneMap, ArduPilot, QGIS and vendor sites were all blocked). Everything below is known only from search result summaries or from the author's memory. Nothing in this list has been checked against its source page. Check each before relying on it, and fix the lesson if the source says otherwise.

## Published guidance on wildlife disturbance and beaver surveys (Lesson 1)

| Claim in the module | Where to check |
| --- | --- |
| Hodgson and Koh (2016) recommend: a precautionary approach where evidence is missing, following aviation rules, ethics approval where appropriate, launch and recovery away from animals, stopping if flights are disruptive, and full reporting of methods. The lesson's list comes from press summaries, not the paper. The exact numbered recommendations were not read | https://doi.org/10.1016/j.cub.2016.04.001 |
| Mulero-Pázmány and others (2017): target-oriented flight patterns, larger aircraft and fuel engines drew the strongest reactions, and birds reacted more than other groups. From the abstract only. The paper's own operator recommendations (any heights, takeoff distances, flight patterns) were **not read**. In particular, whether the paper gives a takeoff distance that agrees with the 100 m in MR-10 is unchecked | https://doi.org/10.1371/journal.pone.0178448 or https://pmc.ncbi.nlm.nih.gov/articles/PMC5479521 |
| The same abstract is reported to say animals outside the breeding period and in large groups were more likely to react. The module does not rely on this, but it bears on a winter survey. Read it with the biologist | Same paper |
| Puttock and others (2015) flew a lawnmower pattern at about 25 m average height for 1 cm imagery of a Eurasian beaver site and could identify dams and ponds. From a search summary of the abstract and manuscript | https://doi.org/10.1139/juvs-2015-0005 |
| A 2025 study in Bulgaria found drone transects reliable for beaver presence but with lower detection than ground transects. From a search summary. Flight height and whether lodges were detected are unknown | https://www.mdpi.com/2673-7159/5/4/74 |
| No published height or distance that is safe for beavers specifically was found. That is an absence of a search result, not a finding | Ask the biologist. Search for agency guidance (state wildlife agency, U.S. Fish and Wildlife Service) on drones near beaver wetlands and near nesting herons, ospreys and eagles, which commonly use such wetlands |
| Whether any wildlife research permit, agency authorization or animal care review applies to a photo survey of lodges and dams. The module says the biologist or agency decides and invents no requirement | The biologist contact, MassWildlife, and the partner organization's own review process |

## FAA rules (Lessons 1 and 2, Build Session A)

| Claim | Where to check |
| --- | --- |
| 14 CFR 107.9 is titled "Safety event reporting" and requires a report to the FAA no later than 10 calendar days after an operation involving serious injury to any person or any loss of consciousness, or damage to property other than the small unmanned aircraft unless the cost of repair or the fair market value in a total loss is $500 or less. Wording from search summaries of mirrors of the rule | https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-107/subpart-A/section-107.9 |
| Reports are filed through FAA DroneZone, and the URL given for it | https://www.faa.gov/uas and the DroneZone site |
| NTSB notification under 49 CFR part 830 is a separate duty from 107.9. The lessons do not teach it. Decide whether the FAA study plan covers it | https://www.ecfr.gov/current/title-49/subtitle-B/chapter-VIII/part-830 |
| LAANC gives near real-time authorization in controlled airspace up to the altitude shown on the UAS Facility Map grid, through FAA-approved service suppliers. Requests above the grid altitude need further coordination through DroneZone and long lead times | https://www.faa.gov/uas/getting_started/laanc and https://www.faa.gov/uas/commercial_operators/part_107_airspace_authorizations |
| FAA Advisory Circular 120-51E, Crew Resource Management Training, is the current version | https://www.faa.gov/regulations_policies/advisory_circulars/index.cfm/go/document.information/documentid/22879 |
| Under Part 107 a visual observer is optional. This module requires an observer for the survey flight as a protocol rule, for wildlife. Confirm the Part 107 wording on visual observers and on operations over people before the brief | 14 CFR 107.33, 107.39 |

## Massachusetts and other land rules (Lesson 1)

| Claim | Where to check |
| --- | --- |
| 302 CMR 12.00 governs conduct on DCR property, and drone use there needs a special use permit. Secondary drone-law sites say this, disagree with each other on details, and one says the regulation does not name drones at all. DCR was reported to be redrafting the regulation in 2026 | https://www.mass.gov/regulations/302-CMR-12-parks-and-recreation and DCR directly |
| 321 CMR 3.01 holds the rules for wildlife management areas. What it says about uncrewed aircraft was not found | https://www.mass.gov/info-details/wildlife-management-area-regulations and MassWildlife directly |
| Town conservation land, land trusts and sanctuaries set their own rules | The town conservation commission or the trust |
| Federal land units (national wildlife refuges, national parks, national forests) have their own aircraft rules. Stated generally from memory, with no rule cited | The unit's manager |
| Nothing was looked up on Massachusetts privacy or trespass law as it applies to drones | A current Massachusetts source |

## Batteries in the cold (Lesson 2)

| Claim | Where to check |
| --- | --- |
| Cold raises a lithium polymer pack's internal resistance, so voltage sags further under load and capacity delivered is lower. From vendor articles seen only as search summaries | https://www.dji.com/media-center/announcements/safety-tips-for-flying-in-cold-weather and https://hobbyking.com/blog/LiPoBatteryLowTemperaturePerformanceAnalysis |
| The lesson's practical rules (keep packs warm in an insulated cooler, hover 30 to 60 seconds and watch voltage, expect less flight time, do not charge a cold pack) follow those summaries. The vendor figures (warm to about 25 degrees C, effects starting below about 15 degrees C, capacity loss of tens of percent) are **not** quoted in the lesson because they were not read at source and DJI's refer to its own smart batteries | Same pages, and your battery maker's datasheet |
| The go or no-go sheet's pack limits (16.6 V or more, cells within 0.05 V) are the author's starting values, not from a source | Your Module 5 build record and battery datasheet |

## Software (Lessons 1, 3 and 4)

| Claim | Where to check |
| --- | --- |
| `sim_vehicle.py -l LAT,LON,ALT,HEADING` starts SITL at a custom location | https://ardupilot.org/dev/docs/using-sitl-for-ardupilot-testing.html and `sim_vehicle.py --help` |
| The Module 4 commands quoted in Lesson 1 (`survey_grid.py` options, `sitl_helpers.position_logger`, `sitl_helpers.fly_mission`, ports 5762 and 5763) were copied from those scripts' docstrings on the day of writing. Module 4 was still being written | `module-4-flight-control-autonomy/code/` |
| The logger column names used here (`time_utc`, `lat`, `lon`, `alt_m`, `filename`, and optional `alt_msl_m`, `fix_type`, `hdop`, `pos_age_s`) were read from Module 2's `csvlog.py` on the day of writing. Module 2 was still being written. Whether the logger or picamera2 writes a time into each photo's EXIF, and in which time zone, was not confirmed. The camera clock check depends on it | `module-2-sensing-payloads/code/payload_logger/` |
| WebODM installs with Git and Docker: clone the repository, run `./webodm.sh start`, open http://localhost:8000 | https://docs.opendronemap.org/installation/ |
| OpenDroneMap reads `geo.txt` from the project folder: first line the coordinate system (for example `EPSG:4326`), then `image_name geo_x geo_y [geo_z]` with x as longitude. Whether WebODM accepts `geo.txt` uploaded with the images in the same way was not confirmed | https://docs.opendronemap.org/geo/ and https://docs.webodm.net/references/geo-file-format |
| How long a stitch of about 200 twelve-megapixel photos takes on a laptop, and how much memory it needs, is unknown. The lesson only says "a long time" | Run it once before Lesson 3 |
| QGIS offers a copy of the coordinate under the pointer from the map's right-click menu, and has a measure tool. Menu names vary by version | https://docs.qgis.org/ |
| `exiftool -gps:all= -overwrite_original FILE` removes GPS tags, and `exiftool -gps:all FILE` lists them. From memory. Video files carry location in other tags, which this does not remove | https://exiftool.org |
| The GitHub page on removing sensitive data from history, and its URL | https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository |
| `geotag.py` writes GPS tags that Pillow reads back correctly (tested). Whether WebODM and QGIS read them the same way was not tested | Open one tagged photo in each |

## Industry notes

| Claim | Where to check |
| --- | --- |
| The NASA Systems Engineering Handbook describes readiness reviews including the flight readiness review. From memory. The URL was not checked | https://www.nasa.gov/reference/systems-engineering-handbook/ |
| Pre-registration in ecology, as described by SORTEE. From a search summary | https://sortee.org/blog/2017/10/26/2017_ee_preregister_research/ |
| Statements about what field teams, flight test organizations and mapping teams "usually" do are general descriptions with no single source | No one source |
