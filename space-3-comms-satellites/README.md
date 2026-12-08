# Space 3: Communication, from Bluetooth to satellites

Two weeks. Six sessions of 90 minutes, plus the minutes of the satellite passes themselves, which come when the orbit says and not when the timetable does. Take it after [Space 1: Physics and orbits](../space-1-physics-orbits/README.md), and before [Space 4: The rover](../space-4-rover/README.md), which uses this module's radio ideas for its link.

**The goal:** you understand how radios carry data, you have built a small working radio network, you understand how satellites communicate, and you have received and decoded real data from a real satellite with your own equipment.

**This module only receives from satellites.** Receiving these broadcasts needs no license. Transmitting to any satellite needs an amateur radio license (47 CFR 97.5), so nothing here does. The Meshtastic nodes are unlicensed radios used exactly as shipped.

## Outcome

At the end you can:

- Write a link budget in decibels, read each term aloud, and say which one to change.
- Explain why Bluetooth reaches a room and LoRa reaches a town, with numbers for each.
- Configure Meshtastic nodes from the command line, keep a settings record, and prove from logs which node relayed a message.
- Find a fault in a small radio network from evidence before reading any settings.
- Predict when a satellite will pass over your roof, how its frequency will shift, and how strong it will be.
- Build an antenna from its wavelength, record a pass with a software defined radio, and read a waterfall.
- Decode the recording, and report predicted against measured for time, Doppler shift and signal to noise ratio.

## What you build and produce

- **A link budget calculator** with tests, checked against your own Wi-Fi readings.
- **A working Meshtastic mesh of three nodes**, with a range walk, a relay proven from logs, and a fault hunt.
- **A pass predictor** for your own location, and two orbit functions you write yourself.
- **A V-dipole antenna** for 137.9 MHz, cut to 53.3 cm legs from the wavelength.
- **A recording of a satellite pass** and, from it, **a decoded weather image** from a Meteor-M satellite.
- **A reception report**: predicted against actual pass time, measured against predicted Doppler, signal to noise against the link budget, and what was decoded.

## The satellite target, checked on 2026-12-08

| Role | Satellite | Signal | Basis |
| --- | --- | --- | --- |
| Primary | **Meteor-M N2-4** (Russian polar weather satellite) | LRPT digital images on **137.9 MHz** (backup 137.1 MHz), OQPSK, 72,000 symbols per second | A hobbyist's recording of 2026-11-21, made with a V-dipole and an RTL-SDR and decoded with SatDump, read in its repository. Frequencies and symbol rate read in SatDump's own configuration |
| Fallback | **Meteor-M N2-3** | The same | A hobbyist's report of 2026-09-24, read in its repository. Reported weaker and variable |
| Occasional extra | International Space Station amateur radio | FM on 145.800 MHz during crew contacts and events | Frequency read as a search summary only |

**Not used:** the NOAA-15, 18 and 19 analog picture signals that older tutorials are built on. Search summaries of NOAA's notices say all three satellites were decommissioned in 2025. The GOES geostationary satellites need a dish and are left for later.

Satellites change. **Lesson 4 Step 1 has you check the target's current state before every attempt**, and the troubleshooting table in Build Session B covers a transmitter that is off or has moved.

## Session order

| Session | File | What you do |
| --- | --- | --- |
| 1 | [Lesson 1: Radio fundamentals and the link budget](lesson-1-link-budget.md) | Frequency, wavelength, decibels, gain, path loss, sensitivity, margin. A calculator with tests, checked against your Wi-Fi router at 1, 2, 4 and 8 m |
| 2 | [Lesson 2: Bluetooth and Meshtastic](lesson-2-bluetooth-meshtastic.md) | What Bluetooth is for and what limits it, LoRa chirps and presets. Flash and configure two nodes, reach one from the phone over Bluetooth, exchange a message and a position, walk a range test |
| 3 | [Build Session A](build-session-a.md) | A third node, a three node line with the relay proven from logs, and the **fault hunt** |
| 4 | [Lesson 3: How satellites communicate](lesson-3-satellite-links.md) | Passes, two line elements, Doppler shift, the link from low orbit, bands, relays, light time. Two functions of your own, and the next passes over your site |
| 5 | [Lesson 4: Receiving a satellite](lesson-4-receiving-a-satellite.md) | The software defined radio and the waterfall. Build a V-dipole from the wavelength, set up the software, record a first pass |
| 6 | [Build Session B](build-session-b.md) | Decode the recording into frames and an image, and write the reception report. Honest troubleshooting for first attempts that fail |

Each lesson has a tutor prompt in [tutor/](tutor/). Paste it into an AI assistant for the Predict and explain step. The Lesson 2 prompt also covers Build Session A, and the Lesson 4 prompt covers Build Session B.

Every lesson has a **Picture it** block: one physical picture for the lesson's hardest idea, with each part mapped to a term, and a line on where the picture stops being true.

## You need

New parts are in [parts.md](parts.md): **two Heltec Mesh Node T114 boards, one SenseCAP Card Tracker T1000-E, and one RTL-SDR Blog V4 receiver with its dipole antenna kit. About $178 in total. Every price is an estimate.**

Also:

- Laptop with Python 3.9 or newer, a Wi-Fi connection and 5 GB of free disk. Chrome or Edge if a node needs new firmware
- A phone with Bluetooth, for the Meshtastic app
- A USB-C data cable and a USB power bank
- A pole 2 to 3 m long, a tripod or a second pole for the antenna, tape, a tape measure, a compass
- A path you may walk for 200 to 400 m
- A place outdoors with a wide view of the sky, clear of overhead power lines

Nothing from the aircraft track is assumed. If you own a Raspberry Pi from that track, it can stand in for the laptop as an unattended recorder later. No lesson needs it.

## Radio rules for the whole module

- **Satellites: receive only.** No transmitter is pointed at the sky.
- **Meshtastic:** region `US`, the antenna the node came with, `lora.tx_power` at the default or lower. No amplifier, no licensed mode, no frequency override. Antenna on before power.
- A private channel key and your own Bluetooth PIN, both kept out of the repository and out of photos.
- You receive public broadcasts meant for anyone: weather images and amateur radio. You do not try to receive or decode anyone's private communications, and the mesh is not used to track people.
- The antenna pole stays clear of power lines, and comes indoors when there is lightning about.

## Code in this module

| Folder | What | Tests |
| --- | --- | --- |
| [code/commslab/](code/README.md) | Link budget, LoRa airtime, packet rows, probes, range and relay analysis, the fault list, orbit and pass geometry, the satellite link, antenna length, pass prediction, recording measurement, Doppler fitting | `python3 -m pytest -q` in `code/`. With numpy only: 104 pass, 8 skipped (6 learner exercises, 1 file that needs skyfield, 1 test that needs the Meshtastic library). With skyfield and meshtastic installed: 110 pass, 6 skipped |
| [code/tools/](code/README.md) | Command line tools for each session | Covered by the same run |

Standard library and numpy. Lesson 2 installs `meshtastic` and Lesson 3 installs `skyfield`, both on purpose. **None of it has been run against a real radio or a real recording.** [code/README.md](code/README.md) says exactly what was and was not tested.

## How this module is graded

No scores. The module is done when all of these are in `build-record/space-3/`, each with its evidence:

1. **Link budget.** `link-budget.md` with four links, your predicted and measured Wi-Fi drop from 1 m to 8 m in dB, and a measured value added to each row as the module goes on.
2. **Settings record.** `mesh-settings.md`: three nodes on region US with the same preset, each with its FCC ID and firmware version, and no key, URL or PIN in it.
3. **Range walk.** `mesh-range-walk.md`: prediction, mean RSSI, mean SNR and delivered count at each mark, the dB cost of lowering the pole, and your measured Bluetooth reach.
4. **Relay proven.** `mesh-three-node-line.md`: direct 0 of 6, relayed 5 or more of 6 with the relay's byte in the log, muted 0 of 6, and a traceroute listing A, M, B.
5. **Faults found.** `mesh-fault-hunt.md`: one known fault, two described, two blind, each with the evidence that came before the settings were read.
6. **Pass plan.** `pass-plan.md`: three or more passes above 30 degrees from elements under 7 days old, the status check, and the predictions for your chosen pass.
7. **First pass.** `first-pass.md`: the signal detected for a minute or more, within 3 minutes of the predicted time and 5 kHz of the nominal frequency.
8. **Reception report.** `satellite-reception-report.md`: frames decoded and an image with a feature you can name, and the predicted against measured table. If no pass has decoded, three documented attempts and a plain statement that the decode is still open.

## Why this matters for the work you want

- **A&P study.** The FAA's Aviation Mechanic Airman Certification Standards (FAA-S-ACS-1, dated November 1, 2021, read on faa.gov on 2026-12-08) has an Airframe subject called **Communication and Navigation Systems**. Its knowledge items include "Radio operating principles", "Radio components", antenna identification and mounting, and "Very high frequency (VHF), high frequency (HF), and SATCOM systems". Its skill items include "Inspect a coaxial cable installation for security" and "Locate and explain the installation procedures for antennas, including mounting and coaxial connections". This module gives you the principles behind those items and a first antenna and coax installation of your own. It is not A&P training and earns no credit toward the certificate.
- **Satellite operations and ground stations.** NASA's Near Space Network and Deep Space Network pages describe the work in the terms you use here: antennas, relay satellites, contact with a spacecraft while it is above the horizon. A pass plan, a link budget and a predicted against measured report are the working documents of that job at any scale.
- **Radio frequency test.** Every spacecraft radio is tested on the ground against its link budget before launch. Measuring a level, comparing it with the predicted line, and explaining the gap in dB is the habit that work rests on. You do it four times in this module.
- **What this module does not claim.** It cannot promise a job, and a hobby reception is not flight hardware experience. What you leave with is a report you can show: a real signal from orbit, predicted, received, decoded and measured by you.

## Other files

- [parts.md](parts.md): what to buy, with every price marked as an estimate.
- [PHOTOS-NEEDED.md](PHOTOS-NEEDED.md): the photos to take for the build record.
- [TO-VERIFY.md](TO-VERIFY.md): what was read at its source on 2026-12-08 and what is still open, with the lesson step that covers each open item.
- [quiz-area.json](quiz-area.json): the placement questions for this module, for the course site.
