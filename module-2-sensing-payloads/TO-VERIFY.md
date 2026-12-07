# Module 2: facts to verify

Written 2026-12-06. The authoring sandbox could not open ardupilot.org, raspberrypi.com, docs.holybro.com or most other sites directly. Two kinds of checking were possible, and this file keeps them apart.

## Update, 2026-12-06: checked at the source

The network was opened and the items below were checked again by opening the real page. The original tables are kept underneath, so nothing is lost. The current stable release on firmware.ardupilot.org that day was **ArduPilot Copter 4.7.3**. www.raspberrypi.com still answers 403 to automated requests, so Raspberry Pi facts were read in the `raspberrypi/documentation`, `raspberrypi/picamera2` and `raspberrypi/libcamera` repositories on GitHub, which the website is built from.

### Confirmed

| Claim | Source opened 2026-12-06 |
| --- | --- |
| **Pixhawk 6C TELEM2 pinout: pin 1 VCC 5 V, pin 2 UART5 TX (out), pin 3 UART5 RX (in), pin 4 CTS (in), pin 5 RTS (out), pin 6 GND, 3.3 V signals.** Pin 1 is the red wire on Holybro's cables and "starts from the flight controller's right side". The Lesson 4 diagram matches | [Holybro Pixhawk 6C ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| `SERIAL2_PROTOCOL` 2 is MAVLink2. `SERIAL2_BAUD` 921 is 921600, and 57 and 115 exist. ArduPilot's Pi page uses the same two values and `/dev/serial0`, and advises against powering the Pi from the TELEM port | [parameter list](https://ardupilot.org/copter/docs/parameters.html), [Communicating with Raspberry Pi via MAVLink](https://ardupilot.org/dev/docs/raspberry-pi-via-mavlink.html) |
| SERIAL2 is UART5, TELEM2. CRSF and ELRS need a true UART | [ArduPilot Pixhawk 6C](https://ardupilot.org/copter/docs/common-holybro-pixhawk6C.html) |
| `MAV_CMD_SET_MESSAGE_INTERVAL` is command 511, param1 message ID, param2 interval in microseconds. `SRn_` became `MAVn_` in 4.7. On Copter every stream group defaults to 0 | [Requesting data](https://ardupilot.org/dev/docs/mavlink-requesting-data.html), [Parameter Name Changes](https://ardupilot.org/copter/docs/common-param-name-changes.html), [MAVLink common messages](https://mavlink.io/en/messages/common.html) |
| Message IDs and scaling in the logger: `SYSTEM_TIME` 2 (`time_unix_usec` in microseconds), `GPS_RAW_INT` 24 (`eph` is HDOP x 100, 65535 unknown), `GLOBAL_POSITION_INT` 33 (`lat`, `lon` in degrees x 1e7, `alt` and `relative_alt` in mm, `vx`, `vy` in cm/s, `hdg` in centidegrees, 65535 unknown). Fix type 3 is a 3D fix. Component ID 191 is the onboard computer. `RADIO_STATUS` has `rssi`, `remrssi`, `noise`, `remnoise` | [MAVLink common messages](https://mavlink.io/en/messages/common.html) |
| `SYSTEM_TIME.time_unix_usec` is zero until the autopilot's clock has been set. The clock accepts GPS time only by default (`BRD_RTC_TYPES` default 1) | ArduPilot source at tag Copter-4.7.3 on GitHub: `GCS_Common.cpp`, `AP_RTC.cpp` |
| SiK radio: over 190 at one meter, never run without an antenna, up to 20 dBm, dBm is about RSSI / 1.9 - 127, fade margin is (rssi - noise) / 2, 6 dB doubles the range, connect at 57600 | [SiK Telemetry Radio](https://ardupilot.org/copter/docs/common-sik-telemetry-radio.html), [SiK advanced configuration](https://ardupilot.org/copter/docs/common-3dr-radio-advanced-configuration-and-technical-information.html) |
| Holybro SiK radio V3: serial rate 57.6 kbps by default, 100 mW version is 20 dBm maximum, 915 MHz version covers 902 to 928 MHz | [Holybro SiK Telemetry Radio V3](https://docs.holybro.com/radio/sik-telemetry-radio-v3) |
| EKF3. Mission Planner firmware install screen and Status view | [EKF overview](https://ardupilot.org/copter/docs/common-apm-navigation-extended-kalman-filter-overview.html), [Loading firmware](https://ardupilot.org/copter/docs/common-loading-firmware-onto-pixhawk.html), [Flight Data screen](https://ardupilot.org/planner/docs/mission-planner-flight-data.html) |
| Remote ID broadcasts by Bluetooth and Wi-Fi | [ArduPilot Remote ID](https://ardupilot.org/copter/docs/common-remoteid.html) |
| 47 CFR 90.248: 40.66 to 40.70 MHz and 216 to 220 MHz for tracking wildlife and ocean buoys | eCFR API, title 47 as of 2026-12-03, [section 90.248](https://www.ecfr.gov/current/title-47/chapter-I/subchapter-D/part-90/subpart-J/section-90.248) |
| `vcgencmd get_throttled`: bit 0 (0x1) undervoltage detected, bit 16 (0x10000) undervoltage has occurred. So `0x0` means no problem seen | `raspberrypi/documentation`, `computers/os/graphics-utilities.adoc` |
| `--list-cameras` is an rpicam option that lists detected cameras, and the Camera Module 3 shows as `imx708` | `raspberrypi/documentation`, `accessories/camera/rpicam-options-common.adoc`, `computers/compute-module/cmio-camera.adoc` |
| Pi 4: primary UART on GPIO 14 (pin 8, transmit) and GPIO 15 (pin 10, receive), `/dev/serial0`, `raspi-config` `3 Interface Options`, `I6 Serial Port` and its two questions, GPIO pins 3.3 V and not 5 V tolerant, 5.1 V supply, 3.0 A, 600 mA, camera 250 mA, low voltage detection below 4.63 V | `raspberrypi/documentation`, `computers/configuration/interfaces.adoc`, `computers/raspberry-pi/power-supplies.adoc`, `gpio-on-raspberry-pi.adoc` |
| Camera Module 3: IMX708, 4608 x 2592, 1.4 micrometer pixels, 4.74 mm, F1.8, 66 by 41 degrees, focus about 10 cm to infinity. Possible interference with GPS L1 at 1575 MHz | `raspberrypi/documentation`, `accessories/camera/hardware-specification.adoc`, `camera-module-3.adoc` |
| `LensPosition` in dioptres (0 is infinity, 0.5 is 2 m), used only in manual focus mode. `ExposureTime` in microseconds. `AnalogueGain` not below 1.0. `AeEnable` false sets both to manual. picamera2 methods used by `camera.py` exist. Install with `apt install python3-picamera2` | `raspberrypi/libcamera` `control_ids_core.yaml`, `raspberrypi/picamera2` `picamera2.py`, `request.py`, `README.md` |
| NASA Systems Engineering Handbook link works | [nasa.gov](https://www.nasa.gov/reference/systems-engineering-handbook/) |
| Pressure falls about 12 pascals per meter near sea level | Arithmetic: air density 1.225 kg per cubic meter x 9.81 m/s/s = 12.0 Pa per meter |

### Corrected

Nothing in this module was found to be wrong. Two steps were added so that the learner does not have to trust a pin count:

| What changed | Where | Why |
| --- | --- | --- |
| New step: find pin 1 of TELEM2 with a Holybro cable (red wire is pin 1) and mark it on the drawing before the continuity check | Lesson 4, bench demo stage 1 | The lesson named TELEM2 pins by number but never said which end is pin 1. Source: [Holybro Pixhawk 6C ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| New step: prove the position of plug P-PI with the meter before the battery goes on. Black beeps to the Pi's USB socket shell, red does not, red beeps to header pin 2 | Build Session A, step 2 | See "Pi header" below |
| The closing line of Lesson 4 no longer tells the learner to check the pinout himself. It states what was checked | Lesson 4, Sources | The pinout is confirmed |

### Still unverified

| Claim | Why it is still open | What the lesson has you do instead |
| --- | --- | --- |
| Pi header: pin 2 is the outer row pin at the end nearest the SD card | The Raspberry Pi documentation shows this only in a picture, and the website cannot be opened | Build Session A step 2 proves the plug position by continuity before power. You can also run `pinout` on the Pi, which draws the header with pin numbers |
| Wire colors, gauges and plug P-PI positions for W2 and W3 | They come from your Module 1 drawing | Your drawing wins. Lesson 4 checks W3 end to end by continuity |
| The picamera2 manual (PDF). `PiCamera` in `camera.py` has never run on a real camera | pip.raspberrypi.com is not reachable. The method names were confirmed in the library source | First run is Lesson 2, on the bench |
| Mission Planner names `ax`, `ay`, `az`, `gx`, `gy`, `gz`, `press_abs` | Only visible in the program | Lesson 1 has you find them on screen |
| Whether the two SiK radios in the kit arrive paired (same Net ID) | Holybro's page calls them plug and play and does not say more | Lesson 3: a solid green light on both radios means they are linked |
| The radio your Remote ID module uses | Depends on the module you bought | Read it in the module's manual and write it in the radio inventory |
| GPS L1 at 1575.42 MHz | GPS.gov is not reachable. Raspberry Pi's documentation gives 1575 MHz | No action needed |
| VHF tag pulse rate and battery life. Yagi as the usual antenna | No reachable source | Background only. Nothing in this mission depends on it |
| The 10 cm antenna spacing rule | A course starting rule, not from a source | The measured on and off comparison in Lesson 3 decides |
| Thermal prices, the 57 degree Lepton field of view, the thermal survey study | flir.com and the journal are not reachable | Used only in the payload trade write-up. Get a current price before you spend anything |
| Typical GPS scatter of 0.5 to 4 m and barometer drift up to about 2 m | GPS.gov is not reachable | Your own Lesson 1 record is the number that counts |
| A full resolution JPEG is captured in under 2 seconds on a Pi 4 | Depends on your SD card | Measured in Build Session A |
| Pololu D36V28F5: 5.0 V, 3.2 A, 5.3 to 50 V in | pololu.com is not reachable | Build Session A measures the voltage at the Pi, idle and loaded, before anything depends on it |
| ISO/IEC 17025, ISO 12233, RTCA DO-160, SAE AS9102 | Paid standards on sites that are not reachable | Named only, nothing is quoted from them |

## Original lists, as written before the network was opened

Kept for the record. The sections above replace them.

### A. Checked against the maker's own documentation source, not the rendered web page

These were read in the documentation source files that the websites are built from (the `ArduPilot/ardupilot_wiki`, `ArduPilot/ardupilot`, `raspberrypi/documentation`, `raspberrypi/picamera2` and `raspberrypi/libcamera` repositories on GitHub), and in the MAVLink message definitions shipped with pymavlink 2.4.50. The lessons link to the rendered pages. **Open each linked page once and confirm it says the same, and that the link itself works.** Page addresses were not tested.

| Claim | Where used | Source read |
| --- | --- | --- |
| `SERIAL2_PROTOCOL` = 2 is MAVLink 2 and the default. `SERIAL2_BAUD` = 921 means 921600. Values 57, 115, 921 exist | Lessons 1, 4 | ardupilot_wiki `dev/source/docs/raspberry-pi-via-mavlink.rst`, ardupilot `AP_SerialManager.cpp` |
| On the Pixhawk 6C, SERIAL2 is TELEM2 (UART5). CRSF and ExpressLRS need a full serial port, not the RC input | Lessons 1, 3 | ardupilot_wiki `common-holybro-pixhawk6C.rst` |
| `MAV_CMD_SET_MESSAGE_INTERVAL` is command 511, param1 message id, param2 interval in microseconds. Stream parameters renamed `SRn_` to `MAVn_` in 4.7. On Copter no stream group is sent by default | Lesson 4, Build Session B, logger code | ardupilot_wiki `mavlink-requesting-data.rst`, `common-param-name-changes.rst` |
| SiK radio: `rssi`, `remrssi`, `noise`, `remnoise`. Over 190 at one meter. dBm is about RSSI / 1.9 - 127. Fade margin rule. Do not run without an antenna. Up to 20 dBm | Lesson 3 | ardupilot_wiki `common-sik-telemetry-radio.rst`, `common-3dr-radio-advanced-configuration-and-technical-information.rst` |
| EKF3 is ArduPilot's default estimator | Lesson 1 | ardupilot_wiki `common-apm-navigation-extended-kalman-filter-overview.rst` |
| Mission Planner firmware install steps and the Status tab | Lesson 1 | ardupilot_wiki `common-loading-firmware-onto-pixhawk.rst`, `mission-planner-flight-data.rst` |
| Pi 4: primary UART is the mini UART on GPIO 14 (pin 8, transmit) and GPIO 15 (pin 10, receive). `/dev/serial0`. `raspi-config`, `3 Interface Options`, `I6 Serial Port`, the two questions and answers. Mini UART more prone to losing characters at higher baud rates. UARTs are 3.3 V | Lesson 4 | raspberrypi/documentation `computers/configuration/interfaces.adoc` |
| Pi 4 power: 5.1 V supply, 3.0 A recommended, 600 mA typical bare board, Camera Module 250 mA, low-voltage detection below 4.63 V (plus or minus 5%). Header pins 2 and 4 are 5 V and can accept power. GPIO pins are 3.3 V and not 5 V tolerant | Build Sessions A, B | raspberrypi/documentation `computers/raspberry-pi/power-supplies.adoc`, `gpio-on-raspberry-pi.adoc` |
| Camera Module 3: IMX708, 4608 x 2592, 1.4 micrometer pixels, 4.74 mm, F1.8, 66 by 41 degree field of view, focus about 10 cm to infinity. Ribbon steps, contacts away from the flap, static warning, power off first. Possible interference with GPS L1 | Lessons 2, 3 | raspberrypi/documentation `accessories/camera/hardware-specification.adoc`, `install.adoc`, `camera-module-3.adoc` |
| picamera2 is installed with `apt install python3-picamera2`. `create_still_configuration`, `set_controls`, `capture_request`, `save`, `get_metadata`, `release` exist | Logger code | picamera2 `README.md`, `picamera2.py`, `request.py` |
| `LensPosition` is in dioptres (0 infinity, 0.5 is 2 m), needs `AfMode` Manual. `ExposureTime` in microseconds. `AnalogueGain` 1.0 or more. `AeEnable` false sets both to manual | Lesson 2, logger code | libcamera `control_ids_core.yaml` |
| Field names and units of `GLOBAL_POSITION_INT`, `GPS_RAW_INT`, `SYSTEM_TIME`, `RADIO_STATUS` | Logger code, README | pymavlink 2.4.50 |
| `--system-site-packages` for a virtual environment | Lesson 4 | raspberrypi/documentation `computers/os/using-python.adoc` |

### B. Not checked against the maker. Seen only in web search summaries, or from general knowledge

Treat each of these as unverified until you have opened the page named.

| Claim | Where used | Check at |
| --- | --- | --- |
| **Pixhawk 6C TELEM2 pinout: pin 1 5 V, pin 2 TX (out), pin 3 RX (in), pin 4 CTS, pin 5 RTS, pin 6 GND, 3.3 V logic. Which end of the connector is pin 1.** A wrong pinout destroys parts. Check before the first power-up of W3 | Lesson 4 diagram and text, tutor prompt | [Holybro Pixhawk 6C ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) |
| Wire colors, gauges and plug P-PI positions for W2 and W3 | Lesson 4 and Build Session A diagrams | They were copied from the Module 1 diagrams as they stood on 2026-12-06. Your own Module 1 drawing wins |
| Pi header: pins 2 and 4 are on the outer row, pin 2 at the end nearest the SD card | Tutor prompt for Lesson 4 | [Raspberry Pi GPIO documentation](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html) pinout diagram |
| `vcgencmd get_throttled`: 0x0 means no problem, bit 0 under-voltage now, bit 16 under-voltage has occurred | Build Sessions A, B | Raspberry Pi documentation, search for `get_throttled` |
| `rpicam-hello --list-cameras` and its output naming `imx708` | Lesson 2, Build Session B | [Raspberry Pi camera software](https://www.raspberrypi.com/documentation/accessories/camera-software.html) |
| The picamera2 manual itself (the PDF) was not opened. `PiCamera` in `camera.py` has never run on a real camera | Lesson 2, logger code | [Picamera2 manual](https://pip.raspberrypi.com/documents/RP-008156-DS). First run is Lesson 2 |
| `SYSTEM_TIME.time_unix_usec` is zero (or far in the past) until the GPS gives the autopilot the time. The logger treats anything before 2020 as "no time yet" | Lesson 4, `timesync.py` | Watch `link_check.py` from a cold start indoors |
| Mission Planner names the values `ax`, `ay`, `az`, `gx`, `gy`, `gz`, `press_abs`, and saves a `.tlog` for every connection. QGroundControl has a MAVLink Inspector | Lesson 1 | Look in the program |
| SiK kit radios are paired and set to 57600 baud as shipped | Lesson 3 | Holybro SiK radio page |
| The Remote ID module broadcasts on Bluetooth or Wi-Fi at 2.4 GHz | Lesson 3 | The module's manual, and [FAA Remote ID](https://www.faa.gov/uas/getting_started/remote_id) |
| GPS L1 is at 1575.42 MHz. ExpressLRS in PARTS.md is the 2.4 GHz version | Lesson 3 | GPS.gov, PARTS.md |
| 47 CFR 90.248 lists 40.66 to 40.70 MHz and 216 to 220 MHz for wildlife tracking. Seen in a search summary of a legal text site, possibly an old revision. The eCFR link address was not tested | Lesson 3 | [eCFR, 47 CFR 90.248](https://www.ecfr.gov/current/title-47/chapter-I/subchapter-D/part-90/subpart-J/section-90.248) |
| VHF tags pulse about once a second and run for months. Yagi antennas are the usual direction finding antenna | Lesson 3 | A tag maker's data sheet |
| "At least 10 cm between the SiK and ExpressLRS antennas" is this course's starting rule, not a figure from a source. The measured on and off comparison is what decides | Lesson 3 | Your own readings |
| Thermal prices: about $164 list for a Lepton 3.5 module, about $370 with a carrier board, about $4,000 to $6,500 for a 640 x 512 Boson core. Search summaries of maker and reseller pages | Lesson 2 | [Teledyne FLIR Lepton](https://www.flir.com/lepton), a current reseller |
| "A 160 pixel thermal image about 65 m wide at 60 m" assumes a lens with about a 57 degree field of view (Lepton 3.5, from memory) | Lesson 2 | Lepton data sheet |
| The thermal survey study: animals stood out at night and early morning and were hard to detect by midday. Read only as a search summary | Lesson 2 | The linked article |
| Typical open-sky GPS scatter of 0.5 to 4 m over 10 minutes, and barometer drift up to about 2 m, given to the tutor as "sound prediction" ranges | Tutor prompt for Lesson 1 | Your own Lesson 1 record, and [GPS.gov accuracy](https://www.gps.gov/systems/gps/performance/accuracy/) |
| Pressure falls about 12 pascals per meter near sea level | Lesson 1 | Any standard atmosphere table |
| Capture of a full resolution JPEG takes under 2 seconds on a Pi 4 | Build Session A definition of done | Your own measurement in Build Session A. If it takes longer, the trigger spacing grows and MR-5 is at risk: raise it with the course owner |
| The Pololu D36V28F5 gives 5.0 V at up to 3.2 A from 5.3 to 50 V in | Build Session A | [Pololu product page](https://www.pololu.com/product/3782), from PARTS.md |
| Standards named in industry notes (ISO/IEC 17025, ISO 12233, RTCA DO-160 and its radio frequency sections, SAE AS9102, the NASA Systems Engineering Handbook's interface management process) are named from general knowledge. The ISO 17025 and NASA link addresses were not tested | Industry notes | The publishers' sites |

### C. Things in the shared files that Module 2 found

| Item | File | Note |
| --- | --- | --- |
| Footprint was "about 81 m x 46 m" | AIRCRAFT.md | The arithmetic gives 81.7 m by 45.9 m. AIRCRAFT.md now says "about 82 m x 46 m". Closed |
| MR-6 "position error 5 m or smaller" | MISSION.md | Does not say whether it means the camera's position or the picture's center on the ground. Module 2 takes it as the camera's position. At 60 m, 5 degrees of tilt moves the picture center about 5 m |
| MR-5 with the stated GSD | MISSION.md | 75% forward overlap needs a photo about every 2.2 s at 5 m/s. Whether the Pi 4 can save full resolution photos that fast is measured in Build Session A, not known |
