# Space 3, Lesson 3: How satellites communicate

**Goal:** understand why a low satellite can be heard for only a few minutes, what its motion does to the frequency you receive, and whether its signal can close a link to a wire antenna. Then predict the next passes over your own roof.

**Serves:** the second half of the module's goal. Lesson 4 and Build Session B test every number you predict today against a real signal.

**You need:**

- Laptop with `~/mesh-venv` from Lesson 2 (or any Python 3.9 or newer environment with `pytest` and `numpy`)
- Internet access to install one package and download one small text file
- A map viewer that shows coordinates, for your own latitude and longitude
- Your `link-budget.md` from Lesson 1

No radio is switched on today. **This module only receives from satellites.** Receiving these broadcasts needs no license. Transmitting to any satellite does: 47 CFR 97.5 requires an amateur station license before a station may transmit on any amateur frequency, and you hold none, so nothing in Lessons 3, 4 or Build Session B transmits.

## 1. On the job (3 min)

A ground station operator gets a pass list at the start of each shift: this satellite rises at 14:02:10 in the southwest, peaks at 61 degrees, sets at 14:17:30, and the receiver must start 3.1 kHz high and finish 3.1 kHz low. If the list is wrong by two minutes, a tenth of the pass is lost and the data in it with it. The operator who understands where each number on that list comes from can tell a bad prediction from a broken receiver.

## 2. Concept (12 min)

**A low orbit is fast and close.** Space 1 gave you the circular orbit: at 820 km a satellite moves at 7.4 km/s and laps the Earth in 101 minutes. From that height it can see only a circle about 3,000 km in radius on the ground. You are inside that circle for **15 minutes at most**, and only on a few orbits a day. Each visit is a **pass**.

![One pass](diagrams/l3-concept-pass-geometry.svg)

**Predicting a pass.** Tracking networks publish each satellite's orbit as a **two line element set (TLE)**: a name and two lines of numbers that fix the orbit at one moment. A standard model called SGP4 turns a TLE and a time into a position. Add your latitude and longitude and you get rise time, direction and **elevation** (angle above your horizon). TLEs go stale: use one less than a week old.

**Doppler shift.** While the satellite approaches, each wave leaves from a little closer than the last, so the waves arrive bunched up and the frequency you receive is higher than the one sent.

**shift = -(v_r / c) x f**

| Term | What it is | Unit | If it doubles |
| --- | --- | --- | --- |
| shift | received frequency minus sent frequency | Hz | the answer |
| v_r | range rate: how fast the distance to the satellite changes. Negative while it approaches | km/s | the shift doubles |
| c | speed of light | 299,792 km/s | fixed |
| f | sent frequency | Hz | the shift doubles |

Sanity check: closing at 6.6 km/s on 137.9 MHz gives 6.6 / 299,792 x 137,900,000 = **+3,036 Hz**. Overhead, the distance is not changing, so the shift is zero. v_r is never the full 7.4 km/s, because the satellite does not fly straight at you.

**The link.** It is Lesson 1's line with the distance swapped in. Straight overhead at 820 km, 137.9 MHz loses 133.5 dB. At 10 degrees elevation the satellite is 2,407 km away and loses 142.9 dB. What decides whether you can decode is the **signal to noise ratio (SNR)**: received power minus the noise floor. Noise is -174 dBm in each hertz, so a signal 120 kHz wide sits on -123 dBm of noise before your receiver adds its own.

**Picture it.** Stand by a road while a car with its horn held down drives past. The pitch is high while it comes toward you, drops through the true note at the instant it is beside you, and stays low as it leaves: that is the curve in the diagram. The car's speed along the line from it to you is v_r, the horn's own note is f, and the instant beside you is closest approach, where the shift is zero. A car that passes on the far side of a wide road gives a slower, smaller drop, like a pass low in your sky. Where the picture breaks: sound needs air and its shift depends on who is moving through the air, while a radio shift depends only on the relative speed and is tiny, about 22 parts in a million here, so you will see it on a display and never hear it.

## 3. Bench demo (20 min)

### Stage 1: one pass, in numbers (10 min)

![The Doppler curve](diagrams/l3-bench-doppler-curve.svg)

1. **Predict first:** for a pass that reaches 60 degrees, write the Doppler shift at the moment the satellite rises, and the path loss at that moment compared with the top of the pass.
2. Run the model:

```
cd space-3-comms-satellites/code
python3 tools/pass_model.py --altitude 820 --max-elevation 60 --freq 137.9
```

3. Read the table. Find the row at t = 0. Find the largest shift. Find how many dB of path loss separate the horizon from the top.
4. Run it again with `--max-elevation 20`, and again with `--altitude 420 --freq 145.8` (the height and one frequency of the International Space Station). Write what changed: the length of the pass, the top shift, the loss at the top.

The model is in `commslab/orbit.py`. It has no calculus in it. Where a textbook would differentiate the range to get the range rate, `pass_track()` computes the range a hundredth of a second before and after and subtracts.

### Stage 2: does the link close? (10 min)

![The link from low orbit](diagrams/l3-build-leo-link-budget.svg)

```
python3 tools/sat_link.py --freq 137.9 --altitude 820 --eirp-dbm 37 --rx-gain 2 --bandwidth 120000 --noise-figure 6
```

1. **EIRP** is the satellite's transmit power plus its antenna gain. **The 37 dBm (5 W) here is an assumption for practice, not a published figure.** Your measured SNR in Build Session B will test it.
2. The **3 dB polarization loss** is real: weather satellites send a wave that rotates as it travels (circular polarization), and a straight antenna catches half of it.
3. Read the SNR column from 90 degrees down to 5. A digital signal of this kind needs a few dB of SNR to lock. Write the elevation below which you expect trouble.
4. Read the last column and the last line: light takes 2.7 ms to come from overhead, 119 ms from a geostationary satellite 35,786 km up, and 1.28 s from the Moon. Mars is between 3 and 22 minutes away, one way. **Space 4 is built around that delay**: you cannot steer a rover by hand through it.

Three more facts to carry into Lesson 4:

- **Bands.** Small satellites and weather broadcasts use VHF near 137 and 145 MHz, where a wire antenna works. The same weather satellite sends its full resolution picture near 1,700 MHz, which needs a dish. Deep space uses higher bands still, with dishes 34 and 70 m across.
- **Modulation** is how bits ride on the wave. Your target uses phase: the wave is shifted between four phase positions, two bits per symbol, 72,000 symbols per second.
- **Relays.** A low satellite is out of sight of any one ground station most of the time. Operators solve this three ways: many ground stations, storing data on board and sending it down over a station later (store and forward), or relay satellites in high orbit. Your Meshtastic relay in Build Session A was the third idea at a scale of meters.

## 4. Build task (35 min)

### Step 1: write the two functions yourself (12 min)

Open `commslab/my_orbit.py`. Write `doppler_shift_hz()` from the equation in part 2. Write `slant_range_km()` from the triangle formed by the Earth's center, you and the satellite:

**d = sqrt((R + h)^2 - (R cos E)^2) - R sin E**

where R is the Earth's radius (6,371 km), h the orbit height in km, E the elevation, and d the distance to the satellite in km. Check it by eye: at E = 90 degrees the cosine is 0 and the sine is 1, so d = (R + h) - R = h.

```
LEARNER=1 python3 -m pytest tests/test_learner_exercises.py -k lesson_3
```

### Step 2: your site and current elements (10 min)

1. In `commslab/my_site.py`, fill in `SITE_LAT_DEG`, `SITE_LON_DEG` and `SITE_HEIGHT_M` for the place your antenna will stand. Three decimal places is enough. Massachusetts longitudes are negative.
2. Install the pass predictor on purpose:

```
pip install skyfield
python3 -m pytest -q
```

   Expected now: **109 passed**, or 110 in the environment that also has the Meshtastic library. The five pass tests were skipped before.

3. Download current elements for the two candidate satellites into one file. CelesTrak serves them by catalog number. The course could not open this address from its authoring network, so if it has moved, search the CelesTrak site for "weather":

```
curl -o meteor.tle "https://celestrak.org/NORAD/elements/gp.php?CATNR=59051&FORMAT=TLE"
curl "https://celestrak.org/NORAD/elements/gp.php?CATNR=57166&FORMAT=TLE" >> meteor.tle
```

   59051 is Meteor-M N2-4 and 57166 is Meteor-M N2-3, as listed in SatDump's own configuration. Open the file: three lines per satellite, the name first.

### Step 3: the pass table (8 min)

```
python3 tools/predict_passes.py meteor.tle --sat 59051 --hours 72
python3 tools/predict_passes.py meteor.tle --sat 57166 --hours 72
```

1. The first line printed is the age of the elements. If it warns that they are more than a week old, download again.
2. In `build-record/space-3/pass-plan.md`, list the passes above **30 degrees** in the next three days: rise, peak and set in UTC and in your local time, maximum elevation, and the compass directions of rise and set.
3. These satellites are in **sun-synchronous** orbits: they cross your latitude at about the same local times each day. Check that your table shows it.
4. Pick the best pass you can attend. Print its track and save it:

```
python3 tools/predict_passes.py meteor.tle --sat 59051 --hours 72 --track 2 --freq 137.9 --csv predicted.csv
```

   Use your own pass number in place of 2.

### Step 4: the prediction you will be held to (5 min)

For your chosen pass, write in `pass-plan.md`:

1. Doppler shift at rise and at set, from the track.
2. Predicted SNR at the peak: run `sat_link.py`, read the row nearest your pass's maximum elevation.
3. One cross-check of the rise time from a second predictor: SatDump's tracking panel or Gpredict, after you install them in Lesson 4, or a pass prediction website. Leave the line empty until then.
4. Fill the satellite row of `link-budget.md`.

### Definition of done

- Both Lesson 3 learner tests pass with `LEARNER=1`, and the site test passes.
- `pass-plan.md` lists **three or more passes above 30 degrees**, each with rise, peak and set times in UTC and the maximum elevation, from elements **less than 7 days old**.
- One pass is chosen, with its **predicted Doppler at rise and set in Hz** and its **predicted peak SNR in dB** written down, and `predicted.csv` saved.

## 5. Predict and explain (10 min)

**The prediction** was Stage 1, step 1: shift at rise, and loss at rise against the top.

After the work:

1. Your real pass track came from published elements and a turning Earth. The model in Stage 1 used a circle and a still Earth. How many Hz apart are their shifts at rise? Is that difference large or small beside the width of the signal (about 110 kHz)?
2. The SNR falls about 9 dB from overhead to 10 degrees. How much of that is distance, and what else gets worse near your horizon that the calculator does not know about?
3. Why does a geostationary satellite have no Doppler shift and no passes, and what does it cost in path loss compared with 820 km? (Work it out: 20 log10 of the ratio of the distances.)

Then explain the Doppler equation aloud, term by term, for your chosen pass. Use the tutor prompt in [tutor/lesson-3.md](tutor/lesson-3.md).

## 6. Industry note (5 min)

NASA runs two networks. The **Near Space Network** serves missions out to about two million kilometers with more than 40 government and commercial antennas and a fleet of **Tracking and Data Relay Satellites** in geosynchronous orbit, which give low satellites near-constant contact. The **Deep Space Network** has three sites, near Barstow in California, Madrid in Spain and Canberra in Australia, placed so that a distant spacecraft is always above the horizon of one as the Earth turns. Every contact on both starts from what you made today: a pass prediction and a link budget.

One way it could be better: a scheduled contact is planned from predictions and usually reviewed only when it fails. Open networks such as SatNOGS publish every observation with its recording, so a prediction and its outcome sit side by side for anyone to compare. Your `pass-plan.md` does the same on one page.

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): your chosen pass (date, peak time UTC, maximum elevation), its predicted Doppler at rise and predicted peak SNR. One photo or screenshot: the pass table.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [47 CFR 97.5](https://www.ecfr.gov/current/title-47/chapter-I/subchapter-D/part-97/subpart-A/section-97.5) (a station license is required before transmitting on any amateur service frequency) and [97.207](https://www.ecfr.gov/current/title-47/chapter-I/subchapter-D/part-97/subpart-C/section-97.207) (space stations, and the 144 to 146 MHz segment), read through the eCFR, up to date as of 2026-12-04
- [NASA: Near Space Network](https://www.nasa.gov/communicating-with-missions/nsn/) (over 40 antennas, relay satellites in geosynchronous orbit, missions within 1.25 million miles)
- [NASA: Tracking and Data Relay Satellites](https://www.nasa.gov/mission/tracking-and-data-relay-satellites/) (near-continuous relay for low orbiting spacecraft)
- [NASA: Deep Space Network](https://www.nasa.gov/communicating-with-missions/dsn/) (three complexes, 34 and 70 m antennas)
- [SatDump](https://github.com/SatDump/SatDump): `resources/pipelines/Meteor-M.json` (LRPT at 137.9 MHz primary and 137.1 MHz backup, 72,000 symbols per second, and the full resolution HRPT link at 1,700 MHz) and `satdump_cfg.json` (catalog numbers 57166 and 59051)
- [skyfield on PyPI](https://pypi.org/project/skyfield/) (version 1.55, installed and run for this lesson) and [sgp4 on PyPI](https://pypi.org/project/sgp4/) (version 2.27, whose documentation prints the test elements used in `tests/test_passes.py`)
- [A hobbyist's report of receiving Meteor-M N2-4](https://github.com/gdamdam/meteor-satellite-reception) (orbit near 820 km, period about 101 minutes, sun-synchronous)
- [CelesTrak](https://celestrak.org) (orbit elements). Not opened from the authoring network
- [SatNOGS](https://satnogs.org) (open ground station network). Named only

The orbit, Doppler and link numbers are arithmetic from `code/commslab/orbit.py` and `code/commslab/satlink.py`, and the tests check them. The Mars light times use distances of 54.6 and 401 million km. See [TO-VERIFY.md](TO-VERIFY.md).
