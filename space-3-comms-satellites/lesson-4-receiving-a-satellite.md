# Space 3, Lesson 4: Receiving a satellite

**Goal:** set up a software defined radio, build an antenna cut for your satellite's wavelength, and record one pass with the signal visible at the predicted time and frequency.

**Serves:** the module's main deliverable. Today's recording is the input to Build Session B, where you decode it.

**You need:**

- The RTL-SDR Blog V4 receiver and its dipole antenna kit, from [parts.md](parts.md)
- A tripod, a pole or a broom handle to hold the antenna 1 m or more above the ground, tape, a tape measure, a compass or a phone compass
- Laptop, charged, with 5 GB of free disk space
- Your `pass-plan.md` and `predicted.csv` from Lesson 3
- A place outdoors with a clear view of as much sky as you can get, on your own ground or where you may stand

**This module only receives.** The receiver cannot transmit and nothing today does. Receiving needs no license.

**Safety.** Keep the antenna and its pole well away from overhead power lines: set up where the pole could fall in any direction and touch nothing. Do not set up outdoors when there is lightning about. The receiver gets warm in use, which is normal.

**The target can change.** The satellites and frequencies below were confirmed from sources on 2026-12-08. Step 1 of the build task has you check again, every time.

## 1. On the job (3 min)

A ground station technician is told the new antenna "does not work". The waterfall shows a faint band at the right frequency for six minutes at the right time, and the decoder shows nothing. That one screen splits the problem in half: the antenna, the cable and the tuning are fine, and the fault is after them. A technician who cannot read the waterfall replaces the antenna.

## 2. Concept (12 min)

**A software defined radio (SDR)** does in software what older radios did in hardware. The USB receiver has only three jobs: a **tuner** shifts a slice of spectrum down to a low frequency, a **sampler** measures it about a million times a second, and USB carries the numbers to the computer. Filtering, demodulating and decoding are programs.

![The SDR chain](diagrams/l4-concept-sdr-chain.svg)

**Sample rate is bandwidth.** Each sample is a pair of numbers called **I and Q**, which together keep both the size and the phase of the wave. At 1,024,000 samples per second you see a slice **1.024 MHz wide**, centered where you tuned. Doubling the sample rate doubles the width, and the file size.

**The waterfall.** The computer splits each short stretch of samples into frequencies with a fast Fourier transform (FFT) and draws the result as one row: frequency across, power as brightness. New rows stack up, so time runs down the screen. A steady signal draws a vertical stripe. A satellite draws a band that fades in, leans and fades out.

**Gain** is how much the receiver amplifies before sampling. Too little and the signal is lost in the sampler's own noise. Too much and strong local stations overload it, which raises the noise everywhere.

**The antenna** is where your design goes. A **dipole** is two rods end to end, fed in the middle. It works best when each rod is a quarter of the wavelength:

**leg = (c / f) / 4 x k**

| Term | What it is | Unit | If it doubles |
| --- | --- | --- | --- |
| leg | length of each rod, center to tip | m | the answer |
| c | speed of light | 299,792,458 m/s | fixed |
| f | frequency | Hz | the leg halves |
| c / f | wavelength | m | |
| k | shortening factor, about 0.98, because a wave travels a little slower along a rod | none | |

Sanity check at 137.9 MHz: 299,792,458 / 137,900,000 = 2.174 m. A quarter is 54.3 cm. Times 0.98 is **53.3 cm**. The published design uses 53.4 cm.

**The V-dipole** bends the two legs to **120 degrees** and lays them **flat**. Flat, it hears the sky well and hears local stations on the horizon badly.

**Picture it.** Shine white light through a glass prism and it spreads into a strip of colors, each landing at its own place. The FFT is the prism: it spreads the sampled signal into a strip of frequencies, with position across the strip as frequency and brightness as power. Each color is a wavelength, the c / f term in the antenna equation, and red is a longer wave than blue just as 137 MHz is a longer wave than 145 MHz. Photograph the strip many times a second and stack the photos down a page, and you have the waterfall, one row per moment. Where the picture breaks: a prism shows every color at once, but the receiver sees only a slice as wide as its sample rate, and a strong signal just outside the slice can still leak in as a false stripe.

## 3. Bench demo (20 min)

### Stage 1: first light on a signal you know (12 min)

![What a pass looks like](diagrams/l4-bench-waterfall.svg)

1. **Driver.** The V4 needs the RTL-SDR Blog driver. Its README lists the steps for Linux, macOS and Windows, and says to remove any older `librtlsdr` first. Follow the section for your system at [github.com/rtlsdrblog/rtl-sdr-blog](https://github.com/rtlsdrblog/rtl-sdr-blog). On Linux it also has you blacklist the television driver `dvb_usb_rtl28xxu`, which otherwise claims the device.
2. **Install SDR++** from its releases page (its README warns Debian and Ubuntu users not to use the distribution's `sdrpp` package). Install **SatDump** from its releases page as well. You use it in the build task.
3. Screw the kit's dipole base onto the receiver's cable. Fit the two long telescopic elements, pull each out to about 75 cm, and stand the dipole upright indoors near a window.
4. In SDR++: choose the RTL-SDR source, press play, and tune to a strong local FM broadcast station (88 to 108 MHz). Choose the wide FM mode. **Predict first:** on the waterfall, will a broadcast station be a thin line or a band, and roughly how wide?
5. Raise and lower the gain slider. Watch the noise floor on the spectrum: find the setting where the station is clear and the floor has not started to rise. Write that gain down.
6. Tune to **137.9 MHz**. Between passes you should see only noise. Look for stripes that do not move: those are local interference. Write the frequency of any stripe within 200 kHz of 137.9.

### Stage 2: practice the measurement on made-up data (8 min)

Your first real recording should not be the first time you run the tools.

```
cd space-3-comms-satellites/code
python3 tools/make_practice_recording.py practice.wav
python3 tools/waterfall_report.py practice.wav --tuned 137.75 --signal 137.9 --slice 5
```

Read the table: `hump_db` is how far the band stands above the noise on a waterfall, `snr_db` is the signal's own power over the noise in its width, and the offset column slides from about +3,000 Hz to about -3,000 Hz. **This file is made-up noise shaped like a pass. It is not a satellite and never goes in your build record.** Delete it when done.

## 4. Build task (35 min, plus the pass itself)

Do Steps 1 to 3 in the session. Step 4 happens at the time of your pass, which may be another day.

### Step 1: check the target, today (5 min)

Satellites change frequency, switch off and fail. Before each attempt, check one current source and write in `pass-plan.md` the date, the source, the frequency and the symbol rate it gives.

| Target | Frequency | Mode | What was confirmed on 2026-12-08 |
| --- | --- | --- | --- |
| **Meteor-M N2-4** (primary) | **137.9 MHz**. Backup 137.1 MHz | LRPT: digital weather images, OQPSK, 72,000 symbols per second | A hobbyist's recording of 2026-11-21 on 137.9 MHz, made with a V-dipole and an RTL-SDR and decoded by SatDump, read in its repository |
| **Meteor-M N2-3** (fallback) | 137.9 MHz. Backup 137.1 MHz | The same | A hobbyist's report of receiving it on 2026-09-24. The same report says its transmit antenna is reported not to have opened fully, so its signal varies |
| International Space Station (extra, occasional) | 145.800 MHz | FM voice, and picture events | Frequency read as a search summary only. It transmits only during crew contacts and announced events |

**Not targets:** the NOAA-15, NOAA-18 and NOAA-19 satellites, whose analog pictures near 137 MHz fill older tutorials. Search summaries of NOAA's own notices say all three were decommissioned in 2025. The GOES satellites are alive but sit in geostationary orbit and need a dish.

Where to check: recent observations of the satellite on the SatNOGS network, the current SatDump satellite list, or a recent post from someone who received it. If your source says 137.1 MHz or 80,000 symbols per second, use what it says. Then fill `TARGET_KEY` and `TARGET_FREQ_MHZ` in `commslab/my_site.py`.

### Step 2: build the V-dipole (12 min)

![The V-dipole](diagrams/l4-build-v-dipole.svg)

1. Compute the leg length for the frequency you confirmed:

```
python3 tools/dipole.py --freq 137.9
```

2. **With the kit:** pull each long telescopic element out until it measures the computed length **from the center of the dipole base to the tip**. Open the two arms to 120 degrees. A sheet of paper folded to 120 degrees makes a gauge.
3. **From wire or rod, if you prefer:** two pieces of stiff wire or 3 mm rod of the computed length, fixed in a two-way screw terminal block, with the coax center wire under one screw and the coax shield under the other. This is the design as published.
4. Mount it **flat and level**, 1 m or more above the ground, with the open side of the V facing north or south. Keep the coax short and the receiver off the wet ground.
5. Measure both legs and the angle again once it is up. Write them in `pass-plan.md` and set `ANTENNA_LEG_CM` in `my_site.py`.

```
LEARNER=1 python3 -m pytest tests/test_learner_exercises.py -k lesson_4
```

### Step 3: set up the recording (10 min)

SatDump can record and decode in one program. Its menus differ between the 1.2 releases and the 2.0 development version: use the names in the quick start page for the version you installed.

1. Open the **Recorder**. Choose the RTL-SDR device. Set the sample rate to **1.024 MS/s** and the gain to the value you found in Stage 1.
2. Set the frequency to **137.75 MHz**: 150 kHz below the signal, so the receiver's own spike in the middle of the slice does not sit on it.
3. In the recording panel choose a baseband format your disk can hold. At 1.024 MS/s, 16 bit samples use about 4 MB per second: **a 15 minute pass is about 3.7 GB**. Eight bit samples halve that.
4. Record 20 seconds now, as a rehearsal, and measure it:

```
python3 tools/waterfall_report.py rehearsal.wav --tuned 137.75 --signal 137.9
```

   Use your own file name, and add `--rate 1024000` for a raw file. With no satellite up it should report **no signal**. If it reports one, you have local interference at 137.9 MHz: move the antenna or try the backup frequency's side of the band on the day.

5. Check the laptop clock against a time source. A clock 30 seconds wrong makes a good prediction look bad.
6. Cross-check your chosen pass in SatDump's tracking panel or in Gpredict. Write the second rise time in `pass-plan.md` next to yours.

The command line does the same job, as the hobbyist recording cited above did: `rtl_sdr -f 137750000 -s 1024000 -g 29.7 pass.cu8`, stopped with Ctrl+C. Use your own gain.

### Step 4: record the pass (the pass time plus 8 min)

1. Be set up 10 minutes early. Start recording **2 minutes before the predicted rise** and write down the start time to the second, in UTC.
2. Watch the waterfall. **Predict first, in writing:** the minute you expect to first see the band, and the minute it will be strongest.
3. Do not touch the gain during the pass. Stand still and away from the antenna, north or south of it and not under the satellite's path.
4. Stop 2 minutes after the predicted set. Then:

```
python3 tools/waterfall_report.py pass.wav --tuned 137.75 --signal 137.9 --csv measured.csv
```

5. Copy the printed table and a screenshot of the waterfall into `build-record/space-3/first-pass.md`. Keep the recording: Build Session B decodes it.

**If the report says no signal,** you still have a result. Write what the waterfall showed, then use the troubleshooting list in Build Session B before the next pass. The hobbyist record this lesson cites failed twice before it worked, and says why each time.

### Definition of done

- `pass-plan.md` has today's status check with its source, and the Lesson 4 learner test passes (**each leg within 1 cm** of the computed length).
- The rehearsal recording measures as **no signal** at 137.9 MHz.
- `first-pass.md` has a recording of one predicted pass in which `waterfall_report.py` shows the signal **detected in 6 or more slices in a row** (one minute), first seen **within 3 minutes of the predicted rise above 10 degrees**, at an offset **within 5 kHz** of the nominal frequency, with the best SNR in dB written down.

## 5. Predict and explain (10 min)

Predictions made above: the width of a broadcast station on the waterfall, and the minutes of first sight and best signal.

After the pass:

1. The band appeared later than the predicted rise. Give two reasons that have nothing to do with the prediction being wrong.
2. Your best SNR came at some elevation. Compare it with your Lesson 3 line for that elevation. The gap is real information: list what could raise or lower it (the assumed 37 dBm, your antenna, trees, local noise).
3. The offset column slid from positive to negative. At what time did it cross zero, and what should that time equal in your pass table?

Then explain the path of the signal from the antenna to the waterfall, block by block. Use the tutor prompt in [tutor/lesson-4.md](tutor/lesson-4.md).

## 6. Industry note (5 min)

Ground stations record the raw sampled signal as well as the decoded data, for exactly the reason you did: a recording can be decoded again with better settings, and it settles arguments about whether the fault was in the air or in the software. The format is described by its sample rate, center frequency, sample type and start time, and a recording without those four numbers is not usable evidence.

One way it could be better: those four numbers usually live in a file name or an operator's notes. Open formats now carry them in a small metadata file beside the recording. Do the same by hand: next to every recording you keep, save a text file with the tuned frequency, the sample rate, the format, the gain, the UTC start time and the antenna's dimensions.

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): satellite, date, predicted and actual first sight, best SNR, measured leg length. One photo: the antenna in place with the tape measure along one leg.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [RodeanAzari/ccsds-meteor-lrpt-receiver](https://github.com/RodeanAzari/ccsds-meteor-lrpt-receiver), README and `data/MANIFEST.md`, last changed 2026-11-24 (a Meteor-M N2-4 pass on 137.9 MHz recorded 2026-11-21 with a V-dipole, a low noise amplifier and an RTL-SDR at 1.024 MS/s tuned to 137.75 MHz, decoded by SatDump 1.2.2 with a peak SNR of 16.5 dB, after two attempts that did not decode)
- [gdamdam/meteor-satellite-reception](https://github.com/gdamdam/meteor-satellite-reception), reports dated 2026-09-23 and 2026-09-24 (Meteor-M N2-4 and N2-3 received at 137.900 MHz with a V-dipole of 53.4 cm arms at 120 degrees, level, opening north)
- [SatDump](https://github.com/SatDump/SatDump), last commit 2026-10-22, latest release tag 1.2.2: `README.md`, `docs/pages/QuickStart.md` (the Recorder and its Device, FFT, Processing, Recording and Tracking panels) and `resources/pipelines/Meteor-M.json` (frequencies and symbol rates)
- [SDR++](https://github.com/AlexandreRouma/SDRPlusPlus), last commit 2026-11-18 (`readme.md`: the warning about the Debian package, the RTL-SDR source module, the recorder)
- [Gpredict](https://github.com/csete/gpredict), last commit 2026-11-15, latest tag v2.7
- [rtlsdrblog/rtl-sdr-blog](https://github.com/rtlsdrblog/rtl-sdr-blog), last commit 2026-12-03 (the V4 needs this driver, installation steps, the television driver blacklist)
- [RTL-SDR Blog: a 137 MHz V-dipole](https://www.rtl-sdr.com/simple-noaameteor-weather-satellite-antenna-137-mhz-v-dipole/) (the design by Adam 9A4QV: 53.4 cm legs, 120 degrees, horizontal, north to south). Read as a search summary only. The dimensions match the report above, which was opened
- NOAA notices on the end of the POES satellites, for example [this NESDIS notice](https://www.nesdis.noaa.gov/news/legacy-orbit-noaa-decommissions-the-poes-satellite-constellation). Read as search summaries only

The leg length is arithmetic from `code/commslab/antenna.py`. No receiver was connected while this lesson was written: the recording steps come from the projects' own documentation and from the two hobbyist records. See [TO-VERIFY.md](TO-VERIFY.md).
