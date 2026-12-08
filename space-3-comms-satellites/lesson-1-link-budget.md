# Space 3, Lesson 1: Radio fundamentals and the link budget

**Goal:** work out, in decibels, whether a radio link will work before you build it, and check the arithmetic against a radio you already own: your Wi-Fi router.

**Serves:** every later session. The same one-line sum decides whether two Meshtastic nodes reach each other in Lesson 2 and whether your antenna can hear a satellite 2,400 km away in Lesson 3.

**You need:**

- A laptop with Wi-Fi, and Python 3.9 or newer with `pytest` and `numpy` (`pip install pytest numpy`)
- Your home Wi-Fi router, in a room or hallway where you can stand 8 m from it with nothing in between
- Tape measure, masking tape
- This module's [code/](code/README.md) folder

No new parts today. Nothing in this lesson transmits anything that was not already transmitting: you only read the level your laptop already measures.

## 1. On the job (3 min)

A satellite operator plans a ground station and the team argues about whether a 3 m dish "is enough". Enough is not a property of a dish. It is the result of a sum: power out, antennas, distance, what is in the way, and how weak a signal the receiver can still decode. The engineer who writes that sum as a table ends the argument in ten minutes, and can say which single change buys the most. That table is a link budget, and every radio on every spacecraft has one.

## 2. Concept (12 min)

**Frequency and wavelength.** A radio wave has a frequency f in megahertz (MHz) and a wavelength in meters. **Wavelength = 300 / f**: 0.33 m at 915 MHz, 2.2 m at 137.9 MHz.

**Decibels (dB)** turn multiplying into adding. **10 dB is ten times the power. 3 dB is about double.** A minus sign is a loss.

**dBm** is power compared with one milliwatt. 0 dBm is 1 mW, 20 dBm is 100 mW, 30 dBm is 1 W.

**Antenna gain**, in dBi, says how much an antenna concentrates power in its best direction, compared with one that radiates equally in all directions.

**Sensitivity** is the weakest signal a receiver can decode, in dBm. It is a large negative number. Lower is better.

**The link budget** is one line:

**P_rx = P_tx + G_tx + G_rx - L**

Read it term by term:

| Term | What it is | Unit | If it goes up by 3 dB |
| --- | --- | --- | --- |
| P_rx | power arriving at the receiver | dBm | the answer |
| P_tx | transmit power | dBm | P_rx rises 3 dB |
| G_tx, G_rx | gain of each antenna | dBi | P_rx rises 3 dB each |
| L | path loss and every other loss | dB | P_rx falls 3 dB |

**Path loss in empty space** is L = 20 log10(4 x pi x d / wavelength), with distance d and wavelength in meters. Doubling d adds **6 dB**. Doubling the frequency halves the wavelength, which also adds 6 dB. Sanity check: 915 MHz at 1 m gives 20 log10(4 x 3.14 x 1 / 0.328) = **32 dB**, and at 1 km, 92 dB.

![Link budget ladder](diagrams/l1-concept-link-budget.svg)

**Margin** is P_rx minus the sensitivity. The diagram's link has 67 dB of it. Margin pays for everything the sum leaves out: a body in the way, wet trees, an antenna pointed badly.

**Why height matters on the ground.** A path needs clear space around the straight line, called the **first Fresnel zone**. Over 500 m at 915 MHz it is 6.4 m in radius at the middle. Two antennas at head height put half of it in the ground, the reflection partly cancels the direct signal, and beyond a **break distance** loss grows **12 dB per doubling**. A satellite link has no ground in the way, which is why Lesson 3 uses the free space line alone.

**Picture it.** Hold a bare flashlight bulb 1 m from a wall, then 2 m: the same light covers four times the area, so each patch of wall gets a quarter of it, which is the 6 dB per doubling in L. The bulb's brightness is P_tx, and the reflector that squeezes the light into a beam is the antenna gain G_tx: no extra light, only better aimed. The dimmest glow your eye can still make out is the sensitivity, and how much dimmer the wall could get before you lose it is the margin. Where the picture breaks: light travels in sharp straight lines, but a radio wave a third of a meter long bends around edges and bounces off the ground, so a clear line of sight is not enough and the Fresnel zone has no flashlight equivalent.

## 3. Bench demo (20 min)

### Stage 1: decibels by hand (6 min)

Fill this in with no calculator beyond the two rules (10 dB is ten times, 3 dB is double).

| Power | In dBm |
| --- | --- |
| 1 mW | 0 |
| 100 mW (a Wi-Fi router is in this range) | |
| 2 W | |
| 0.001 mW | |

Then the free space loss at 100 m for 915 MHz: start from 32 dB at 1 m, and each ten times in distance is 20 dB. Check yourself:

```
cd space-3-comms-satellites/code
python3 tools/link_budget.py --distance 100
python3 tools/link_budget.py --distance 100 --freq 2437
```

### Stage 2: three doublings from your router (14 min)

![Four marks from the router](diagrams/l1-bench-wifi-marks.svg)

1. Find where your laptop shows the Wi-Fi level in **dBm** and the channel. These were not run while this lesson was written, so use whichever works on your machine:
   - macOS: hold Option and click the Wi-Fi icon. Read "RSSI" and "Channel".
   - Linux: `iw dev` to find the interface, then `iw dev wlan0 link`. Read "signal" and "freq".
   - Windows: `netsh wlan show interfaces` shows the channel and a signal percentage, not dBm. Use a phone Wi-Fi analyzer app that shows dBm in its place.
2. Write down the channel frequency in MHz. Channel 6 is 2437 MHz. Channel 36 is 5180 MHz. Your tool may print the frequency directly.
3. Mark **1 m, 2 m, 4 m and 8 m** from the router's antennas with tape.
4. **Predict first** (part 5 tells you how): the drop in dB from 1 m to 8 m.
5. At each mark hold the laptop at the same height, screen facing the router, your body behind it. Wait 10 seconds and write the level.
6. At 8 m, stand so your body is between the laptop and the router. Write the level again.

| Mark | Level in dBm |
| --- | --- |
| 1 m | |
| 2 m | |
| 4 m | |
| 8 m | |
| 8 m, body in the path | |

The last row minus the one above it is your **body loss** in dB. Keep it: you will stand next to an antenna in Lesson 4.

## 4. Build task (35 min)

You make the calculator yours, and write the budget table the rest of the module fills in.

### Step 1: run the calculator's tests (5 min)

```
cd space-3-comms-satellites/code
python3 -m pytest -q
```

Expected: **104 passed, 8 skipped**. Read `tests/test_linkbudget.py`. Each test is one fact from part 2 with a number on it.

### Step 2: your measurement against free space (10 min)

Open `commslab/my_site.py`. Fill in `WIFI_FREQ_MHZ` and your four readings in `WIFI_DBM_TABLE`.

```
LEARNER=1 python3 -m pytest tests/test_learner_exercises.py -k lesson_1
python3 tools/link_budget.py --freq 2437 --dbm-table=-38,-45,-50,-57
```

Use your own frequency and your own four numbers in the second command. The tool prints the free space prediction scaled from your 1 m reading, and fits a **path loss exponent** n: the slope of your data. **n is 2 in free space.** Indoors it can come out below 2 (a hallway guides the wave) or above it (walls and furniture). Write your n down.

### Step 3: what height buys on the ground (8 min)

![Height and the Fresnel zone](diagrams/l1-build-height-fresnel.svg)

Run the calculator three times for a 500 m link at 915 MHz, the band your Meshtastic nodes use:

```
python3 tools/link_budget.py --distance 500 --h-tx 1.5 --h-rx 1.5
python3 tools/link_budget.py --distance 500 --h-tx 3 --h-rx 1.5
python3 tools/link_budget.py --distance 500 --h-tx 30 --h-rx 1.5
```

Write the three received levels and the gain in dB from 1.5 m to 30 m.

### Step 4: the budget table (12 min)

Create `build-record/space-3/link-budget.md` with this table. Fill the best-case columns now. The measured column fills in over the module.

| Link | Frequency MHz | Transmit dBm | Distance | Best-case loss dB | Best-case received dBm | Weakest usable dBm | Best-case margin dB | Measured |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Wi-Fi router to laptop | yours | 20 (assumed) | 8 m | | | -90 (assumed) | | your 8 m reading |
| Bluetooth, phone to node | 2440 | 0 (assumed) | 10 m | | | -95 (assumed) | | Lesson 2 |
| Meshtastic, node to node, both at 1.5 m | 915 | 22 | 500 m | | | -131 | | Lesson 2 |
| Satellite at 820 km, straight overhead | 137.9 | 37 (assumed) | 820 km | | | filled in Lesson 3 | | Build Session B |

For rows that are not Meshtastic, give the calculator the sensitivity yourself:

```
python3 tools/link_budget.py --freq 2440 --distance 10 --tx-dbm 0 --sensitivity -95
python3 tools/link_budget.py --freq 137.9 --distance 820000 --tx-dbm 37 --sensitivity -110
```

The 22 dBm and the -131 dBm come from the Meshtastic documentation's table for its default "Long Fast" setting. **Every figure marked "assumed" is a round number for practice, not a specification.** Lessons 2 and 3 replace each with a number you read or measure.

Under the table write three lines:

1. Which row has the most path loss, and by how many dB it exceeds the Wi-Fi row.
2. Your body loss from Stage 2.
3. Two things in your hallway that free space leaves out.

### Definition of done

- `python3 -m pytest -q` reports **104 passed**, and the Lesson 1 learner test passes with `LEARNER=1`.
- Your measured drop from 1 m to 8 m is written next to your prediction, both **in dB**.
- `link-budget.md` has **four rows**, each with a best-case loss and received level.
- Your fitted exponent n is written down.

## 5. Predict and explain (10 min)

**The prediction.** From 1 m to 8 m is three doublings. Work out the free space drop in dB and write it down before Stage 2, step 5.

After measuring:

1. How far was the drop from your prediction? Name one thing near the path that could explain the gap.
2. The satellite row has about 100 dB more path loss than the Wi-Fi row. How many times weaker is that, as a power of ten?
3. In the Meshtastic row the best-case margin is tens of dB. Why will a real 500 m link at head height not have that much?

Then explain the link budget line aloud for the satellite row, term by term. Use the tutor prompt in [tutor/lesson-1.md](tutor/lesson-1.md).

## 6. Industry note (5 min)

A link budget is a standing document on any program with a radio in it. Each link gets a table: transmit power, every gain and loss as its own line, the receiver's threshold, and a required margin the design must show at each review. NASA's Space Communications and Navigation program publishes the services its networks offer in these terms, and the loss models come from the International Telecommunication Union: Recommendation ITU-R P.525 covers free space.

One way it could be better: the table is usually written once, from data sheets, and never meets a measurement. Yours has a "measured" column from the first day. When a measured level and a best-case level differ by 20 dB, the difference is a finding, and it belongs in the table, not in someone's memory.

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): predicted and measured drop from 1 m to 8 m, your body loss and your fitted n. One photo: the four tape marks with the router in frame.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [Meshtastic: Radio Settings](https://github.com/meshtastic/meshtastic/blob/master/docs/about/overview/radio-settings.mdx) (the preset table: 153 dB link budget for Long Fast at 22 dBm with 0 dB antennas, which gives -131 dBm)
- [Meshtastic: Antenna testing](https://github.com/meshtastic/meshtastic/blob/master/docs/hardware/antennas/testing.mdx) (the Fresnel zone as a shape that must be clear)
- ITU-R Recommendation P.525 (free space attenuation), from the [ITU](https://www.itu.int/rec/R-REC-P/en). Named only. Nothing is quoted from it
- [NASA Space Communications and Navigation](https://www.nasa.gov/communicating-with-missions/) (the program that runs the Near Space Network and the Deep Space Network), opened 2026-12-08

The free space, flat ground and Fresnel numbers in this lesson are arithmetic from the standard formulas in `code/commslab/linkbudget.py`, and the tests check them. The three ways to read a Wi-Fi level were not run. What was confirmed at a source and what is still open is in [TO-VERIFY.md](TO-VERIFY.md).
