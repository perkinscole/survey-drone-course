# Space 3, Lesson 2: Short range digital links: Bluetooth and Meshtastic

**Goal:** understand why one small board carries two very different radios, then flash and configure two Meshtastic nodes, exchange a message and a position, and log signal level against distance on a short walk.

**Serves:** the first half of the module's goal: a small working radio network you built and measured. It also gives you two radios whose link budgets you can check with your own numbers.

**You need:**

- Two Heltec Mesh Node T114 boards with their antennas, from [parts.md](parts.md). Label them **A** and **B**
- A USB-C **data** cable, a USB power bank, the laptop
- Python 3 on the laptop. Chrome or Edge if you need to flash firmware
- A phone with Bluetooth and the Meshtastic app (Android or Apple)
- Masking tape and a marker, tape measure, a pole or broom handle about 2 m long
- A straight path you may walk for 200 to 400 m: a field edge, a quiet road, a park
- A map viewer that shows coordinates

**Radio rules for this module.** Read them once now. They apply to every session with a Meshtastic node.

- These nodes are **unlicensed radios under FCC Part 15, in the 902 to 928 MHz band**.
- 47 CFR 15.247 limits a digitally modulated transmitter in this band to **1 watt (30 dBm) of conducted output power, with an antenna gain of 6 dBi or less**. Section 15.203 says a device is to be used with the antenna supplied for it. Section 15.5 says you must cause no harmful interference and must accept interference from others.
- So, on every node: region **`US`**, the **antenna it came with**, `lora.tx_power` at **0 (the firmware's default) or a lower number**, no amplifier, no licensed (ham) mode, no frequency override.
- **Read the FCC ID** printed on each board, its shield can or its box, and write it in your settings record. The course could not check any board's certification. If a board carries no FCC ID, ask the seller before you transmit with it.
- **Antenna on before power, every time.** The Meshtastic documentation warns that transmitting with no antenna can reflect the signal back and damage the radio.
- Your nodes use a private channel with its own key. The mesh carries your own equipment's positions and nobody else's. It is not used to track people.

## 1. On the job (3 min)

A team building a small satellite must pick a radio for the technician's handheld test set and another for the downlink. The first has to move megabytes across a workbench. The second has to move a few hundred bytes across 2,000 km on two watts. Nobody uses one radio for both. Knowing what a link is for, and what it is not for, is most of radio engineering, and your Meshtastic node shows both choices on one board.

## 2. Concept (12 min)

![Two radios in one node](diagrams/l2-concept-ble-and-lora.svg)

**Bluetooth Low Energy (BLE)** is the radio between your phone and the node. It works in the 2.4 GHz band, sends about a million bits per second, and uses about one milliwatt. It is made for the thing in your hand: fast, cheap in battery, and short.

**What limits it.** Speed costs sensitivity. A receiver taking a million bits each second has a millionth of a second to decide each bit, so it needs a strong signal: about -95 dBm. Run Lesson 1's line: 0 dBm out, 40 dB lost in the first meter at 2.4 GHz, so the budget is used up in tens of meters, less through a wall or a body.

**LoRa** (long range), made by Semtech, makes the opposite trade. It sends each symbol as a **chirp**: a tone that sweeps across the whole channel. Where the sweep starts is the data. A receiver that knows the sweep adds up the energy of the whole chirp, and so picks out a signal **weaker than the background noise**.

**The bit rate of LoRa** is:

**R = SF x (BW / 2^SF) x CR**

| Term | What it is | Unit | If it changes |
| --- | --- | --- | --- |
| R | data rate | bits per second | the answer |
| SF | spreading factor: bits carried by one chirp, 7 to 12 | a count | one step up about halves R, and adds about 2.5 dB of reach |
| BW | bandwidth: width of the channel | hertz | doubling it doubles R and costs almost 3 dB |
| BW / 2^SF | chirps per second | per second | |
| CR | coding rate: share of bits that are data, not error correction | a fraction, 4/5 by default | 4/8 halves R and survives more errors |

Sanity check, the default **Long Fast** preset: SF 11, BW 250,000 Hz, CR 4/5 gives 11 x 122 x 0.8 = **1,074 bits per second**, matching the documentation's 1.07 kbps. Its sensitivity is about -131 dBm: 36 dB better than Bluetooth, for a thousandth of the speed.

**Meshtastic** is open source software that turns a LoRa board into a node of a text and position network, with no license and no phone network. A **preset** is a fixed choice of SF, BW and CR.

**Nodes hear each other only if region and preset match.** A node whose region is unset does not transmit at all.

**Picture it.** In a crowded, noisy hall you talk fast in a normal voice to the person beside you: that is Bluetooth, a high rate that works only because the listener is close. To a friend at the far wall you cannot shout louder (the power limit), so you send one long rising whistle for each piece of the message, and the friend, who knows what that whistle sounds like, picks it out of the din. The length of each whistle is the spreading factor SF, and the range of pitch it sweeps is the bandwidth BW. Where the picture breaks: your ear cannot hear a whistle quieter than the crowd, but a LoRa receiver can decode a chirp well below the noise, because it adds up the whole sweep by arithmetic.

## 3. Bench demo (20 min)

### Stage 1: first connection by cable (10 min)

![First connection](diagrams/l2-bench-first-connection.svg)

1. Install the command line tool in its own environment:

```
python3 -m venv ~/mesh-venv
. ~/mesh-venv/bin/activate
pip install "meshtastic[cli]" pytest numpy
meshtastic --version
```

   Use this environment for every command in the module. On Windows the second line is `%USERPROFILE%\mesh-venv\Scripts\activate`.

2. Take the T114 labeled **A**. Press its antenna's small round connector straight down onto the board's LoRa socket until it clicks. Do not twist it. **Antenna first, then power.**
3. Read the board: the FCC ID, and the frequency marking (it must say 902 to 928 MHz or 915 MHz). Write both down.
4. Connect it to the laptop with the USB-C data cable.
5. **Predict:** what will the region read on a node nobody has configured, and will it be transmitting?
6. Read it:

```
meshtastic --info
```

   Find three things: the firmware version and hardware model, the node's own id (written like `!a1b2c3d4`), and the LoRa region. If the tool cannot open the port on Linux, the documentation's fix is `sudo usermod -a -G dialout $USER`, then log out and in.

7. **Firmware.** If the version is older than 2.6, or the two nodes are not on the same release, flash the current stable release with [flasher.meshtastic.org](https://flasher.meshtastic.org) in Chrome or Edge. The manual way: double-press the T114's reset button, a USB drive appears, and you copy the `firmware-heltec-mesh-node-t114-...uf2` file onto it.
8. Set the region and the preset, then read them back:

```
meshtastic --set lora.region US --set lora.modem_preset LONG_FAST --set lora.hop_limit 3
meshtastic --get lora
```

### Stage 2: the same node over Bluetooth (10 min)

![Chirps and spreading factor](diagrams/l2-bench-chirp-spreading-factor.svg)

1. The documentation says a node with no screen starts in `FIXED_PIN` pairing with the PIN **123456**, and one with a screen shows a random PIN. It also says to change the default. Set your own six digits, by cable:

```
meshtastic --set bluetooth.mode FIXED_PIN
meshtastic --set bluetooth.fixed_pin 482913
```

   Use your own number, not this one, and keep it out of the repository.

2. Unplug the node from the laptop and power it from the power bank. On the phone, open the Meshtastic app, find the node and pair with your PIN. Send the text "phone to A" on the primary channel. Nothing answers yet: Node B is not configured.
3. The laptop can use Bluetooth too. With the phone app closed (a node talks to one Bluetooth client at a time):

```
meshtastic --ble-scan
meshtastic --ble Meshtastic_1234 --info
```

   Use the name the scan printed.

4. **Predict, then test, the reach of Bluetooth.** Write how many meters you expect before the phone loses the node, with one interior wall in the way. Then walk away with the phone until the app shows the node as disconnected, and measure the distance.
5. Look at the diagram while you walk back. The node's other radio, with the same battery, is about to reach a hundred times further on a thousandth of the data rate.

## 4. Build task (35 min)

### Step 1: finish Node A (6 min)

By cable:

```
meshtastic --set-owner "Station A" --set-owner-short STA
meshtastic --set device.role CLIENT --set device.rebroadcast_mode LOCAL_ONLY
meshtastic --ch-index 0 --ch-set name homemesh --ch-set psk random
meshtastic --info
```

- `CLIENT` is the role the documentation recommends for almost every node. Build Session A explains why.
- `LOCAL_ONLY` makes the node repeat only packets from your own channels.
- `psk random` gives the channel a new random 256 bit key.
- The last command prints a line starting **`Primary channel URL: https://meshtastic.org/e/#`**. That URL holds the channel name, the key and the LoRa settings. **Treat it like a password.** Copy it into a private file outside the repository.

Keep each `--set` command to one settings group (`lora`, `device`, `bluetooth`). The tool's own help says mixing groups is less reliable.

### Step 2: Node B (6 min)

Antenna on, plug in, then:

```
meshtastic --set-owner "Station B" --set-owner-short STB
meshtastic --seturl "PASTE-THE-URL-FROM-NODE-A"
meshtastic --set device.role CLIENT --set device.rebroadcast_mode LOCAL_ONLY
meshtastic --get lora
```

Check that `--get lora` shows region `US`, the same preset and hop limit 3 on both. Write down each node's `!` id. Give each node the coordinates of your desk, read from the map viewer (the numbers below are placeholders):

```
meshtastic --setlat 42.000000 --setlon -71.000000 --setalt 40
```

### Step 3: a message, a position, and the 4 m calibration (8 min)

Node A on the laptop. Node B on the power bank, 4 m away, antennas upright.

```
meshtastic --nodes
meshtastic --sendtext "A to B, test 1" --dest '!B-ID' --ack
```

The node table should list B with a latitude, a longitude and an SNR. `--sendtext` should end with **`Received an ACK.`** If it says `Received an implicit ACK`, the destination did not confirm: check that the channel URL went in.

**Predict the received level at 4 m first** (part 5), then:

```
cd space-3-comms-satellites/code
python3 tools/mesh_logger.py --probe '!B-ID' --label bench4m --count 5 --interval 15
```

Each run sends numbered direct messages and writes one row per probe to `probes.csv`, with the level (RSSI, received signal strength indication, in dBm) and the SNR (signal to noise ratio, in dB) at which A heard B's acknowledgment.

### Step 4: record the settings (5 min)

1. Save each node's configuration to a private folder outside the repository: `meshtastic --export-config > ~/mesh-private/node-A.yaml`. These files hold your channel key.
2. In the same folder write `mesh-baseline.json`, which Build Session A needs. Add Node M to it then:

```
{"preset": "LONG_FAST",
 "channel_url": "PASTE-THE-URL",
 "nodes": {"A": {"role": "CLIENT"}, "B": {"role": "CLIENT"}}}
```

3. In `build-record/space-3/mesh-settings.md` write a table with **no key, no URL and no PIN in it**: for each node its label, board, FCC ID, `!` id, firmware version, region, preset, hop limit and role.
4. Set `PRESET = "LONG_FAST"` in `code/commslab/my_site.py`.

### Step 5: the range walk (10 min, or finish it at the start of Build Session A)

![Range walk](diagrams/l2-build-range-walk.svg)

Walk only where you are allowed to walk. Leave a card on the pole: "Radio range test. Back by (time)".

1. Fix Node B to the pole, **2.0 m** above the ground, on its power bank. Carry Node A on the laptop, antenna upright at a height you can repeat (the diagram assumes 1.3 m), your body not between the nodes.
2. Pick four marks from the diagram that your path allows, for example **25, 100, 200 and 400 m**. In `build-record/space-3/mesh-range-walk.md` write the best case for each before you walk:

```
python3 tools/link_budget.py --distance 100 --h-tx 2.0 --h-rx 1.3 --tx-dbm 22
```

3. At each mark, stop, face the pole and run (change `--label` to the distance):

```
python3 tools/mesh_logger.py --probe '!B-ID' --label 25 --count 4 --interval 15 --probes-out walk-2m.csv
```

4. Back at the pole, lower Node B to **0.3 m** and repeat the 100 m mark into `walk-0.3m.csv`. **Predict first:** going from 2.0 m to 0.3 m is a factor of 6.7 in height, and the flat ground model gives 6 dB for each doubling of one height.
5. Report:

```
python3 tools/range_report.py walk-2m.csv --h-base 2.0 --h-walker 1.3 --tx-dbm 22
```

   Copy the table into the test card. Put the 100 m level into the Meshtastic row of `link-budget.md`.

When SNR is well above 0, RSSI is the signal. When SNR falls to 0 or below, the signal is weaker than the noise and RSSI stops falling. **At the far marks, trust SNR and the delivery count, not RSSI.**

### Definition of done

- `meshtastic --get lora` shows **region US** and the **same preset** on both nodes, and each board's FCC ID is in the settings table.
- `--sendtext ... --ack` from A returns **`Received an ACK.`** from B, and `meshtastic --nodes` on A lists B **with a position**.
- The bench run shows **5 of 5 with result `ack`**.
- The phone has sent one message through Node A over Bluetooth, and your **measured Bluetooth reach in meters** is written next to your prediction.
- The range card has **mean RSSI, mean SNR and delivered count out of 4** at each mark you reached, and the measured dB change from lowering the pole.
- The key, the URL and the PIN are in no file inside the repository.

## 5. Predict and explain (10 min)

**Prediction 1.** Region on an unconfigured node, and whether it transmits.

**Prediction 2.** Bluetooth reach through one wall, in meters. Use the Lesson 1 line with 0 dBm, -95 dBm, 40 dB for the first meter and 6 dB per doubling, then take off what you think the wall and your body cost.

**Prediction 3.** The level at which Node A hears Node B at 4 m. Transmit power from the board maker's data sheet (write down where you read it), 0 dBi antennas, and free space loss at 4 m: 32 dB plus two doublings.

After measuring:

1. Compare the mean `ack_rssi_dbm` at 4 m with Prediction 3. The gap is mostly the two small antennas. Write it in `link-budget.md` as "antenna and board loss, T114 to T114".
2. Your Bluetooth link died at some tens of meters. Your LoRa link was still delivering at your farthest mark. Put a number on the difference using the two sensitivities and the two first-meter losses.
3. Run `python3 tools/airtime.py --bytes 14`. How long was "A to B, test 1" on the air on Long Fast? How long would a 2 megabyte photo take at 1,074 bits per second?

Then explain aloud what would change if you set both nodes to Short Fast. Use the tutor prompt in [tutor/lesson-2.md](tutor/lesson-2.md).

## 6. Industry note (5 min)

Spacecraft programs keep radio settings under **configuration control**: frequency, power, modulation and keys are listed in a controlled document, changed only by a recorded change, and checked against the equipment before every test. Unlicensed equipment in the United States carries an FCC ID that ties the exact hardware to a test report anyone can look up.

One way it could be better: settings records usually list what was intended. Yours is exported from the device itself, so it lists what is true. The step to add is a diff: before each session, export again and compare with the saved file. A one line difference in a preset is the most common reason two nodes that worked last week are deaf to each other today.

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): firmware version, preset, predicted against measured level at 4 m, Bluetooth reach, and the farthest mark with 4 of 4 delivered. One photo: the two labeled nodes with antennas on.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [Meshtastic: Radio Settings](https://github.com/meshtastic/meshtastic/blob/master/docs/about/overview/radio-settings.mdx) (US band 902 to 928 MHz, what spreading factor, bandwidth and coding rate cost, the presets, Long Fast at 1.07 kbps and 153 dB)
- [Meshtastic: LoRa configuration](https://github.com/meshtastic/meshtastic/blob/master/docs/configuration/radio/lora.mdx) (region unset means no transmission, presets must match, hop limit default 3 and maximum 7)
- [Meshtastic: Bluetooth settings](https://github.com/meshtastic/meshtastic/blob/master/docs/configuration/radio/bluetooth.mdx) (pairing modes, the default fixed PIN 123456 and the advice to change it, `bluetooth.mode`, `bluetooth.fixed_pin`)
- [Meshtastic: Python CLI usage](https://github.com/meshtastic/meshtastic/blob/master/docs/software/python-cli/usage.mdx) (`--ble-scan`, `--ble`, `--set`, `--ch-set`, `--setlat`) and [installation](https://github.com/meshtastic/meshtastic/blob/master/docs/software/python-cli/installation.mdx)
- [Meshtastic: Device configuration](https://github.com/meshtastic/meshtastic/blob/master/docs/configuration/radio/device.mdx) and [Channel configuration](https://github.com/meshtastic/meshtastic/blob/master/docs/configuration/radio/channels.mdx) (roles, rebroadcast modes, channel name and key)
- [Meshtastic: Heltec Mesh Node T114](https://github.com/meshtastic/meshtastic/blob/master/docs/hardware/devices/heltec-automation/mesh-node/index.mdx) (nRF52840 with Bluetooth, SX1262, flashing)
- [Meshtastic: LoRa antenna selection](https://github.com/meshtastic/meshtastic/blob/master/docs/hardware/antennas/lora-antennas.mdx) (do not transmit without an antenna)
- [meshtastic on PyPI](https://pypi.org/project/meshtastic/) and its [source](https://github.com/meshtastic/python) (`--seturl`, `--export-config`, `--sendtext`, `--ack`, the two ACK messages)
- [47 CFR 15.247](https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15/subpart-C/section-15.247), [15.203](https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15/subpart-C/section-15.203) and [15.5](https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15/subpart-A/section-15.5), read through the eCFR

The Bluetooth figures in the Concept (2.4 GHz, about a million bits per second, about 1 mW, about -95 dBm) are typical values stated from general knowledge, not read from the Bluetooth specification or the chip maker's sheet. What was confirmed at a source and what is still open is in [TO-VERIFY.md](TO-VERIFY.md). No command in this lesson has been run on a real node.
