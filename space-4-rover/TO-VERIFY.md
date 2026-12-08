# Space 4: facts to verify

Written 2026-12-08. Each fact in this module is in one of two lists. **Confirmed** means the page or source file itself was opened that day and the statement was read in it. **Still unverified** means it was not, with the reason and the lesson step that covers it.

**No rover was built and no Raspberry Pi was connected while this module was written.** The simulator, the sequence format, the executive, fault protection, telemetry and the link were run and tested on a laptop. Every step that touches real hardware comes from reading product pages and library source code, not from doing it.

Hosts that could not be reached from the authoring network: science.nasa.gov, mars.nasa.gov, www.jpl.nasa.gov, learn.adafruit.com and Adafruit's datasheet file host. Anything that lives only there is in the second list.

## Confirmed

All read on 2026-12-08.

| Claim | Where it is used | Source opened |
| --- | --- | --- |
| Radio travels at the speed of light. Mars is about 35 million miles away at its closest and about 250 million miles at its farthest. One-way delay of about 4 to 24 minutes | README, Lessons 1 and 3, quiz bridge | [NASA Goddard: Space Communications: 7 Things You Need to Know](https://www.nasa.gov/centers-and-facilities/goddard/space-communications-7-things-you-need-to-know/) |
| One-way delay stated as 4 to 22 minutes. All six wheels drive and the four corner wheels steer. Plans are built for a whole sol and tested on a simulated rover. The quoted lines from Vandi Verma and Rob Manning. Mars time and the sol about 40 minutes longer. Opportunity at Purgatory: 50 m of progress in a 90 m commanded drive. Visual odometry, a second computer on Perseverance for it, thinking while driving. MER designed so a drive fault did not stop other activity, Curiosity able to err toward stopping | README, Lessons 1 to 4, Build Session B | [NASA JPL podcast transcript: How to Drive a Mars Rover](https://www.nasa.gov/podcasts/on-a-mission/how-to-drive-a-mars-rover-s4e8/) |
| MER rocker-bogie: passive, keeps six wheels in contact, designed for 20 cm obstacles and stability at 45 degrees of tilt | Lesson 1, Build Session B | [Harrington and Voorhees, NASA NTRS 20040084284](https://ntrs.nasa.gov/citations/20040084284), full paper |
| Perseverance wheels 52.6 cm against Curiosity's 50.8 cm, skins almost 1 mm thicker, 48 treads against 24 chevrons, tested in the Mars Yard | README, Lesson 1 | [NASA: Perseverance Mars Rover Gets Its Wheels and Air Brakes](https://www.nasa.gov/solar-system/nasas-perseverance-mars-rover-gets-its-wheels-and-air-brakes/) |
| Curiosity about 20 m per hour with its automatic navigation. Perseverance forecast in 2021 at up to 120 m per hour | README, Lesson 1, Build Session B | [NASA: NASA's Self-Driving Perseverance Mars Rover "Takes the Wheel"](https://www.nasa.gov/solar-system/nasas-self-driving-perseverance-mars-rover-takes-the-wheel) |
| Curiosity's wheel holes found in late 2013, a 100.3 m drive on sol 547, reverse driving to protect wheels | Lesson 1 | [NASA: Curiosity Adds Reverse Driving for Wheel Protection](https://www.nasa.gov/missions/mars-science-laboratory/curiosity-rover/curiosity-adds-reverse-driving-for-wheel-protection/) |
| Causes of Curiosity's wheel damage, and traction control as the software response | Lesson 1 | [NASA JPL podcast transcript: A Ton of Curiosity](https://www.nasa.gov/podcasts/on-a-mission/a-ton-of-curiosity-s4e5/), [Maimone and others, NASA NTRS 20210007638](https://ntrs.nasa.gov/citations/20210007638) (abstract only) |
| The Mars 2020 generator gives about 110 W | README, Lesson 1 | [NASA: Fueling of NASA's Mars 2020 Rover Power System Begins](https://www.nasa.gov/missions/mars-2020-perseverance/perseverance-rover/fueling-of-nasas-mars-2020-rover-power-system-begins/) |
| Curiosity's daily power budget, relay through an orbiter, doing tasks at once, sleeping early | Lesson 3 | [NASA: Marking 13 Years on Mars, NASA's Curiosity Picks Up New Skills](https://www.nasa.gov/missions/mars-science-laboratory/curiosity-rover/marking-13-years-on-mars-nasas-curiosity-picks-up-new-skills/) |
| Curiosity's fault protection engine: over 1000 monitors, 39 responses | README, Lesson 4 | [Benowitz, NASA NTRS 20160005621](https://ntrs.nasa.gov/citations/20160005621) (abstract) |
| Curiosity's safing: a power-safe, thermally safe configuration that enables communication | README, Lesson 4 | [Neilson and Manning, NASA NTRS 20150007989](https://ntrs.nasa.gov/citations/20150007989) (abstract) |
| F Prime: a flight-proven C++ framework for small missions, tutorials from HelloWorld to deploying on hardware | README, Lesson 4 | [nasa/fprime](https://github.com/nasa/fprime), README and documentation index |
| F Prime flew on Ingenuity, was open-sourced in 2017 | README, Lesson 4 | [NASA: Meet the Open-Source Software Powering NASA's Ingenuity Mars Helicopter](https://www.nasa.gov/solar-system/meet-the-open-source-software-powering-nasas-ingenuity-mars-helicopter/) |
| JPL Open Source Rover: about $1,600, ten motors, about 1.6 m/s, rocker-bogie, Raspberry Pi. Parts list total $1,421.18 before shipping | README, Build Session B | [nasa-jpl/open-source-rover](https://github.com/nasa-jpl/open-source-rover), README and parts list |
| 14 CFR 65.71, 65.77 (18 or 30 months of practical experience) and 65.79 (oral and practical tests on the Airman Certification Standards) | README | [eCFR, Title 14 Part 65 Subpart D](https://www.ecfr.gov/current/title-14/chapter-I/subchapter-D/part-65/subpart-D), read through the eCFR API, text dated 2026-11-01 |
| NASA-STD-8739.4 exists with the title "Workmanship Standard for Crimping, Interconnecting Cables, Harnesses, and Wiring" | README | [NASA Technical Standards System](https://standards.nasa.gov/standard/NASA/NASA-STD-87394), listing page only. The standard itself was not read |
| Every Adafruit price marked "read" in [parts.md](parts.md), and the product facts quoted in the lessons: TT motor 3 to 6 V and its speed and torque figures, DRV8833 voltage and current limits, photo interrupter 5 V supply and open collector output with its wire colors, ultrasonic sensor 3 V operation and range, power bank 5 V at up to 2.1 A, STEMMA QT boards | parts.md, Lessons 1 to 3 | The Adafruit product page for each ID, linked in parts.md |
| Raspberry Pi header pin numbers for each GPIO used. `DistanceSensor` needs no voltage divider with a 3.3 V sensor. `Motor`, `DigitalInputDevice` behavior | Lessons 1 and 2, `code/roverlab/hardware.py` | [gpiozero source](https://github.com/gpiozero/gpiozero) |
| INA219 library properties `bus_voltage` and `current` | Lesson 3, `hardware.py` | [Adafruit_CircuitPython_INA219 source](https://github.com/adafruit/Adafruit_CircuitPython_INA219) |

## Still unverified

Read each row before the lesson it names. **S** marks a safety item, **M** a money item.

| Item | Why it is unverified | What you do about it, and where |
| --- | --- | --- |
| **S** DRV8833 board pin names (AIN1, AIN2, BIN1, BIN2, AOUT, BOUT, VM, GND, SLP) and what the SLP pin does when left alone | The pinout guide is on learn.adafruit.com, which was blocked. The names come from the product page photos and text only | Lesson 1 build step 2 has you read the names printed on your own board before wiring, and step 7 covers a motor that does nothing. First power-up is with the wheels off the ground |
| **S** The motor pack's real voltage and the motors' real stall current | The "about 5.6 V" figure is four fresh NiMH cells at about 1.4 V each, a typical value, not a measurement. Stall current was read on the product page, not measured | If you own a multimeter, measure the pack before Lesson 1. Use NiMH cells as parts.md says: the fault limits in the code are set for them |
| **S** The power bank's behavior when the Pi and nothing else is the load, and its flicker when charging starts | Read on the product page only | Do not charge the bank while the rover is in use. If the Pi restarts by itself in a session, the bank is the first suspect |
| **S** NiMH charging | No charger was chosen or tested | README preparation step 5. Use a store-bought NiMH charger and follow its instructions |
| **M** Prices marked "estimate" in parts.md: NiMH cells and charger, microSD card, deck and fixings, solder, a USB power meter | No single seller's page was read for them | Check the price at checkout. The total could move by about $15 either way |
| **M** Raspberry Pi Zero 2 W with header was out of stock at Adafruit on 2026-12-08 | Stock changes daily | parts.md lists the substitutes. Check stock before ordering anything else, since the deck layout depends on the board |
| **M** Adafruit prices read on 2026-12-08 | Prices change | Recheck the total on the day you order |
| Raspberry Pi setup commands: enabling I2C with `raspi-config`, the `apt` packages, the virtual environment, the two `pip` installs | Never run on a Pi | README preparation step. If a command fails, the Raspberry Pi documentation is the authority. Note the fix here |
| `code/roverlab/hardware.py`, `tools/checkout.py`, `tools/rover_main.py` on a real Pi, and the GPIO and I2C libraries behaving as their source reads | Written from library source, never run on hardware | Lessons 1 and 2 check one device at a time with `checkout.py` before the executive uses it. Where the rover disagrees with the code, the rover is right |
| The encoder disc's slot count (the code assumes 20) | Not stated on the product page in a form that could be read | Lesson 2 build steps 1, 4 and 5: count the slots, then count ticks for one hand turn of the wheel and put your number in `rover_config.json` |
| INA219 terminal names (Vin+ and Vin-) and that `current` is in milliamps | Terminal names from the product page, units from library source. Not run | Lesson 3 Step 2: compare the reading with a multimeter or the USB meter once |
| `MeshtasticChannel` in `code/roverlab/link.py`, and whether a 180 byte frame fits in one Meshtastic packet | Never run against a radio. The payload limit was not read at a source | Lesson 3 Step 1: try `--status` first. If it fails, use the TCP link. If frames are too large, lower `MAX_FRAME` in `link.py` and note the value here |
| Data rates of real Mars links (direct to Earth of roughly 500 bit/s to 32 kbit/s, relay through an orbiter up to about 2 Mbit/s, 100 to 250 megabits per relay pass) | Read as a search summary only. The NASA pages are on hosts that were blocked | Not stated in any lesson for that reason. If you want them, read NASA's Mars rover communications pages yourself |
| A Perseverance top speed of 152 m per hour, a 45 degree tilt limit for Perseverance, and a "3 to 22 minutes" delay figure | Read as a search summary only | Not used. The lessons use the 120 m per hour and 4 to 24 minute figures that were read at a NASA page |
| How NASA describes safe mode on missions in general | JPL news pages were blocked. Read as a search summary only | Lesson 4 uses only the two NTRS abstracts and the podcast transcript |
| Mars surface gravity, 3.71 m/s/s | A standard reference value, not read at a source that day | Lesson 1 and its tutor prompt. Check it against any NASA Mars fact sheet |
| The simulator's numbers: speed, slip, gyro bias and noise, power draw | Placeholders chosen to be plausible | Your measurements in Lessons 1 to 3 replace them through `rover_config.json`. Simulator timings quoted in the lessons will not match your rover |
| The diagrams | Checked as well-formed XML only. No program was available to render them to an image, so nobody has looked at them | Open each one in a browser before the session that uses it. If a label overlaps, the lesson text and the wiring table in Lesson 1 are the authority |
| The rocker extension in Build Session B | Designed on paper, not built | Optional. Treat it as an experiment |
| F Prime on this rover | Nothing was built or run with it | Optional reading only |
| Time estimates for every session | Nobody has worked through the module | Note real times in PROGRESS.md |
