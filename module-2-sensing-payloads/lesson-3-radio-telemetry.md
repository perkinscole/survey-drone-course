# Module 2, Lesson 3: Radio telemetry, receiving signals from wildlife tags

**Goal:** measure how radio signal strength falls with distance and antenna direction using the aircraft's own telemetry radio, understand how wildlife tags are tracked, and place the aircraft's antennas so they do not block each other.

**Serves:** MR-6 (the GPS must hear its satellites), MR-9 (aircraft in sight and under control), MR-11 (Remote ID broadcasting). It also prepares the "tag telemetry receiver" row of the "If the mission changes" table in MISSION.md.

**You need:**

- The aircraft, props off, payload plate fitted (Build Session A), charged battery
- SiK radio pair: one on the aircraft (W7), one on the laptop's USB port, **both with antennas screwed on**
- ExpressLRS receiver (W8) and transmitter, Remote ID module
- Laptop with the ground station
- 30 m tape or measuring wheel, masking tape or cones, an open space at least 35 m long
- Ruler, your Module 1 drawing

> **Safety check.** Do the power check in [SAFETY.md](../SAFETY.md) before connecting a battery. Props off.

**Radio rules for today.** Never power a SiK radio without its antenna: it can damage the radio. Leave every radio's power, frequency and region settings as shipped. Nothing in this lesson transmits on wildlife tag frequencies. Tags are licensed to the researchers who fit them, and you only ever listen.

## 1. On the job (3 min)

A field team loses its telemetry link 150 m out, over water, on every flight. The radios are fine. The aircraft's antenna was zip-tied flat against a carbon fiber plate, which blocks radio the way a metal sheet does, and the ground antenna was pointed at the aircraft like a wand, which is its weakest direction. The fix cost nothing. Finding it took a table of signal readings like the one you make today.

## 2. Concept (12 min)

Every radio link is a transmitter, a receiver, and whatever is between them. The receiver reports **RSSI** (received signal strength indication), a number that rises with signal power. It also sees **noise**: radio energy from everything else, including your own electronics. The link works while the signal stands clear of the noise. The gap between them is the **fade margin**.

![Signal against distance and direction](diagrams/l3-concept-signal-distance.svg)

**Distance.** In open space, doubling the distance cuts received power to a quarter. Engineers count this in decibels (dB): a quarter of the power is 6 dB less. So each doubling costs about 6 dB, and each 6 dB of spare margin doubles your range.

**Direction.** A straight wire antenna radiates well out to its sides and badly off its ends. Two such antennas work best side by side and parallel. Tip to tip is the worst case.

**Size.** Antennas are sized to the wavelength, which in meters is 300 divided by the frequency in megahertz. At 915 MHz that is 33 cm. At 2400 MHz it is 12.5 cm.

**Blocking.** Carbon fiber, metal, batteries and water all block or reflect radio. An antenna behind a carbon plate is in its shadow.

**Wildlife tags** use the same physics. A VHF (very high frequency) tag is a tiny transmitter on a collar or glued to an animal. It sends a short pulse about once a second on one fixed frequency, for months, on a coin cell. In the United States the rule that sets aside frequencies for this, 47 CFR 90.248, lists 40.66 to 40.70 MHz and 216 to 220 MHz. Other countries use other bands.

To find a tag you use a **directional antenna**, usually a Yagi: a boom with a row of rods that hears best along the boom. You turn until the pulse is loudest, and the boom points at the animal. That gives a bearing, a direction line on the map. A second bearing from another place crosses the first near the animal. This is direction finding.

An aircraft can do it faster. It climbs above the trees, turns slowly through a full circle, and logs signal strength against heading. The payload would be a receiver, a directional antenna and a logger, and at 216 MHz the antenna rods are about 70 cm long, wider than this aircraft.

**Picture it.** Shine a flashlight at a wall in a dim room, then step back to twice the distance. The lit patch is twice as wide and twice as tall, so the same light is spread over four times the area and any one spot gets a quarter of it. The flashlight is the transmitter, a card held in the beam is the receiving antenna, the brightness on the card is the RSSI, and the room light is the noise. That quarter is the 6 dB lost for each doubling, and you can pick out the spot only while it is brighter than the room light, which is the fade margin. Where the picture breaks: a flashlight has a reflector that makes a narrow beam, while a straight wire antenna radiates in a ring out to its sides and badly off its ends, and the quarter rule holds only in open space.

## 3. Bench demo (20 min)

### Stage 1: every radio on the aircraft (5 min)

![Radios on the aircraft](diagrams/l3-bench-radio-links.svg)

Copy this table into `build-record/parts/radio-inventory.md` and fill in the empty columns. Work out each wavelength yourself.

| Radio | Wire | Frequency | Wavelength | Sends, receives or both | Antenna type and where it is now |
| --- | --- | --- | --- | --- | --- |
| SiK telemetry | W7 | 915 MHz | | | |
| ExpressLRS receiver | W8 | 2400 MHz | | | |
| M10 GPS | W6 | 1575 MHz | | | |
| Remote ID module | none | 2400 MHz (Bluetooth or Wi-Fi) | | | |
| Pi 4 Wi-Fi and Bluetooth | none | 2400 and 5000 MHz | | | |

### Stage 2: signal strength against distance and direction (15 min)

![Range and orientation test](diagrams/l3-bench-rssi-range.svg)

1. Outdoors, put the aircraft on a box about half a meter high. Lay the tape from it and mark 1, 2, 4, 8, 16 and 32 m.
2. Power check. Connect the battery. Plug the ground radio into the laptop and connect the ground station through it (the kit pair is set to 57600 baud). Look at the green light on each radio first: Holybro's page says solid green means the two radios are linked, and blinking green means still searching.
3. In the list of live values find `rssi`, `remrssi`, `noise` and `remnoise`. `rssi` is what the laptop's radio hears. `remrssi` is what the aircraft's radio hears. They are in the radio's own units, not decibels.
4. **Predict** the reading at 2, 4, 8, 16 and 32 m from your 1 m reading (part 5 tells you how). Write the predictions in the table before you walk.
5. Hold the laptop radio at the same height as the aircraft's, antenna upright. At each mark, wait 10 seconds and write down all four values.
6. At the 8 m mark, try the three antenna positions in the diagram: upright, lying flat, tip pointing at the aircraft. Write down `rssi` for each.
7. Still at 8 m, stand so your body is between the two radios. Write it down.

| Distance | Predicted `rssi` | `rssi` | `remrssi` | `noise` | `remnoise` |
| --- | --- | --- | --- | --- | --- |
| 1 m | (measured) | | | | |
| 2 m | | | | | |
| 4 m | | | | | |
| 8 m | | | | | |
| 16 m | | | | | |
| 32 m | | | | | |

Save the table as `build-record/test-cards/sik-range-table.md`.

## 4. Build task (35 min)

### Step 1: place the antennas (15 min)

![Antenna placement](diagrams/l3-build-antenna-placement.svg)

Rules, in order of priority:

1. **GPS first.** Its signal is the weakest on board. The mast keeps it at the highest point with a clear view of the whole sky. Nothing goes above it.
2. **Camera and Pi away from the GPS.** Raspberry Pi's own documentation notes evidence that the Camera Module 3 can emit interference near the GPS frequency. Keep the camera, the ribbon W4 and the Pi under the frame plates, with the plates between them and the GPS.
3. **SiK antenna** hanging straight down below the plates, at the rear, clear of the landing legs. The laptop will be below and to the side of the aircraft in flight, which is the antenna's strong direction.
4. **ExpressLRS antenna** at the other rear corner, below the plates, at least 10 cm from the SiK antenna and not lying parallel against it.
5. **Remote ID module** on top, where its own GPS sees the sky and its broadcast is not shadowed by the battery. Not touching the M10 mast.
6. No antenna lies flat against carbon fiber, the battery or a motor wire.

Fix each antenna with a zip tie or tape for now. Module 3 gives them proper mounts.

On your drawing, add a top view with each antenna, and write these three measured distances in millimeters: GPS to camera, GPS to Remote ID module, SiK antenna to ExpressLRS antenna.

### Step 2: does the payload deafen the GPS or the radio? (15 min)

1. Outdoors, aircraft on its box, battery on, ground station connected through the SiK radio from 5 m away. ExpressLRS transmitter on. Remote ID module on.
2. **Payload off:** unplug P-PI from the Pi (battery off while you do it). Power up, wait 3 minutes after the 3D fix. Write down satellites, HDOP, `noise` and `remnoise`.
3. **Payload on:** battery off, plug P-PI back in, power up. On the Pi run a photo every 2 seconds:

```
cd ~/survey-drone-course/module-2-sensing-payloads/code/payload_logger
python3 tools/still.py -o /tmp/emi.jpg --exposure-us 2000 --count 60 --interval 2
```

   Wait 3 minutes. Write down the same four values.
4. Compare.

| Reading | Payload off | Payload on | Change |
| --- | --- | --- | --- |
| Satellites | | | |
| HDOP | | | |
| `noise` (laptop radio) | | | |
| `remnoise` (aircraft radio) | | | |

If the satellite count drops by more than 2 or `remnoise` rises by more than 10, move the camera ribbon and the Pi further from the GPS mast and the SiK radio, and repeat.

### Step 3: what a tag receiver would cost this aircraft (5 min)

In `build-record/mission/payload-trade.md`, under the thermal table from Lesson 2, add a short section "Tag receiver". Answer from today's numbers:

1. Rod length for a 216 MHz antenna (half a wavelength), against the 500 mm frame.
2. Which of today's readings tells you how noisy this aircraft is for a receiver, and what it was.
3. Which three columns of the payload logger's CSV you would keep, and the one you would add.

### Definition of done

- The range table is complete, with predictions written before measurements.
- At 1 m, `rssi` and `remrssi` are both **over 190**. ArduPilot's SiK radio page gives this as the reading a healthy pair should show at one meter.
- The drawing shows every antenna and the three distances.
- With the payload on, the satellite count changes by **2 or fewer** and `remnoise` by **10 counts or fewer** against payload off.
- The radio inventory and the tag receiver section are in the build record.

## 5. Predict and explain (10 min)

Two rules from ArduPilot's SiK radio documentation make the prediction possible:

- signal in dBm is about RSSI / 1.9 - 127, so 1 dB is about 1.9 RSSI units
- fade margin in dB is about (`rssi` - `noise`) / 2

From the first rule and "6 dB per doubling", work out how many RSSI units you expect to lose at each doubling of distance. Fill in the predicted column from your 1 m reading before walking.

After measuring:

1. Where did the readings leave the prediction, and what near the path could explain it?
2. From the 32 m row, work out the fade margin. Each 6 dB doubles the range. How far could the link reach? A 6 hectare site, flown as two 3 hectare flights (MR-4), can be 300 m across. Is that inside your estimate?
3. Which antenna position at 8 m was worst, and by how many dB?

Then explain the aircraft's radio layout aloud, antenna by antenna. Use the tutor prompt in [tutor/lesson-3.md](tutor/lesson-3.md).

## 6. Industry note (5 min)

Airborne equipment is tested for **electromagnetic compatibility**: it must not emit radio energy that upsets other equipment, and must keep working when other equipment emits. For civil aircraft the test methods are in RTCA DO-160, Environmental Conditions and Test Procedures for Airborne Equipment, which has sections on radio frequency emission and susceptibility. Antenna positions are fixed on a drawing and changed only through a reviewed change.

One way it could be better: the formal test comes late, in a chamber, on finished equipment, and a failure then is expensive. A cheap on and off comparison like your Step 2, repeated every time something is added to the aircraft, finds most interference on the day it is introduced. Run it again when the pod replaces the temporary plate in Module 3.

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): the 1 m and 32 m readings, and whether the payload changed the noise. One photo: the aircraft from above with every antenna visible.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [ArduPilot: SiK Telemetry Radio](https://ardupilot.org/copter/docs/common-sik-telemetry-radio.html) (one meter test, over 190, do not run without an antenna, transmit power up to 20 dBm, typical range)
- [ArduPilot: SiK Radio advanced configuration](https://ardupilot.org/copter/docs/common-3dr-radio-advanced-configuration-and-technical-information.html) (`rssi`, `remrssi`, `noise`, `remnoise`, the dBm formula, fade margin, noise sources)
- [Holybro: SiK Telemetry Radio V3](https://docs.holybro.com/radio/sik-telemetry-radio-v3) and its [LED and connection page](https://docs.holybro.com/radio/sik-telemetry-radio-v3/led-and-connection) (57.6 kbps serial rate by default, 20 dBm for the 100 mW version, what the lights mean)
- [ArduPilot: Antenna design overview](https://ardupilot.org/copter/docs/common-antenna-design.html) (antenna patterns, Yagi)
- [ArduPilot: Pixhawk 6C](https://ardupilot.org/copter/docs/common-holybro-pixhawk6C.html) (CRSF and ExpressLRS receivers need a full serial port)
- [ArduPilot: Remote ID](https://ardupilot.org/copter/docs/common-remoteid.html) (Bluetooth and Wi-Fi broadcast)
- [Raspberry Pi: Camera Module 3](https://www.raspberrypi.com/documentation/accessories/camera-module-3.html) (note on possible interference with GPS L1 at 1575 MHz)
- [47 CFR 90.248, Wildlife and ocean buoy tracking](https://www.ecfr.gov/current/title-47/chapter-I/subchapter-D/part-90/subpart-J/section-90.248)
- [Wikipedia: Wildlife radio telemetry](https://en.wikipedia.org/wiki/Wildlife_radio_telemetry) (tags, Yagi antennas, direction finding)
- [FAA: Remote ID](https://www.faa.gov/uas/getting_started/remote_id)
- RTCA DO-160, Environmental Conditions and Test Procedures for Airborne Equipment (sold by [RTCA](https://www.rtca.org/))

The facts in this session were checked at their sources on 2026-12-06. What was confirmed and the few items still open are in [TO-VERIFY.md](TO-VERIFY.md).
