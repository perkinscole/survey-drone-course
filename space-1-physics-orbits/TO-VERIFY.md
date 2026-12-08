# Space 1: what was checked and what was not

Written on 2026-12-08. The authoring network could open www.nasa.gov, ntrs.nasa.gov, standards.nasa.gov, www.faa.gov and pypi.org. It could not open celestrak.org, science.nasa.gov, nssdc.gsfc.nasa.gov, llis.nasa.gov, gps.gov or any shop. Anything that depended on a blocked site is in the second list, with the lesson step that covers it.

**Nothing in this module is hazardous, and no open item below bears on safety or law.** The only money items are the parts prices, which are all estimates.

## Confirmed at the source, 2026-12-08

| Claim | Where it is used | Source, opened 2026-12-08 |
| --- | --- | --- |
| The FAA lists the "AMT Handbook, General" on its aviation handbooks page, and the file is FAA-H-8083-30B, dated 2023. The task brief named FAA-H-8083-30: the current edition carries the suffix B | README, Lessons 1 and 2 | https://www.faa.gov/regulations_policies/handbooks_manuals/aviation and https://www.faa.gov/regulations_policies/handbooks_manuals/aviation/amtg_handbook.pdf |
| That handbook's Chapter 5 is titled "Physics for Aviation". Its contents list includes Mass and Weight, Energy (Potential, Kinetic), Force, Work, Power and Torque, Simple Machines, Stress, Motion (Uniform Motion, Speed and Velocity, Acceleration, Newton's Law of Motion with First, Second and Third Law, Circular Motion), Heat, Pressure, Gas Laws, Fluid Mechanics (including Bernoulli's Principle), Sound, The Atmosphere and Aircraft Theory of Flight | README | Same PDF, table of contents. Only the contents pages were read, not the chapter text |
| The FAA's ACS page lists "Aviation Mechanic General, Airframe, and Powerplant (FAA-S-ACS-1)". The document is dated November 1, 2021. Its General section has "Subject J. Physics for Aviation" with knowledge elements AM.I.J.K1 "Matter and energy", K2 "Work, power, force, and motion", K6 "Newton's Law of Motion", risk element R4 "Use of related units of measure", and skill S8 "Calculate horsepower", among others | README | https://www.faa.gov/training_testing/testing/acs and https://www.faa.gov/training_testing/testing/acs/Aviation_Mechanic_Certification_Standards.pdf |
| The Space Station "orbits at an altitude of between 370-460 km (200-250 nmi)" and its inclination is 51.6 degrees | Lesson 3, tutor 3, quiz | https://www.nasa.gov/reference/international-space-station/ |
| The Station travels at "five miles per second, orbiting Earth about every 90 minutes", and "in 24 hours, the space station makes 16 orbits of Earth" | Lesson 3 | https://www.nasa.gov/international-space-station/space-station-facts-and-figures/ |
| GPS: "at least 24 US government satellites distributed in six orbital planes inclined 55 degrees from the equator in a Medium Earth Orbit (MEO) at about 20,200 kilometers (12,550 miles) and circling the Earth every 12 hours" | Lesson 3 | https://www.nasa.gov/directorates/somd/space-communications-navigation-program/gps/ |
| An orbiting object "is always falling toward the planet". "At an altitude of 150 miles (242 kilometers) above Earth, orbital velocity is about 17,000 miles per hour". Geostationary satellites "orbit about 23,000 miles (37,015 km) above the equator". Satellites bound for that orbit first enter an elliptical orbit and fire at apogee to make it round | Lessons 3 and 4 | https://www.nasa.gov/learning-resources/for-kids-and-students/what-is-an-orbit/ |
| "To get to Mars takes seven to ten months" | Lesson 4 | https://www.nasa.gov/directorates/smd/how-long-does-it-take-to-get-to-the-moon-mars-jupiter-we-asked-a-nasa-expert-episode-51/ |
| NASA's Mars Surveyor Program planned "to send spacecraft to Mars every 26 months" | Lesson 4 | https://ntrs.nasa.gov/citations/20000061966 (the record's summary text) |
| Spot the Station is "an official NASA app". Its sighting list gives Time ("when the sighting opportunity will begin"), Above the Horizon, Maximum Height, Appears and Disappears. Sightings "occur within a few hours before or after sunrise or sunset" | Build Session B | https://www.nasa.gov/spot-the-station/ |
| NASA-STD-7009, "Standard for Models and Simulations", is listed as version B with Change 1 and status active | Build Session A | https://standards.nasa.gov/standard/NASA/NASA-STD-7009 (title and status only. The standard's text was not read) |
| The `sgp4` package installs from PyPI. Version 2.27 was installed and run | Build Session B, code | https://pypi.org/project/sgp4/ |

## Confirmed by computation, 2026-12-08

These are not looked-up facts. They were produced by this module's code, and a test holds each one.

| Result | Check |
| --- | --- |
| Every worked number in the six sessions | `python3 -m pytest -q`: 151 passed, 12 skipped. 153 passed with `sgp4` installed |
| NASA's "17,000 miles per hour at 242 km" agrees with v = sqrt(mu / r) to within 3% (the formula gives about 17,360) | `tests/test_orbits.py` |
| 20,200 km gives a period of 11.98 hours, half a sidereal day | `tests/test_orbits.py` |
| A period of one sidereal day needs 35,786 km. NASA's rounded 37,015 km would take 25.0 hours | `tests/test_orbits.py` |
| A Hohmann transfer between the Earth's and Mars's orbits takes 259 days, inside NASA's seven to ten months, and the line-up repeats every 780 days, which is 25.6 months | `tests/test_orbits.py` |
| The constants agree with each other: the Sun's mu and the astronomical unit give a 365.26 day year, Mars's distance gives a 687 day year, the Earth's mu and radius give 9.80 m/s^2 | `tests/test_constants.py` |
| The pass predictor's azimuth and elevation agree with Skyfield 1.55 to better than 0.02 degrees, and its rise, peak and set times to within 1 second, for the sample element set over three days | Run once in a scratch environment. The expected values are in `tests/test_passes.py` |
| The sample element set's two checksums verify | `tests/test_tle.py` |

## Still unverified

| Claim | Why it is open | What covers it |
| --- | --- | --- |
| **Every price in parts.md** | Money. No seller's page was opened. The figures are round guesses for ordinary household items, not quotes or search results | parts.md says so on every row and tells you to read the shelf price. Total exposure is about $34 |
| The CelesTrak address for the Station's current element set, `https://celestrak.org/NORAD/elements/gp.php?CATNR=25544&FORMAT=TLE` | celestrak.org was blocked. The address form is from memory of CelesTrak's documentation | Lesson 3 Step 4 gives a fallback: search for CelesTrak's current address. The tool rejects anything that is not a valid element set |
| The two line element set column layout and checksum rule | Read as a search summary only (CelesTrak's format page was blocked). The layout in `orbitlab/tle.py` is the standard one, and the sample set parses and passes both checksums under it | Lesson 3 Step 3 has you decode the sample by hand and compare. `tests/test_tle.py` checks that every column is either in a named field or blank |
| How a plus sign counts in the checksum | The search summary showed sources that disagree: CelesTrak's own FAQ counts a plus sign as 0, one other description counts it as 2. This code follows CelesTrak (0). The sample set has no plus sign, so the tests do not settle it | If `read_tle.py` rejects a fresh set for its checksum and the set contains a "+", this is why. Note it here and count "+" as the source you downloaded from says |
| Who publishes element sets: "the US military's satellite tracking data is published this way, and the CelesTrak site redistributes it" | General knowledge, not read at a source today | Lesson 3, one sentence of background. Nothing depends on it |
| The Mars Climate Orbiter finding: impulse data supplied in pound-force seconds where newton seconds were expected, named as root cause in the Phase I report of 10 November 1999 | Read as a search summary only. The report is on llis.nasa.gov, which was blocked | Lesson 2 and Build Session B industry notes. Open the report and read the root cause paragraph before you repeat the story to anyone |
| The Guide to the Expression of Uncertainty in Measurement (JCGM 100) | Named from memory. Not opened | Lesson 1 industry note names it and quotes nothing |
| What NASA-STD-7009 actually requires | Only its title and status were read | Build Session A says so and describes general practice, not the standard's text |
| The constants: G, the Earth's and Sun's mu, the Earth's equatorial radius, the astronomical unit, Mars's mean distance (1.523679 AU), the sidereal day, the Moon's mean distance (384,400 km), its sidereal period (27.32 days) and its mass ratio (0.0123) | Standard published values written from memory. NASA's planetary fact sheets were blocked | Cross-checked against each other in `tests/test_constants.py`. The Moon's period computed from its distance comes out within 0.2% of the published value |
| "Low Earth orbit is the region up to about 2,000 km" | Textbook convention, not read at a source today | Lesson 3. A definition, not a result |
| The 1980 international gravity formula used for "about 9.80 m/s^2 in Massachusetts" | Coefficients from memory. It gives the standard 9.780 at the equator and 9.832 at the poles | `tests/test_kinematics.py`. Your own measurement is not accurate enough to tell 9.80 from 9.81 |
| The Sun position formula in `orbitlab/passes.py`, described as the Astronomical Almanac's low precision formula | Coefficients from memory. It gives the right declination at the 2026 solstices and the March 2026 equinox (assumed to fall near 14:46 UTC on 20 March) | Build Session B's observation. The fade time is stated as good to roughly 10 seconds |
| Whether the Station is in sunlight, and the fade time | Computed with a cylinder for the Earth's shadow and not cross-checked against a second library | code/README.md says so. Build Session B has you time a fade if your pass has one |
| "A tennis ball keeps very roughly half its energy on a hard floor" and its mass of about 58 g | From memory of the sport's ball rules. Not read today | Lesson 2 has you weigh your ball and measure your bounce. The 0.55 m figure is labeled an example |
| A coffee filter's mass of 1.5 g and Cd times A of 0.031 m^2, and a tennis ball's Cd times A of 0.0018 m^2 | Plausible example values, not measurements | Lesson 2 has you weigh the filters and fit the drag from your own drop. Lessons label them as examples |
| "ve = 3,000 m/s is a round figure in the range of chemical rocket engines", and 4,400 m/s as "a better engine" | Textbook range from memory. NASA's rocket pages on grc.nasa.gov were blocked | Lesson 4 labels both as round figures, not quoted engines. Space 2 has you compute a real exhaust velocity from a motor's published data |
| "A fist held at arm's length covers about 10 degrees" | A common rule of thumb, not read at a source | Build Session B uses it only to judge height to the nearest fist |
| "Visible passes come in runs of a week or two with gaps between" | General knowledge of how the Station's orbit drifts against the day and night line. Not read at a source | Build Session B gives a substitute if no visible pass comes |
| What height above the horizon Spot the Station uses for its "Time" | The app was not installed or run. NASA's page says only that Time is when the sighting opportunity begins | Build Session B tells you to read the app's own explanation before judging a gap between its start time and yours |
| Massachusetts clock offsets: UTC-5 in winter, UTC-4 in summer time | General knowledge. Rules on summer time can change | Build Session B: read the UTC offset from your phone's clock settings on the day and pass it as `--tz` |
| 1 horsepower = 746 W, and 1 pound-force second = 4.45 N s | Standard conversion factors from memory | Lesson 2. Check either in the FAA handbook's Chapter 5 or any unit table |
| Any videos the course site attaches to these lessons | Not chosen or checked by this module's author | The site's own video list |

## Needs changing elsewhere

This module's author edited nothing outside `space-1-physics-orbits/`. See the hand-back report for what the root files need.
