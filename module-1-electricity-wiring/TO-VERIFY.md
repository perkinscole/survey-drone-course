# To verify: Module 1

Written 2026-12-06. In the writing session, manufacturer and agency sites could not be opened directly (docs.holybro.com, raspberrypi.com, ardupilot.org, jst-mfg.com, faa.gov, standards.nasa.gov, ipc.org, pololu.com). Some source documents could be read in full from their public GitHub repositories. Everything else rests on web search summaries or on general knowledge.

**Rule for the learner: confirm every pinout below on the manufacturer's own page, and with the meter where a check is given, before you connect anything to it.** Lesson 3 Stage 1 is where you do this. Tick each line when you have.

## Read in full from the source repository

These were read as source text, not as search snippets. They still are not the manufacturer's product page.

| Claim | Read from | Still to do |
| --- | --- | --- |
| Pixhawk standard telemetry port: pin 1 VCC 5 V, 2 TX out 3.3 V, 3 RX in 3.3 V, 4 CTS, 5 RTS, 6 GND. Analog power port: 1 and 2 VCC, 3 current, 4 voltage, 5 and 6 GND | Pixhawk Connector Standard DS-009 PDF, github.com/pixhawk/Pixhawk-Standards | [ ] Confirm the Pixhawk 6C follows it, on the Holybro pinout page |
| ArduPilot on Pixhawk 6C: TELEM1 is SERIAL1, TELEM2 is SERIAL2, TELEM3 is SERIAL5. The RC input cannot take CRSF or ELRS. A full serial port is needed, with `SERIAL5_PROTOCOL` = 23 | ArduPilot wiki source, `common-holybro-pixhawk6C.rst` | [ ] Re-read on ardupilot.org in Module 4 |
| ArduPilot Pi wiring: TELEM2 to the Pi's ground, TX and RX. `SERIAL2_PROTOCOL` = 2, `SERIAL2_BAUD` = 921. Supplying the Pi from the TELEM port is not recommended | ArduPilot wiki source, `raspberry-pi-via-mavlink.rst` | [ ] Re-read on ardupilot.org in Module 2 |
| Pi header: pins 2 and 4 are 5 V and accept power input, pin 6, 9 and 14 are ground, pin 8 is GPIO14 TXD, pin 10 is GPIO15 RXD. GPIO is 3.3 V and not 5 V tolerant | Raspberry Pi documentation source, `gpio-on-raspberry-pi.adoc` | [ ] Confirm against the header diagram on raspberrypi.com with the board in hand |
| Pi 4: 3 A supply recommended, 0.6 A typical idle, about 1.2 A under stress, under-voltage detection at 4.63 V | Raspberry Pi documentation source, `power-supplies.adoc` | [ ] None needed. Your Lesson 4 measurement replaces it |
| PM02 V3: 60 A rated, 5.2 V and 3 A regulator output. Pixhawk 6C: POWER inputs 4.9 to 5.5 V, 1.5 A limit on TELEM1 and 1.5 A shared by the other ports | PX4 documentation source, `holybro_pm02.md` and `pixhawk6c.md` | [ ] Confirm on the Holybro product pages |

## Not confirmed on the manufacturer's page

| # | Claim | Where it is used | Check it here |
| --- | --- | --- | --- |
| 1 | **Pixhawk 6C TELEM2 pinout** and 3.3 V levels. A search summary of a Holybro document agreed with DS-009 (pin 2 is UART5 TX out, 3.3 V). The page itself was not opened | T1, W3, Lessons 1, 3, 4 | [ ] https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-pinout and the T1 readings in Lesson 3 |
| 2 | **Pixhawk 6C TELEM3 pinout.** Assumed to be the same 6 pin layout as TELEM2. No search result showed its table | W8 | [ ] Same Holybro page. T1 on TELEM3 must read about 5 V from pin 1 to pin 6 |
| 3 | **Which physical end of a JST-GH port is pin 1.** The course says to copy the red wire of a kit cable | T1, W3, W8 | [ ] Holybro pinout page drawing, then the 5 V reading |
| 4 | **Pixhawk 6C POWER1 pinout** and that the PM02 cable is 1 to 1 | Lesson 3 drawing | [ ] Holybro pinout page |
| 5 | **PDB details**: that the ESC connectors are XT30, whether a spare socket or pad exists, how the battery lead arrives | W2 tap, Build Session A | [ ] Inspect the board (Build Session A step 2). Holybro X500 V2 page |
| 6 | **W2 tap.** Unconfirmed in AIRCRAFT.md. The learner chooses and records it | W2-P1 | [ ] `build-record/parts/pdb-tap.md`, then tell the course builder so AIRCRAFT.md is corrected |
| 7 | **ARF kit contents**: arms arrive with motors and ESCs fitted, ESC power leads plug in without soldering | Build Session A step 3 | [ ] The kit manual |
| 8 | **BEC**: pad names, output voltage tolerance (the course uses 4.8 to 5.2 V), input range, that it is a bare board | Build Session A, Lesson 4 limits | [ ] The BEC maker's product page. PARTS.md names a Pololu D36V28F5 |
| 9 | **ExpressLRS receiver**: pad names and order, that it runs from 5 V, that its serial pins are 3.3 V | W8 | [ ] The receiver maker's page and the markings on the board |
| 10 | **JST-GH**: contact SSHL-002T-P0.2, wire range 30 to 26 AWG, 1 A, insulation diameter about 0.76 to 1.0 mm, machine applicator AP-K2N. From distributor listings found by search. Housing part numbers GHR-06V-S and GHR-04V-S are from PARTS.md and memory | Lesson 4 concept, parts choice | [ ] JST's GH series datasheet at jst-mfg.com or jst.com |
| 11 | **Silicone 28 AWG wire may be too thick** for a JST-GH contact's insulation grip. The course avoids the question by using factory-crimped leads | Parts | [ ] JST datasheet, insulation diameter line |
| 12 | **0.1 inch contacts**: wire range (the course assumes 28 to 22 AWG) and current rating per contact (the course runs up to about 1.3 A through one) | W2 load leg, P-PI | [ ] The contact maker's datasheet. The Lesson 4 drop measurement is the practical check |
| 13 | **Copper wire resistance table** (ohm per meter for 12, 14, 20, 22, 28 AWG) | Lesson 2 | [ ] Any wire maker's table, or AC 43.13-1B chapter 11. Standard values, low risk |
| 14 | **8 grams of lift per watt** in hover for this motor and propeller | Lesson 2 hover current, flight time | [ ] Module 3 thrust stand. Planning value only |
| 15 | **BEC efficiency 85 percent** and **pack plus lead resistance 0.02 ohm** | Lesson 2 fuse sums | [ ] BEC page. Pack resistance from the charger if it reports it. Planning values |
| 16 | **Pull test hold values** (0.75 kg on 28 AWG, 3.0 kg on 22 AWG). Course working numbers chosen below remembered industry minimums. Not from a standard | Lesson 4 | [ ] NASA-STD-8739.4A table 12-1 and the IPC/WHMA-A-620 pull force table. Replace the course values with the standard's |
| 17 | **NASA-STD-8739.4A** requires full-cycle ratcheting tools and three-sample pull tests. From a search summary of a NASA technical report that quotes the standard. The standard's PDF was not opened | Lessons 1 and 4 industry notes | [ ] https://standards.nasa.gov/standard/nasa/nasa-std-87394 |
| 18 | **FAA AC 43.13-1B chapter 11** covers wire selection, circuit protection, routing and inspection. From search summaries. No sentence in this module quotes it | Industry notes | [ ] The FAA advisory circular page on faa.gov. The link in the lessons goes to a copy on faasafety.gov found by search |
| 19 | **IPC/WHMA-A-620**: three product classes, current revision reported as F (2025). The lessons link the revision E table of contents | Lesson 3 industry note | [ ] ipc.org |
| 20 | **The Pixhawk's serial receive pin is pulled up** and may read near 3.3 V when idle. From memory of how ArduPilot configures pins | Lesson 3 predict step, Lesson 4 R-TEST step, Build Session B | [ ] Your own T1-3 reading and the R-TEST readings settle it |
| 21 | **TELEM2 is active with the firmware as shipped**, so its transmit pin idles high | Lesson 1 Stage 3 | [ ] Your T1-2 reading. The lesson gives a fallback |
| 22 | **Smoke stopper behavior**: that it passes the Pixhawk, ESC idle and Pi load without tripping, and how large its voltage drop is | Lessons 1 and 4, Build Session A | [ ] The stopper's product page and your own N1 minus N2 reading |
| 23 | **Fuse and holder**: mini blade type, 32 V DC rating | Lesson 2 Stage 3 | [ ] Printed on the part or its packet |
| 24 | **KiCad menu and symbol names** (`Conn_01x06`, no-connect flag, plot to PDF, netlist export) | Lesson 3 | [ ] https://docs.kicad.org/ for the version you install |
| 25 | **`vcgencmd get_throttled`** returning `throttled=0x0` when no under-voltage has occurred | Lesson 4 | [ ] Raspberry Pi documentation, vcgencmd section |
| 26 | **Charge time** of roughly 50 minutes from storage voltage at 1C, and slow storage discharge on hobby chargers | Lesson 2 timing | [ ] Your first charge log |
| 27 | **Industry practice statements** with no linked document: calibration stickers and instrument IDs on test records, power-on checkout procedures, half-splitting, crimp force monitors, harness test machines, solid state power controllers | Industry notes | [ ] General practice. Ask a working technician if you meet one |

## Differences from AIRCRAFT.md found while writing

AIRCRAFT.md was corrected during the writing session for W8 (now TELEM3) and W5 (now retired). Still open:

- **W2 "from" column**: waits on the tap the learner records in Build Session A.
- **W2 "to" column** says "then Pi". This module lands W2 on Pi header pins 4 and 6 through connector P-PI, which W3 shares. A later module that expects USB-C power for the Pi would disagree.
- **W3 row** says "TX, RX, ground only". This module adds the detail that the ground lands on Pi pin 14 and that W3 and W2 share one housing.
- **Flight time**: the Lesson 2 planning sum gives about 12 minutes of hover on 70 percent of a 5000 mAh pack at 2.0 kg, which is no margin against MR-7. Module 3 should check this early.
