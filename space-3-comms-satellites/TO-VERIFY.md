# Space 3: facts to verify

Written 2026-12-08. Each fact in this module is in one of two lists. **Confirmed** means the page or source file itself was opened that day and the statement was read in it. **Still unverified** means it was not, with the reason and what you do about it.

How things were read. The authoring network blocked most websites, including github.com pages, meshtastic.org, rtl-sdr.com, celestrak.org, ariss.org, satnogs.org, satdump.org and every shop. Public source repositories could be copied and their files read directly, so software and documentation facts were read in the repositories themselves. nasa.gov, faa.gov, pypi.org and the eCFR were open.

**No radio of any kind was connected while this module was written.** No Meshtastic node, no receiver, no antenna. Every command and expected result that involves real hardware comes from reading documentation and source code. The code was tested on made-up data and on one published set of orbit elements.

## Confirmed

All read on 2026-12-08.

### The satellite target

| Claim | Where it is used | Source opened |
| --- | --- | --- |
| Meteor-M N2-4 was sending LRPT on 21 November 2026 and a home station decoded it: V-dipole, a filtered low noise amplifier, an RTL-SDR at 1.024 MS/s tuned to 137.75 MHz with gain 29.7, SatDump 1.2.2, 4,583 frames, peak SNR 16.5 dB. Two earlier attempts at gains 3.7 and 12.5 failed | README, Lesson 4, Build Session B | README and `data/MANIFEST.md` of [RodeanAzari/ccsds-meteor-lrpt-receiver](https://github.com/RodeanAzari/ccsds-meteor-lrpt-receiver), last changed 2026-11-24. This is one hobbyist's record, not an operator's status page |
| Meteor-M N2-3 was received on 137.9 MHz on 23 and 24 September 2026 with a V-dipole of 53.4 cm arms at 120 degrees. Orbit about 820 km, period about 101 minutes. The author reports its signal as weaker because its antenna did not fully deploy | README, Lessons 3, 4 | Reports in [gdamdam/meteor-satellite-reception](https://github.com/gdamdam/meteor-satellite-reception). One hobbyist's record. The antenna remark is that author's statement |
| The Meteor-M2-x LRPT signal: 137.9 MHz primary and 137.1 MHz backup, OQPSK, 72,000 symbols per second, with a second pipeline for 80,000. Catalog numbers 57166 (N2-3) and 59051 (N2-4) | Lessons 3, 4, Build Session B, `code/commslab/targets.py` | `pipelines/` and `satdump_cfg.json` in [SatDump](https://github.com/SatDump/SatDump) |
| The LRPT frame chain: convolutional code of rate 1/2 and constraint length 7, Reed-Solomon (255,223) with interleaving of 4, frames of 1,024 bytes | Build Session B | The SatDump pipeline file above and the README of the receiver repository above |

### Software

| Claim | Where it is used | Source opened |
| --- | --- | --- |
| SatDump: last change 2026-10-22, latest release tag 1.2.2, the main branch is a 2.0.0 development version. It has a `freq_shift` demodulator parameter and reads RTL-SDR receivers | Lesson 4, Build Session B | [SatDump](https://github.com/SatDump/SatDump) repository |
| SDR++: last change 2026-11-18, tag 1.0.4. It has an RTL-SDR source, a recorder that writes WAV files, and a Meteor demodulator module | Lesson 4 | [SDRPlusPlus](https://github.com/AlexandreRouma/SDRPlusPlus) repository |
| Gpredict: last change 2026-11-15, tag v2.7 | Lesson 3 | [gpredict](https://github.com/csete/gpredict) repository |
| The RTL-SDR Blog driver: last change 2026-12-03, supports the V4, and its README gives the build steps and the `blacklist dvb_usb_rtl28xxu` line for Linux | Lesson 4, parts | [rtl-sdr-blog](https://github.com/rtlsdrblog/rtl-sdr-blog) repository |
| skyfield 1.55 and sgp4 2.27 install from PyPI and predict passes from two line elements | Lesson 3, `code/commslab/passes.py` | [skyfield](https://pypi.org/project/skyfield/) and [sgp4](https://pypi.org/project/sgp4/), installed and run. The test uses the space station elements printed in the sgp4 documentation |
| Meshtastic Python tool 2.7.11: the options used in Lessons 2 and Build Session A, including `--ble-scan`, `--ble`, `--set`, `--get`, `--seturl`, `--ch-set`, `--sendtext`, `--traceroute` | Lesson 2, Build Session A | [meshtastic on PyPI](https://pypi.org/project/meshtastic/), installed, and its source read |

### Meshtastic

Read in the documentation's source repository (`meshtastic/meshtastic`, commit of 2026-11-27) and the firmware repository.

| Claim | Where it is used | Source opened |
| --- | --- | --- |
| US region 902 to 928 MHz. The presets with their spreading factor, bandwidth, data rate and link budget (Long Fast: 1.07 kbps). Each spreading factor step adds about 2.5 dB | Lessons 1, 2 | [Radio settings](https://github.com/meshtastic/meshtastic/blob/master/docs/about/overview/radio-settings.mdx) |
| Region must be set before a node transmits. Hop limit default 3. `lora.tx_power`, `lora.tx_enabled`, preset names | Lesson 2, Build Session A | [LoRa configuration](https://github.com/meshtastic/meshtastic/blob/master/docs/configuration/radio/lora.mdx) |
| Bluetooth settings: `bluetooth.enabled`, `bluetooth.mode` with `RANDOM_PIN`, `FIXED_PIN` and `NO_PIN`, `bluetooth.fixed_pin`, default PIN 123456 | Lesson 2 | [Bluetooth configuration](https://github.com/meshtastic/meshtastic/blob/master/docs/configuration/radio/bluetooth.mdx) |
| Roles `CLIENT`, `CLIENT_MUTE`, `ROUTER` and what each forwards | Build Session A | [Device configuration](https://github.com/meshtastic/meshtastic/blob/master/docs/configuration/radio/device.mdx) |
| Managed flooding, the SNR based wait, implicit and real ACKs, the relay byte | Build Session A | [Mesh broadcast algorithm](https://github.com/meshtastic/meshtastic/blob/master/docs/about/overview/mesh-alg.mdx), [Router.cpp](https://github.com/meshtastic/firmware/blob/master/src/mesh/Router.cpp) |
| Channel keys, `psk random`, the default key is public | Lesson 2 | [Channel configuration](https://github.com/meshtastic/meshtastic/blob/master/docs/configuration/radio/channels.mdx) |
| Traceroute and its per hop SNR | Build Session A | [Traceroute](https://github.com/meshtastic/meshtastic/blob/master/docs/configuration/module/traceroute.mdx) |
| "Never operate without an antenna" | Lesson 2, Build Session A | [LoRa antenna selection](https://github.com/meshtastic/meshtastic/blob/master/docs/hardware/antennas/lora-antennas.mdx) |
| Heltec Mesh Node T114 (nRF52840, SX1262) and SenseCAP T1000-E (nRF52840, LR1110, GPS, battery) are supported devices. The LR1110 does not exchange packets with SX127x boards | Lesson 2, parts | [Heltec Mesh Node](https://github.com/meshtastic/meshtastic/blob/master/docs/hardware/devices/heltec-automation/mesh-node/index.mdx), [Card Tracker T1000-E](https://github.com/meshtastic/meshtastic/blob/master/docs/hardware/devices/seeed-studio/sensecap/card-tracker.mdx) |

### Rules

The eCFR said title 47 was up to date as of 2026-12-04.

| Claim | Where it is used | Source opened |
| --- | --- | --- |
| An amateur station needs a station license grant and a licensed control operator | README, Lessons 3, 4 | [47 CFR 97.5](https://www.ecfr.gov/current/title-47/chapter-I/subchapter-D/part-97/subpart-A/section-97.5) |
| Amateur space stations may use listed segments, among them 144 to 146 MHz | Lesson 3 | [47 CFR 97.207](https://www.ecfr.gov/current/title-47/chapter-I/subchapter-D/part-97/subpart-C/section-97.207) |
| Unlicensed devices must accept interference and must not cause harmful interference | Lesson 2 | [47 CFR 15.5](https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15/subpart-A/section-15.5) |
| The antenna rule and the 902 to 928 MHz rule for unlicensed transmitters | Lesson 2 | [47 CFR 15.203](https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15/subpart-C/section-15.203), [47 CFR 15.247](https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15/subpart-C/section-15.247) |

### NASA and FAA

| Claim | Where it is used | Source opened |
| --- | --- | --- |
| NASA's Space Communications and Navigation program runs two networks, the Near Space Network and the Deep Space Network | Lesson 3, README | [Communicating with missions](https://www.nasa.gov/communicating-with-missions/) |
| The Deep Space Network has sites at Goldstone, Madrid and Canberra, with 34 m and 70 m antennas | Lesson 3 | [Deep Space Network](https://www.nasa.gov/communicating-with-missions/dsn/) |
| The Near Space Network serves missions within 1.25 million miles with over 40 antennas and relay satellites | Lesson 3 | [Near Space Network](https://www.nasa.gov/communicating-with-missions/nsn/) |
| The Tracking and Data Relay Satellites are in geosynchronous orbit | Lesson 3 | [TDRS](https://www.nasa.gov/mission/tracking-and-data-relay-satellites/) |
| The Aviation Mechanic Airman Certification Standards (FAA-S-ACS-1, November 1, 2021) has an Airframe subject "Communication and Navigation Systems" with the knowledge and skill items quoted in the README | README | The PDF on faa.gov. Check that it is still the edition in force when you study for the tests |

### Worked numbers

Every number in a lesson that comes from a formula is produced by the code in `code/` and held by a test: wavelengths, path losses, noise floors, margins, the 820 km orbit's speed and period, slant ranges, Doppler shifts, pass lengths, light times, the 53.3 cm antenna leg and the LoRa data rates.

## Still unverified

| Claim | Why it is unverified | What you do |
| --- | --- | --- |
| **Every price in [parts.md](parts.md)** and the $178 total | Read as search summaries only. No shop page could be opened | **Money.** Read the price on the seller's own page before buying. Write what you paid in the build log |
| **Whether Meteor-M N2-4 is transmitting on the day you try, and on which frequency** | The evidence is one hobbyist's recording from 2026-11-21. No operator's or tracker's status page could be opened | Lesson 4 Step 1: check recent reception reports before each attempt. The waterfall is the final judge: look at both 137.9 and 137.1 MHz |
| The International Space Station's 145.800 MHz downlink and when it is on | Read as a search summary only. ariss.org was blocked | Read the ARISS site before you plan a pass around it. It is an extra and nothing depends on it |
| NOAA-15, 18 and 19 were decommissioned in 2025 | Read as search summaries only of NOAA notices | Nothing depends on it. If you find they are sending again, they are a bonus target and older tutorials apply |
| **Receiving these broadcasts needs no license in the United States** | The rule that a transmitter needs a license was read (47 CFR 97.5). No single rule saying "reception of weather satellite and amateur broadcasts is unlicensed" was opened. It is the long standing general position, read as search summaries only | **Law.** Keep to what the module receives: public weather broadcasts and amateur radio. Do not try to receive or decode private communications. If you want it in writing, ask the FCC or read the ARRL's guidance for listeners |
| **The FCC certification of the two Meshtastic boards** | The FCC's database was not opened | **Law.** Lesson 2: read the FCC ID off each board or box and look it up on the FCC's ID search before transmitting. No ID, do not transmit |
| The Meshtastic firmware's power limits keep each board within 47 CFR 15.247 with its stock antenna | Rests on the board's certification, above | **Law.** Stock antenna, default power or lower, no amplifier |
| The satellite's transmit power. The lessons assume 37 dBm EIRP | An assumption for practice. A search summary gave figures between about 3 and 8 dBW for the transmitter, unconfirmed | Build Session B has you work backwards from your measured SNR. Treat 37 dBm as a guess to be tested |
| The V-dipole design page (53.4 cm legs, 120 degrees, flat, north to south) | rtl-sdr.com was blocked: read as a search summary only. The dimensions match the opened hobbyist report and the module's own calculation (53.3 cm) | None needed. The length comes from the wavelength |
| The CelesTrak address for downloading elements by catalog number | celestrak.org was blocked. The address form is from memory of its documented query format | If the Lesson 3 command fails, go to celestrak.org, search for the satellite by name, and save the three lines |
| The exact menus of SDR++ and SatDump, and SatDump's command line form | Read in source code and READMEs. Neither program was run with a receiver | Lesson 4 and Build Session B name what to look for and not only where to click. Where your version differs, trust the program's own help |
| The RTL-SDR Blog V4's bias tee current limit, and what the optional amplifier draws | Not opened | **Money and hardware.** Read both figures on the makers' pages before buying the amplifier |
| Typical Bluetooth Low Energy figures in Lesson 2 (transmit power near 0 dBm, sensitivity near -90 to -95 dBm, tens of meters) | General knowledge, marked as typical in the lesson. No chip data sheet was opened | Lesson 2 has you measure your own Bluetooth reach |
| The commands that show Wi-Fi level in dBm on each operating system | From memory. They change between versions | Lesson 1 gives an alternative for each. Any tool that shows dBm will do |
| Mars light times of 3 to 22 minutes, and the Moon's 1.28 s | Computed from distances held as general knowledge | None needed |
| ITU-R P.525, the CCSDS standards, SatNOGS | Named for further reading. Not opened, and nothing is quoted from them | None needed |
| The LoRa airtime estimate in `code/commslab/lora.py` | Its data rates match the Meshtastic table. Its airtimes were not checked against the chip maker's calculator | Treat airtimes as estimates |
| **Antenna pole safety near power lines and in lightning** | General safe practice, stated plainly in Lesson 4. No standard was opened | **Safety.** Set up where the pole could fall in any direction and touch nothing, and never under or beside an overhead line. Do not set up with lightning about. If you plan a permanent mast, get local electrical advice first |
| That a real node, receiver or recording behaves as the code expects | No hardware was run | Each build task has a first step that checks the tool against something known (a nearby node, a local FM station, the practice recording) before you rely on it |
