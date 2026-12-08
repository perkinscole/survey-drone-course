# Module 9, Lesson 1: Radio fundamentals and the link budget

**Goal:** work out, in decibels, whether a radio link will work before you build it, and check the arithmetic against the telemetry radio already on the aircraft.

**Serves:** MR-9 (aircraft in sight and under control, which needs every link to have margin) and MR-11 (Remote ID broadcasting). It also prepares the new capability of this module: a mesh network that reports survey progress from the air.

**You need:**

- The aircraft, props off, charged battery, both SiK radios with antennas screwed on
- Laptop with the ground station, and Python 3 with `pytest`
- Your Module 2 Lesson 3 records: `build-record/parts/radio-inventory.md` and `build-record/test-cards/sik-range-table.md`
- Tape measure, masking tape, an open space 10 m long, a box about half a meter high
- This module's [code/](code/README.md) folder

> **Safety check.** Do the power check in [SAFETY.md](../SAFETY.md) before connecting a battery. Props off.

**Radio rules for today.** The same as Module 2 Lesson 3. Never power a SiK radio without its antenna. Leave every radio's power, frequency and region settings as shipped.

## 1. On the job (3 min)

A team plans a relay for a river survey and argues for a week about which radio "has enough range". Range is not a property of a radio. It is the result of a sum: power out, antennas, distance, what is in the way, and how weak a signal the receiver can still decode. The engineer who writes that sum down as a table ends the argument in ten minutes, and can say which single change buys the most. That table is a link budget.

## 2. Concept (12 min)

**Frequency and wavelength.** A radio wave has a frequency in megahertz (MHz) and a wavelength in meters. Wavelength is 300 divided by the frequency in MHz: 0.33 m at 915 MHz.

**Decibels.** Radio power spans a huge range, so engineers count in decibels (dB), which turn multiplying into adding. **10 dB is ten times the power. 3 dB is about double.** A minus sign means a loss.

**dBm** is power measured against one milliwatt. 0 dBm is 1 mW, 20 dBm is 100 mW, 30 dBm is 1 W.

**Antenna gain**, in dBi, says how much an antenna concentrates power in its best direction compared with one that radiates equally in all directions. A small straight antenna is about 0 to 2 dBi.

**Path loss** is what distance costs. In empty space, between two 0 dBi antennas, the loss at 915 MHz is about **32 dB at 1 m**, and it grows **6 dB for each doubling of distance**: 92 dB at 1 km. This is free space path loss.

**Sensitivity** is the weakest signal a receiver can decode, in dBm. It is a large negative number. A lower number is a better receiver.

**The link budget** is one line:

received level = transmit power + antenna gains - path loss - other losses

![Link budget ladder](diagrams/l1-concept-link-budget.svg)

**Margin** is the received level minus the sensitivity. The diagram's link has 67 dB of it. Margin is what you spend on everything the sum leaves out: a body in the way, wet reeds, an antenna pointed badly.

**Why height matters.** A radio path needs clear space around the straight line, not only the line itself. That space is the **first Fresnel zone**, a long ellipse between the antennas. Over 500 m at 915 MHz it is 6.4 m in radius at the middle. Two antennas at head height put the lower half of it in the ground. The reflection off the ground then partly cancels the direct signal, and beyond a certain **break distance** loss grows by **12 dB for each doubling** and not 6. Raising either antenna pushes the break distance out. For two antennas at 1.5 m it is about 86 m. With one at 30 m it is about 1,700 m.

Free space and flat ground are both best cases. Real ground has banks, trees and reeds. You calculate the best case and you measure the rest.

**Picture it.** Think of reading a page by a bare light bulb across a dark field. The bulb's wattage is the transmit power, a reflector behind it is antenna gain (it adds no light, it only sends more of it your way), and the dimmest light you can still read by is the sensitivity. Step back to twice the distance and the same light is spread over four times the area, so the page gets a quarter of the light, which is the 6 dB per doubling of free space path loss. Margin is how much dimmer the page could get before you can no longer read it. Where the picture breaks: lamp light reflected off the ground only adds brightness, while a 0.33 m radio wave reflected off the ground can cancel the direct wave, so the bulb shows nothing of the Fresnel zone or of the 12 dB per doubling beyond the break distance.

## 3. Bench demo (20 min)

### Stage 1: the aircraft's radios in dB (8 min)

![Radios by frequency](diagrams/l1-bench-radios-by-frequency.svg)

Open `build-record/parts/radio-inventory.md` from Module 2 Lesson 3. Add three columns and fill them in by hand, with no calculator beyond the two rules above.

| Radio | Transmit power in mW | Transmit power in dBm | Free space loss at 100 m |
| --- | --- | --- | --- |
| SiK telemetry, 915 MHz | 100 (Holybro lists 20 dBm for the 100 mW version) | | |
| ExpressLRS transmitter, 2400 MHz | read it on the transmitter's own settings screen | | |
| Remote ID module, 2400 MHz | read it in the module's manual. Write "not stated" if it is not there | | |
| M10 GPS, 1575 MHz | receive only | none | none |

For the loss column: start from 32 dB at 1 m for 915 MHz. 100 m is 1 m times 10, twice, and each ten times in distance is 20 dB. For 2400 MHz add 8 dB at any distance, because loss rises with frequency (2400 / 915 is 2.6 times, which is 8 dB).

Check your answers:

```
cd module-9-radio-mesh/code
python3 tools/link_budget.py --distance 100
python3 tools/link_budget.py --distance 100 --freq 2400
```

### Stage 2: three doublings (12 min)

![Two marks](diagrams/l1-bench-two-marks.svg)

1. Outdoors, aircraft on its box. Mark 1 m and 8 m from its SiK antenna. Measure the height of the aircraft's SiK antenna above the ground and the height you will hold the laptop radio at. Write both down.
2. Power check. Connect the battery. Connect the ground station through the laptop radio.
3. **Predict first** (part 5 tells you how): the drop in `rssi` from 1 m to 8 m, in the radio's own counts.
4. At 1 m, antenna upright, radio held at arm's length, wait 10 seconds and write down `rssi` and `noise`. Repeat at 8 m.
5. At 8 m, stand so your body is between the two radios. Write down `rssi` again.
6. Disconnect the battery.

| Reading | `rssi` | In dBm (`rssi` / 1.9 - 127) |
| --- | --- | --- |
| 1 m | | |
| 8 m | | |
| 8 m, body in the path | | |

The third row minus the second is your **body loss** in dB. It goes on the "other losses" line of every budget in this module.

## 4. Build task (35 min)

You build the calculator's inputs for your own aircraft and site, and a budget table that the rest of the module tests.

### Step 1: run the calculator's tests (5 min)

```
cd module-9-radio-mesh/code
python3 -m pytest -q
```

Expected: 89 passed, 5 skipped. Read `tests/test_linkbudget.py`. Each test is one fact from part 2 with a number on it.

### Step 2: your Module 2 measurement against free space (10 min)

Open `meshlab/my_site.py`. Fill in the two heights from Stage 2 and your six `rssi` readings from `build-record/test-cards/sik-range-table.md`. If you have no table, use today's two readings and leave the list empty.

```
LEARNER=1 python3 -m pytest tests/test_learner_exercises.py -k lesson_1
python3 tools/link_budget.py --sik-table 215,203,192,180,170,158
```

Use your own six numbers in the second command. The tool converts each reading to dBm, prints the free space prediction from your 1 m reading, and fits a **path loss exponent** n: the slope of your data. **n is 2 in free space** and near 4 over flat ground beyond the break distance. Write your n down.

### Step 3: what height buys (8 min)

![Height and the Fresnel zone](diagrams/l1-build-height-fresnel.svg)

Take D, the distance from your launch spot to the far end of your survey site, from your Module 6 site plan. Use 300 m if you have no site yet. Run the calculator three times:

```
python3 tools/link_budget.py --distance D --h-tx 1.5 --h-rx 1.5
python3 tools/link_budget.py --distance D --h-tx 3 --h-rx 1.5
python3 tools/link_budget.py --distance D --h-tx 30 --h-rx 1.5
```

The first is two nodes at chest height. The second is one node on a 3 m pole. The third is a node carried by the aircraft at 30 m.

### Step 4: the budget table (12 min)

Create `build-record/mission/link-budget.md` with this table. Fill the "best case" columns now. The "measured" column stays empty until Build Session A.

| Link | Transmit dBm | Distance | Heights | Best-case loss dB | Best-case received dBm | Weakest usable dBm | Best-case margin dB | Measured received dBm |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Mesh, ground to ground | 22 | D | 1.5 m, 1.5 m | | | -131 | | |
| Mesh, pole to ground | 22 | D | 3 m, 1.5 m | | | -131 | | |
| Mesh, aircraft to ground | 22 | D | 30 m, 1.5 m | | | -131 | | |
| SiK telemetry at the far corner of the survey | 20 | your slant distance | 60 m, 1.5 m | | | your `noise` reading in dBm | | |

The 22 dBm and the -131 dBm come from the Meshtastic documentation's table for its default "Long Fast" setting, which assumes 0 dBi antennas. Lesson 2 explains them, and you replace the 22 with your boards' real figure there.

Under the table write three lines:

1. The gain in dB from raising one node from 1.5 m to 30 m at your distance D.
2. Your body loss from Stage 2.
3. Two things at your site that the best case leaves out.

### Definition of done

- `python3 -m pytest -q` reports **89 passed**, and the two Lesson 1 learner tests pass with `LEARNER=1`.
- Your measured drop from 1 m to 8 m is written next to your prediction, both in counts and in dB.
- `link-budget.md` has four rows with a best-case margin in each, and the height gain in dB for your own distance.
- Your fitted exponent n from your own SiK readings is written down.

## 5. Predict and explain (10 min)

**The prediction.** ArduPilot's SiK documentation gives signal in dBm as about `rssi` / 1.9 - 127, so 1 dB is 1.9 counts. From 1 m to 8 m is three doublings. Work out the drop in dB and in counts and write it down before Stage 2, step 4.

After measuring:

1. How far was the drop from your prediction, in dB? Name one thing near the path that could explain the gap.
2. Your best-case margins in Step 4 are tens of dB. A margin that large says the mesh should reach many kilometers. Why will it not, at your site?
3. Which costs more signal at 300 m: lowering one antenna from 1.5 m to 0.4 m, or doubling the distance?

Then explain the link budget line aloud for the aircraft-to-ground row, term by term. Use the tutor prompt in [tutor/lesson-1.md](tutor/lesson-1.md).

## 6. Industry note (5 min)

A link budget is a standing document on any program with a radio in it. Each link gets a table: transmit power, every gain and loss as its own line, the receiver's threshold, and a required margin that the design must show at each review. The loss models are published by the International Telecommunication Union: Recommendation ITU-R P.525 covers free space and P.526 covers obstacles and Fresnel clearance.

One way it could be better: the table is usually written once, from data sheets, and never meets a measurement. Yours has a "measured" column from the first day. When a measured level and a best-case level differ by 20 dB, the difference is a finding about the site, and it belongs in the table, not in someone's memory.

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): predicted and measured drop from 1 m to 8 m, your body loss, and the height gain for your site. One photo: the two marks with the aircraft on its box.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [ArduPilot: SiK Radio advanced configuration](https://ardupilot.org/copter/docs/common-3dr-radio-advanced-configuration-and-technical-information.html) (the `rssi` to dBm rule, `noise`, fade margin)
- [ArduPilot: SiK Telemetry Radio](https://ardupilot.org/copter/docs/common-sik-telemetry-radio.html) (never run without an antenna, transmit power)
- [Holybro: SiK Telemetry Radio V3](https://docs.holybro.com/radio/sik-telemetry-radio-v3) (20 dBm for the 100 mW version, 902 to 928 MHz)
- [Meshtastic: Radio Settings](https://github.com/meshtastic/meshtastic/blob/master/docs/about/overview/radio-settings.mdx) (the preset table: 153 dB link budget for Long Fast at 22 dBm with 0 dB antennas, which gives -131 dBm)
- [Meshtastic: Antenna testing](https://github.com/meshtastic/meshtastic/blob/master/docs/hardware/antennas/testing.mdx) (the Fresnel zone as a football shape that must be clear)
- ITU-R Recommendations P.525 (free space attenuation) and P.526 (propagation by diffraction), from the [ITU](https://www.itu.int/rec/R-REC-P/en). Named only. Nothing is quoted from them

The free space, flat ground and Fresnel numbers in this lesson are arithmetic from the standard formulas in `code/meshlab/linkbudget.py`, and the tests check them. What was confirmed at a source and what is still open is in [TO-VERIFY.md](TO-VERIFY.md).
