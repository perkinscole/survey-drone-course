# Module 9, Lesson 2: LoRa and Meshtastic

**Goal:** understand how LoRa trades data rate for range, then flash, configure and record three Meshtastic nodes and exchange a message and a position between them.

**Serves:** MR-9 and MR-11 (every transmitter you add stays legal and does not disturb the links the aircraft depends on). It builds the three nodes that the rest of the module tests.

**You need:**

- The three nodes from [parts.md](parts.md): two Heltec Mesh Node T114 boards with their antennas (Node A and Node B) and one SenseCAP Card Tracker T1000-E with its magnetic USB cable (Node M)
- A USB-C **data** cable, a USB power bank or phone charger, the laptop
- Python 3 on the laptop, Chrome or Edge if you need to flash firmware
- Masking tape and a marker for labels, tape measure
- A map viewer that shows coordinates, as in Module 2 Build Session B

No aircraft battery is used today. The T1000-E has a small built-in lithium cell: charge it from USB on a surface that does not burn, and stop using it if the case swells.

**Radio rules for this module.** Read them once now. They apply to every session.

- These nodes are **unlicensed radios under FCC Part 15, in the 902 to 928 MHz band**. That is the same band and the same rule part as the SiK telemetry radio.
- 47 CFR 15.247 limits a digitally modulated transmitter in this band to **1 watt (30 dBm) of conducted output power, with an antenna gain of 6 dBi or less**. Section 15.203 says a device is to be used with the antenna supplied for it. Section 15.5 says you must cause no harmful interference and must accept interference from others.
- So, on every node: region **`US`**, the **antenna it came with**, `lora.tx_power` at **0 (the firmware's default) or a lower number**, no amplifier, no licensed (ham) mode, no frequency override.
- **Read the FCC ID** printed on each board, its shield can or its box, and write it in your settings record. The course could not check any board's certification. If a board carries no FCC ID, ask the seller before you transmit with it.
- **Antenna on before power, every time.** The Meshtastic documentation warns that transmitting with no antenna can reflect the signal back and damage the radio.
- Your nodes use a private channel with its own key, so your positions are not published to strangers. The mesh carries your own equipment's positions and nobody else's.

## 1. On the job (3 min)

A field crew needs to know that a sensor two kilometers down a river is still alive. A phone has no signal there, and a satellite modem costs more per month than the sensor. A LoRa radio the size of a matchbox, sending a few bytes every few minutes, does the job on a small battery. The same crew then tries to send a photo through it and waits six hours. Knowing what a link is for, and what it is not for, is most of radio engineering.

## 2. Concept (12 min)

**LoRa** (long range) is a way of putting data on a radio wave, made by Semtech. It is built for one trade: very little data, sent over a long distance, on very little power.

![Chirps and spreading factor](diagrams/l2-concept-chirp-spreading-factor.svg)

**Chirps.** Most radios send a symbol as a brief tone. LoRa sends each symbol as a **chirp**: a tone that sweeps across the whole channel. The point in the channel where the sweep starts is the data. A receiver that knows the sweep can add up the energy of the whole chirp, and so pick out a signal that is **weaker than the background noise**.

**Spreading factor (SF)** is how long each chirp lasts. One step up in SF doubles the length of every chirp. Per the Meshtastic documentation, each step **doubles the airtime** and adds **about 2.5 dB** of link budget.

**Bandwidth** is how wide the channel is. Doubling it halves the airtime and costs almost 3 dB.

**Coding rate** is how many spare bits are added for error correction. 4/5 adds a quarter. 4/8 doubles the data.

**Airtime** is how long one packet occupies the channel. It is the scarce thing: while one node transmits, no other node nearby can use that frequency.

**Meshtastic** is open source software that turns a low cost LoRa board into a node of a text and position network, with no license and no phone network. It offers nine **presets**, each a fixed choice of the three settings:

| Preset | SF | Bandwidth | Data rate | Link budget |
| --- | --- | --- | --- | --- |
| Short Turbo | 7 | 500 kHz | 21.88 kbps | 140 dB |
| Short Fast | 7 | 250 kHz | 10.94 kbps | 143 dB |
| **Long Fast (default)** | 11 | 250 kHz | 1.07 kbps | 153 dB |
| Long Moderate | 11 | 125 kHz | 0.34 kbps | 156 dB |

The link budget column assumes 22 dBm of transmit power and 0 dBi antennas. Take the 22 away and you have the sensitivity from Lesson 1: -131 dBm for Long Fast.

**Nodes hear each other only if region and preset match.** The region sets the legal band. A node whose region is unset does not transmit at all.

**Picture it.** Think of a crowded, noisy room where a friend signals you with a slide whistle, always the same rising sweep. A short peep is lost in the noise, but a long sweep whose shape you already know can be followed from start to end, and the crowd's noise has no such shape. The crowd is the background noise, the sweep is the chirp, and the note the sweep starts on is the data. Make each sweep twice as long (one step up in spreading factor) and you can pick it out from a little farther away, but each message takes twice as long, and while your friend is whistling nobody else in the room can use a whistle, which is airtime. Where the picture breaks: your ear follows the sweep only roughly, while a LoRa receiver compares the incoming signal with the exact known sweep and adds up the whole chirp, which is how it decodes a signal weaker than the noise, and the room cannot give you the figure of about 2.5 dB per step.

## 3. Bench demo (20 min)

### First connection to one node

You already fly one LoRa radio: the ExpressLRS control link uses LoRa modulation at 2400 MHz, set up for speed and not for reach. Today's radios make the opposite choice.

![First connection](diagrams/l2-bench-first-connection.svg)

1. Install the command line tool in its own environment:

```
python3 -m venv ~/mesh-venv
. ~/mesh-venv/bin/activate
pip install "meshtastic[cli]" pytest
meshtastic --version
```

   Use this environment for every command in the module. On Windows the second line is `%USERPROFILE%\mesh-venv\Scripts\activate`.

2. Take one T114. Label it **A**. Press its antenna's small round connector straight down onto the board's LoRa socket until it clicks. Do not twist it. **Antenna first, then power.**
3. Read the board: the FCC ID, and the frequency marking (it must say 902 to 928 MHz or 915 MHz). Write both down.
4. Connect it to the laptop with the USB-C data cable.
5. **Predict:** what will the region read on a node nobody has configured, and will it be transmitting?
6. Read it:

```
meshtastic --info
```

   Find three things in the output: the firmware version and hardware model in the metadata block, the node's own id (written like `!a1b2c3d4`), and the LoRa region.

   If the tool cannot open the port on Linux, the documentation's fix is to add yourself to the group that owns it: `sudo usermod -a -G dialout $USER`, then log out and in.

7. **Firmware.** If the version is older than 2.6, or the three nodes will not all be on the same release, flash the current stable release. Open [flasher.meshtastic.org](https://flasher.meshtastic.org) in Chrome or Edge, choose the board, and follow it. The manual way for these boards is in the documentation: double-press the T114's reset button, a USB drive appears, and you copy the `firmware-heltec-mesh-node-t114-...uf2` file onto it. For the T1000-E, connect it and run `meshtastic --enter-dfu`, then copy `firmware-tracker-t1000-e-...uf2`.
8. Set the region and the preset, then read them back:

```
meshtastic --set lora.region US --set lora.modem_preset LONG_FAST --set lora.hop_limit 3
meshtastic --get lora
```

   The documentation notes that a US node whose region is first set from its own screen starts on Long Turbo, which cannot hear Long Fast. Setting the preset by name avoids that.

## 4. Build task (35 min)

![Settings across three nodes](diagrams/l2-build-three-node-settings.svg)

Label the second T114 **B** and the T1000-E **M**. Keep the `meshtastic --set` commands to one settings group per command (`lora`, `device`), as below. The tool's own help says mixing groups in one command is less reliable.

### Step 1: finish Node A (8 min)

```
meshtastic --set-owner "Survey A" --set-owner-short SVA
meshtastic --set device.role CLIENT --set device.rebroadcast_mode LOCAL_ONLY
meshtastic --ch-index 0 --ch-set name reedmesh --ch-set psk random
meshtastic --ch-index 0 --ch-set module_settings.position_precision 32
meshtastic --info
```

- `CLIENT` is the role the documentation recommends for almost every node. Lesson 3 explains why.
- `LOCAL_ONLY` makes the node repeat only packets from your own channels, so it spends no airtime on strangers' traffic.
- `psk random` gives the channel a new random 256 bit key. Position precision 32 sends full precision, which the firmware allows only on a channel with a private key.
- The last command prints a line starting **`Primary channel URL: https://meshtastic.org/e/#`**. That URL holds the channel name, the key and the LoRa settings. **Treat it like a password.** Copy it into a private file, not into your build record.

### Step 2: Node B and Node M (10 min)

For each: antenna on (B), plug in, then:

```
meshtastic --set-owner "Survey B" --set-owner-short SVB
meshtastic --seturl "PASTE-THE-URL-FROM-NODE-A"
meshtastic --set device.role CLIENT --set device.rebroadcast_mode LOCAL_ONLY
meshtastic --get lora
```

Use `Survey M` and `SVM` for the T1000-E, on its magnetic cable. Check that `--get lora` shows region `US`, the same preset and hop limit 3 on all three. Write down each node's `!` id.

### Step 3: positions (5 min)

A and B have no GPS. Give each the coordinates of where it sits today, read from the map viewer to six decimal places, with the height above sea level the map gives:

```
meshtastic --setlat 42.000000 --setlon -71.000000 --setalt 40
```

Those numbers are placeholders. Use your own. Node M has its own GPS: put it on an outside windowsill until it has a position.

### Step 4: exchange a message and a position (7 min)

Node A on the laptop. Nodes B and M powered, 4 m away, antennas upright.

```
meshtastic --nodes
meshtastic --sendtext "A to B, test 1" --dest '!B-ID' --ack
meshtastic --sendtext "A to M, test 1" --dest '!M-ID' --ack
meshtastic --request-position --dest '!M-ID'
```

The node table should list B and M, each with a latitude, a longitude and an SNR. Each `--sendtext` should end with **`Received an ACK.`** If it says `Received an implicit ACK`, the destination did not confirm: check that the channel URL went in.

Now the calibration this module's measurements rest on. **Predict the received level at 4 m first** (part 5), then:

```
cd module-9-radio-mesh/code
python3 tools/mesh_logger.py --probe '!B-ID' --label bench4m --count 5 --interval 15
python3 tools/mesh_logger.py --probe '!M-ID' --label bench4m --count 5 --interval 15
```

Each run sends 5 numbered direct messages and writes one row per probe to `probes.csv`.

### Step 5: record the settings (5 min)

1. Save each node's full configuration to a private folder outside the repository: `meshtastic --export-config > ~/mesh-private/node-A.yaml`. These files hold your channel key.
2. In the same folder write `mesh-baseline.json`, which Build Session B needs:

```
{"preset": "LONG_FAST",
 "channel_url": "PASTE-THE-URL",
 "nodes": {"A": {"role": "CLIENT"}, "B": {"role": "CLIENT"}, "M": {"role": "CLIENT"}}}
```

3. In `build-record/parameters/mesh-settings.md` write a table with **no key and no URL in it**: for each node its label, board, FCC ID, `!` id, firmware version, region, preset, hop limit, role, and where its position comes from.
4. Set `PRESET = "LONG_FAST"` in `code/meshlab/my_site.py`.

### Definition of done

- `meshtastic --get lora` shows **region US** and the **same preset** on all three nodes, and each board's FCC ID is in the settings table.
- `--sendtext ... --ack` from A returns **`Received an ACK.`** from B and from M.
- `meshtastic --nodes` on A lists B and M, **each with a position**.
- Both bench probe runs show **5 of 5 with result `ack`** and `ack_hops` 0.
- The settings table, the three exported files and `mesh-baseline.json` exist, and the key is in none of the files inside the repository.

## 5. Predict and explain (10 min)

**Prediction 1, before step 5 of the bench demo.** Region on an unconfigured node, and whether it transmits.

**Prediction 2, before the probes in Step 4.** The level at which Node A should hear Node B at 4 m. Use the Lesson 1 line: transmit power, plus gains, minus free space loss at 4 m. Take 0 dBi for both antennas, and take the transmit power from the board maker's data sheet (write down where you read it). Free space loss at 4 m is 32 dB plus two doublings.

After measuring:

1. Compare the mean `ack_rssi_dbm` for B with your prediction. The gap is mostly the two small antennas. Write it in `link-budget.md` as "antenna and board loss, T114 to T114".
2. Do the same for M. Its antenna is inside a sealed card. Is its gap larger? By how much?
3. Run `python3 tools/airtime.py --bytes 14` and read the Long Fast row. How long was "A to B, test 1" on the air? How many of those per minute would fill 10% of the channel?

Then explain aloud what would change, and what you would gain and lose, if you set all three nodes to Short Fast. Use the tutor prompt in [tutor/lesson-2.md](tutor/lesson-2.md).

## 6. Industry note (5 min)

Aircraft and spacecraft programs keep radio settings under **configuration control**: frequency, power, modulation and keys are listed in a controlled document, changed only by a recorded change, and checked against the equipment before every campaign. Unlicensed equipment in the United States carries an FCC ID that ties the exact hardware to a test report anyone can look up.

One way it could be better: settings records usually list what was intended. Yours is exported from the device itself, so it lists what is true. The step to add is a diff: before each field day, export again and compare with the saved file. A one line difference in a preset is the most common reason two nodes that worked last week are deaf to each other today.

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): firmware version, preset, and predicted against measured level at 4 m for B and for M. One photo: the three labeled nodes with antennas on.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [Meshtastic: Radio Settings](https://github.com/meshtastic/meshtastic/blob/master/docs/about/overview/radio-settings.mdx) (US band 902 to 928 MHz, what spreading factor, bandwidth and coding rate cost, the nine presets and their link budgets)
- [Meshtastic: LoRa configuration](https://github.com/meshtastic/meshtastic/blob/master/docs/configuration/radio/lora.mdx) (region must be set and an unset node does not transmit, presets must match, hop limit default 3 and maximum 7, transmit power 0 means the default, the Long Turbo note, command line examples)
- [Meshtastic: Device configuration](https://github.com/meshtastic/meshtastic/blob/master/docs/configuration/radio/device.mdx) and [Configuration tips](https://github.com/meshtastic/meshtastic/blob/master/docs/configuration/tips.mdx) (roles, rebroadcast modes, the advice to stay on `CLIENT`)
- [Meshtastic: Channel configuration](https://github.com/meshtastic/meshtastic/blob/master/docs/configuration/radio/channels.mdx) and [Encryption](https://github.com/meshtastic/meshtastic/blob/master/docs/about/overview/encryption/index.mdx) (channel name and key, the published default key, position precision)
- [Meshtastic: Python CLI installation](https://github.com/meshtastic/meshtastic/blob/master/docs/software/python-cli/installation.mdx) and [usage](https://github.com/meshtastic/meshtastic/blob/master/docs/software/python-cli/usage.mdx) (`pip install "meshtastic[cli]"`, `--set`, `--ch-set`, `--setlat`), and the [Serial module page](https://github.com/meshtastic/meshtastic/blob/master/docs/configuration/module/serial.mdx) (the `dialout` group fix for a permission error)
- [meshtastic on PyPI](https://pypi.org/project/meshtastic/) and its [source](https://github.com/meshtastic/python) (version 2.7.11 read on 2026-12-07: `--seturl`, `--export-config`, `--sendtext`, `--ack`, the two ACK messages)
- [Meshtastic: Heltec Mesh Node T114](https://github.com/meshtastic/meshtastic/blob/master/docs/hardware/devices/heltec-automation/mesh-node/index.mdx) and [SenseCAP Card Tracker T1000-E](https://github.com/meshtastic/meshtastic/blob/master/docs/hardware/devices/seeed-studio/sensecap/card-tracker.mdx) (chips, connectors, flashing)
- [Meshtastic: Drag and drop firmware updates](https://github.com/meshtastic/meshtastic/blob/master/docs/getting-started/flashing-firmware/nrf52/drag-n-drop.mdx) and the [web flasher](https://flasher.meshtastic.org)
- [Meshtastic: LoRa antenna selection](https://github.com/meshtastic/meshtastic/blob/master/docs/hardware/antennas/lora-antennas.mdx) (do not transmit without an antenna)
- [47 CFR 15.247](https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15/subpart-C/section-15.247), [15.203](https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15/subpart-C/section-15.203) and [15.5](https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15/subpart-A/section-15.5), read through the eCFR as of 2026-12-03
- [ExpressLRS](https://github.com/ExpressLRS/ExpressLRS) (its README states that it uses LoRa modulation on Semtech hardware)

What was confirmed at a source and what is still open is in [TO-VERIFY.md](TO-VERIFY.md). No command in this lesson has been run on a real node.
