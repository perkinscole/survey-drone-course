# To verify: Module 1

Written 2026-12-06 without web access to the manufacturers. Re-checked the same day with the network open: each item below was read on the source named, and the lessons, diagrams and AIRCRAFT.md were corrected where they differed. You do not need to repeat these checks. The meter readings in the lessons are still yours to take, because they prove your own board.

## Confirmed (read on the source, 2026-12-06)

| Claim | Source |
| --- | --- |
| Pixhawk 6C TELEM1 and TELEM2: pin 1 VCC 5 V, 2 TX out, 3 RX in, 4 CTS in, 5 RTS out, 6 GND. Signals 3.3 V. TELEM2 is UART5 | https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports |
| Pixhawk 6C TELEM3: pin 1 VCC 5 V, 2 TX out, 3 RX in, 6 GND, 3.3 V signals (USART2). W8 uses exactly these four | Same page |
| Pixhawk 6C POWER1: pins 1 and 2 5 V in, 3 current, 4 voltage, 5 and 6 GND. Same order as the DS-009 power port, so the PM02 cable is 1 to 1 | Same page |
| Pixhawk 6C GPS1 is a 10 pin port with 5 V, TX, RX, SCL, SDA, safety switch, switch LED, 3.3 V, buzzer and GND | Same page |
| Pin 1 of a kit cable is the red wire and the others are black. Holybro's tables say "1(red)" for every JST-GH port | Same page |
| The PPM/SBUS RC input cannot take CRSF or ELRS. TELEM1 is SERIAL1, TELEM2 is SERIAL2, GPS1 is SERIAL3, TELEM3 is SERIAL5. `SERIAL5_PROTOCOL` = 23 and `SERIAL5_OPTIONS` = 0 for CRSF | https://ardupilot.org/copter/docs/common-holybro-pixhawk6C.html |
| CRSF wiring: UART RX to the receiver's TX and the reverse. ELRS also needs bit 13 of `RC_OPTIONS`, and `RSSI_TYPE` = 3. Module 4 sets these | https://ardupilot.org/copter/docs/common-tbs-rc.html |
| Pi wiring: TELEM2 to the Pi's ground, TX and RX. `SERIAL2_PROTOCOL` = 2, `SERIAL2_BAUD` = 921. Powering the Pi from the TELEM port is not recommended | https://ardupilot.org/dev/docs/raspberry-pi-via-mavlink.html |
| Pi header: pins 2 and 4 are 5 V and accept power input. Pins 6, 9 and 14 are ground. Pin 8 is GPIO14 TXD, pin 10 is GPIO15 RXD. GPIO is 3.3 V and not 5 V tolerant | https://github.com/raspberrypi/documentation/blob/develop/documentation/asciidoc/computers/raspberry-pi/gpio-on-raspberry-pi.adoc |
| Pi 4: 3.0 A supply recommended, 0.6 A idle, 1.2 A average under stress, low-voltage detection at 4.63 V | https://github.com/raspberrypi/documentation/blob/develop/documentation/asciidoc/computers/raspberry-pi/power-supplies.adoc |
| `vcgencmd get_throttled` returns a bit pattern, and bit 0 means under-voltage detected | https://github.com/raspberrypi/documentation/blob/develop/documentation/asciidoc/computers/os/graphics-utilities.adoc |
| PM02 V3: 2S to 12S input, 5.2 V and 3 A output, XT60, 6 pin JST-GH cable, board rated 60 A continuous | https://docs.holybro.com/power-module-and-pdb/power-module-comparison |
| Battery monitor scaling for the PM02 on POWER1: `BATT_MONITOR` 4, `BATT_VOLT_PIN` 8, `BATT_CURR_PIN` 4, `BATT_VOLT_MULT` 18.182, `BATT_AMP_PERVLT` 36.364. Module 4 sets these | https://docs.holybro.com/power-module-and-pdb/power-module/analog-power-module-setup |
| X500 V2 kit: arms arrive with 2216 KV920 motors and BLHeli S 20 A ESCs fitted, ESC leads have XT30 plugs, no soldering. The power distribution board has an XT60 plug for the battery and XT30 plugs for ESCs and peripherals | https://docs.holybro.com/drone-development-kit/px4-development-kit-x500v2 |
| The power path is battery, PM02, power distribution board, and Holybro draws a regulator on a spare board output | https://docs.holybro.com/autopilot/pixhawk-6c/sample-wiring-diagram |
| SiK radio V3: 6 pin JST-GH, 3.3 V serial, 5 V supply, 100 mA when transmitting at 20 dBm. M10 GPS: 10 pin JST-GH, 4.7 to 5.2 V, under 200 mA | https://docs.holybro.com/radio/sik-telemetry-radio-v3 and https://docs.holybro.com/gps-and-rtk-system/m8n-m9n-m10-gps/standard-m10-m9n-m8n-gps/overview |
| NASA-STD-8739.4A (Change 4, active): section 12.3.1 requires full-cycle ratcheting crimp tools. Section 12.3.5 calls for a three-sample pull test when a tool setting is chosen | https://standards.nasa.gov/standard/nasa/nasa-std-87394 |
| FAA AC 43.13-1B (with Change 1, active) has chapter 11, Aircraft Electrical Systems, with wire selection, circuit protection, routing and inspection | https://www.faa.gov/regulations_policies/advisory_circulars/index.cfm/go/document.information/documentID/99861 |
| Wire resistance for 20 AWG (0.033 ohm per meter) and 22 AWG (0.053). Table 11-9 of AC 43.13-1B gives 9.88 and 16.2 ohm per 1000 ft, which is 0.032 and 0.053 | Same document |

## Corrected (the course said something else)

| What changed | Where | Source |
| --- | --- | --- |
| TELEM3 pins 4 and 5 are **not connected** on current boards, not CTS and RTS. On boards with a serial number of the form `XXXX 001 XXXXXX` they carry I2C. W8 leaves them empty either way. The W8 diagram and the Lesson 3 concept now say so | `diagrams/l4-w8.svg`, Lesson 3, AIRCRAFT.md | https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports |
| Port current limits: one 1.5 A limit covers **TELEM1 plus GPS2**, and a second 1.5 A limit covers all the other ports together. The course said TELEM1 alone | Lesson 1 | https://docs.holybro.com/autopilot/pixhawk-6c/technical-specification |
| PM02 current rating: the board is 60 A, but its **XT60 plug and 12 AWG lead are rated 30 A continuous and 60 A for one minute**. The course said "60 A rated" only. Hover at about 18 A is inside it. Long full-throttle climbs are not | Lesson 2, AIRCRAFT.md | https://docs.holybro.com/power-module-and-pdb/power-module/connector-and-wire-rating |
| W2 tap: now named as a spare XT30 output on the power distribution board. Build Session A still has you confirm it and find plus with the meter before soldering | Build Session A, AIRCRAFT.md | Holybro X500 V2 page and sample wiring diagram, above |
| Pull test: the standard's minimums are 22 N (about 2.2 kg) for 28 AWG and 57 N (about 5.8 kg) for 22 AWG. The course hold values (0.75 kg and 3.0 kg) stay as the pass level for hobby contacts, and you now record whether each sample reached the NASA figure | Lesson 4, tutor prompt 4 | NASA-STD-8739.4A table 12-1 |
| "NASA-STD-8739.4A and IPC/WHMA-A-620 both use three samples" now says only what the NASA standard says. The IPC standard is sold, not free, and was not read | Lesson 4 | NASA-STD-8739.4A section 12.3.5 |
| The Pixhawk ships with PX4 firmware, not ArduPilot. The Lesson 1 fallback for a silent TELEM2 pin now says so | Lesson 1 | Holybro X500 V2 page |
| Source links: the Holybro pinout link now goes to the ports page, the PM02 link to docs.holybro.com, and the AC 43.13-1B link to faa.gov | Lessons 1 to 4, Build Session A | The pages above |

## Still unverified

Each of these is covered by a step in the lesson where you read the part or take a measurement.

| Claim | Why it is open | What covers it |
| --- | --- | --- |
| How many spare XT30 outputs your power distribution board has, and which contact is plus | Holybro's page for the board holds only a 3D file | Build Session A step 2: look, then find plus with the meter on continuity |
| POWER1 input range 4.9 to 5.5 V | From PX4's page. Holybro's own page gives only a 6 V maximum | Row 4 and node N5: 4.9 to 5.4 V on your meter |
| BEC pad names, output tolerance and input range (PARTS.md names a Pololu D36V28F5) | pololu.com is blocked | Build Session A: read the pad names off the board, node N7 is measured before the Pi is ever connected |
| ExpressLRS receiver pad names and order, that it runs from 5 V, that its serial pins are 3.3 V | The maker's site is blocked | Lesson 3 Stage 1 step 7: read the pads with a magnifier. Connect the red wire only to a pad printed 5V. If the pad is printed 3V3 or anything else, stop and do not power it |
| JST-GH contact part number, 30 to 26 AWG wire range, 1 A rating, insulation diameter | jst-mfg.com is blocked | The course keeps every JST-GH end on factory-crimped leads, so you never crimp this contact or choose wire for it |
| 0.1 inch contact wire range and current rating | No maker named | Lesson 4: pull test and the loaded voltage drop of 0.15 V or less |
| 12 and 14 AWG resistance values | The FAA table is for aircraft wire with a different strand build and reads about 20 percent higher | Not used in any sum that sets a part choice |
| 8 grams per watt, BEC efficiency 85 percent, pack resistance 0.02 ohm | Planning values | Module 3 thrust stand, and your own readings |
| IPC/WHMA-A-620 classes and current revision | ipc.org is blocked | Industry note only |
| The Pixhawk's receive pin is pulled up. TELEM2 is active in the loaded firmware | Depends on firmware | Your T1 readings and the R-TEST step. Lesson 1 gives the fallback |
| Smoke stopper behavior and drop | No maker named | N1 minus N2 reading |
| Fuse: mini blade, 32 V DC | Printed on the part | Lesson 2 Stage 3 step 3: read it off the fuse |
| KiCad menu and symbol names | Not checked | Paper drawing is accepted |
| Charge time and storage discharge time | Depends on charger | Your charge log |
| Industry practice statements with no linked document | General practice | Not used for any build decision |

## AIRCRAFT.md

Aligned on 2026-12-06: the W2 row names the spare XT30 tap and Pi header pins 4 and 6, the W3 and W8 rows give their pins and ArduPilot serial numbers (SERIAL2 and SERIAL5), and the baseline table carries the confirmed motor, ESC, propeller and PM02 details.

Still open for the course owner:

- **Flight time**: the Lesson 2 planning sum gives about 12 minutes of hover on 70 percent of a 5000 mAh pack at 2.0 kg, which is no margin against MR-7. Module 3 checks this.
- A later module that expects USB-C power for the Pi would disagree with W2, which lands on header pins 4 and 6.
