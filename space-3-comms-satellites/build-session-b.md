# Space 3, Build Session B: decode real data from a real satellite

**Goal:** turn a recording of a satellite pass into decoded data (a weather image with frame counts), and write a report that sets four predictions beside four measurements: pass time, Doppler shift, signal to noise ratio, and what was decoded.

**Serves:** the module's main deliverable. This is the session where the link budget, the pass prediction and the antenna are all tested at once by something you do not control.

**You need:**

- Your recording from Lesson 4 with its notes (tuned frequency, sample rate, format, gain, UTC start time), and `measured.csv`
- Your `pass-plan.md` and `predicted.csv` from Lesson 3
- The receiver, the V-dipole and its pole, for a second pass if one falls inside the session
- Laptop with SatDump installed and `~/mesh-venv`, 5 GB of free disk space

**This module only receives.** Nothing today transmits.

**Safety.** As in Lesson 4: the pole stays clear of overhead power lines, and you do not set up outdoors with lightning about.

**If Lesson 4 gave you no signal,** start at Part 3 and come back to Parts 1 and 2 with a new recording. First attempts often fail. The hobbyist record this session leans on shows two failed recordings before the one that decoded, with the reason written next to each.

## 1. On the job (3 min)

After a launch, the first pass over the ground station is watched by the whole team. Someone has to say, within minutes, whether the spacecraft is alive, and say it from evidence: carrier seen at the predicted time, Doppler on the predicted curve, frames locking, telemetry that parses. "We got something" is not a report. A table of predicted against measured, with the recording attached, is.

## 2. Build task (70 min)

**The new idea today is error correction.** The satellite does not send the picture's bits bare. It sends about twice as many, built from the data by arithmetic, so the receiver can repair bits that noise flipped. Your decoder shows two stages: a **Viterbi** decoder that undoes a code doubling every bit, and a **Reed-Solomon** decoder that repairs up to 16 wrong bytes in each block of 255. Data comes out in fixed blocks called **frames** (SatDump counts them as CADUs, 1,024 bytes each). **A frame is either fully repaired or thrown away**, which is why a weak pass gives an image with clean stripes and black gaps, not a noisy picture.

![From recording to image](diagrams/bsb-decode-chain.svg)

**Picture it.** Spell a name over a bad phone line by saying "B as in Bravo, O as in Oscar". Each letter is sent as a whole word, so a crackle that eats half the word still leaves the letter clear. The letter is a data bit, the word is the coded bits sent for it, the crackle is a burst of noise, and the extra length of the call is the halved data rate you pay for the code. Where the picture breaks: a listener guesses from the sound of the word, but Reed-Solomon repairs a block by exact arithmetic and has a hard limit, so 16 bad bytes are fixed perfectly and 17 lose the whole frame.

Keep one file as you go: `build-record/space-3/satellite-reception-report.md`.

### Part 1: decode the recording (20 min)

1. Open SatDump's offline processing (the Processing window in version 2, the offline processing tab in 1.2). Choose:
   - Pipeline: **METEOR M2-x LRPT 72k** (use the 80k pipeline if your Lesson 4 status check said 80,000 symbols per second)
   - Input level: baseband
   - Your recording, its sample rate (1.024 MS/s) and its sample format
   - A **frequency shift of -150 kHz**, because you tuned 150 kHz below the signal. If you tuned to 137.9 MHz itself, the shift is 0
2. **Predict first:** from your Lesson 4 `waterfall_report` table, for how many minutes was the SNR high enough to lock? Write a number of minutes and a number of frames. At 72,000 symbols per second with every bit doubled, one 1,024 byte frame takes about 114 ms, so one minute of solid lock is about 530 frames.
3. Press start. Watch three things and write each down:
   - the **constellation**: four tight clumps mean lock, a ring or a blob means none
   - the **SNR** and **peak SNR** on the demodulator's signal panel, and its frequency readout
   - the decoder's state and the **frame count** at the end
4. Open the output folder. Find the `MSU-MR` images, one grey picture per instrument channel. Look for something you can name: a coastline, the Great Lakes, a cloud band.
5. The same job from the command line, if you prefer it. This follows the form in SatDump's README and was not run for this course. Version 2 adds the word `pipeline` after `satdump`. Check `satdump --help`:

```
satdump meteor_m2-x_lrpt baseband pass.cu8 decoded --samplerate 1.024e6 --baseband_format cu8 --freq_shift -150000
```

### Part 2: predicted against measured (25 min)

Fill this table in the report. Every row has a prediction you wrote down before the pass.

| Quantity | Predicted (from) | Measured (from) | Difference |
| --- | --- | --- | --- |
| Time the signal first appeared, UTC | rise above 10 degrees (`pass-plan.md`) | first detected slice, plus your recording start time (`waterfall_report.py`) | seconds |
| Time of strongest signal, UTC | peak of the pass | slice with the best SNR | seconds |
| Doppler swing, Hz | first to last point of `predicted.csv` over the same minutes | `doppler_compare.py` | Hz |
| Time error of the Doppler curve, s | 0 | `doppler_compare.py` best fit | seconds |
| Receiver frequency error, Hz and ppm | within a few ppm for a receiver with a temperature compensated oscillator | `doppler_compare.py` best fit | |
| Best SNR, dB | `sat_link.py` row for the peak elevation | `waterfall_report.py`, and SatDump's peak SNR | dB |
| Frames decoded | your Part 1 guess | SatDump's count | frames |

1. Run the Doppler comparison, with the UTC time your recording began:

```
cd space-3-comms-satellites/code
python3 tools/doppler_compare.py measured.csv predicted.csv --start 2026-12-20T15:41:07
```

2. Read its three results. The **time shift** tests the pass prediction. The **frequency error** is your receiver's own, and should be the same on every pass. The **scatter** is how well a band 110 kHz wide can be centered by eye or by this tool: expect some hundreds of hertz.
3. Work the link budget backwards. Take your measured best SNR and the `sat_link.py` line for that elevation. If you measured 6 dB less than predicted, then either the satellite's EIRP is 6 dB below the assumed 37 dBm, or your antenna, cable, surroundings and local noise cost 6 dB, or some of each. Write which you think it is and one measurement that would separate them.
4. Under the table, write what was decoded in plain words: which satellite, how many frames, which image channels, and what you can recognize in the picture.

### Part 3: troubleshooting, and the second pass (15 min)

Work down this list in order. Each line says what the evidence looks like.

| What you see | Likely cause | Check |
| --- | --- | --- |
| Nothing at all on the waterfall, at any frequency, and no FM broadcast stations either | Driver, cable or antenna connection | Repeat Lesson 4 Stage 1 |
| Broadcast stations fine, nothing near 137.9 MHz at pass time | Wrong time, wrong satellite, transmitter off or on the backup frequency | Clock, age of the elements, your status check. Look at 137.1 MHz in the same recording: it is inside the slice |
| A faint band at the right time, hump under 3 dB, no lock | Too little signal: low pass, antenna low or tilted, obstructions, gain too low | Pick a pass above 45 degrees, raise the antenna, check both legs and the angle |
| A band, and the noise floor jumps or the whole display fills with stripes | Too much gain, or a strong local signal overloading the receiver | Lower the gain. `waterfall_report.py` prints the share of clipped samples for `.cu8` files |
| A steady stripe or hump near 137.9 MHz with no satellite up | Local interference | Move away from buildings, chargers and screens. Put your phone in airplane mode |
| Clear band, hump above 6 dB, still no lock | Wrong symbol rate, wrong sample rate entered, or wrong frequency shift | Try the 80k pipeline. Re-read your recording notes |
| Lock for a minute or two only | Normal on a first pass. The signal is weakest at both ends | Count the frames, compare with the SNR table |

Then, if a pass is due in the session, record it with **one change** from the list and decode it. If none is due, write in the report which single change you will make and which pass you will try it on.

**If the passes keep failing after three attempts with a visible band,** the one part to consider buying is a low noise amplifier with a 137 MHz filter, fitted at the antenna end of the cable. The decoded recording this module cites used one. It is in [parts.md](parts.md) as optional. A report with three failed passes, each with its evidence and its changed variable, still meets most of the definition of done below, and says so.

### Part 4: finish the report (10 min)

The report has, in this order: the target and your status check, the antenna as built (leg length, angle, height, direction), the recording notes, the Part 2 table, one image, the waterfall screenshot, and five lines on what you would change.

### Definition of done

- A recording of a predicted pass decoded by SatDump with a **frame count above zero** and **one image in which you can name a feature**, saved in the build record.
- The Part 2 table filled in, with the signal's first appearance **within 3 minutes** of the predicted rise above 10 degrees, and the Doppler curve fitted with a time error **under 60 seconds**.
- Measured best SNR written next to the predicted SNR, with the gap in dB and your explanation of it.
- If no pass decoded: three attempts in the report, each with its waterfall evidence, the row of the troubleshooting table it matched, and the one variable changed for the next. Say plainly that the decode is still open.

## 3. Predict and explain (10 min)

Predictions made above: minutes of lock and the frame count.

After the work:

1. Your image has black bands. Using the SNR table, at what SNR did frames stop arriving? That number is your receiver's real threshold for this signal.
2. The fitted frequency error was some hundreds of hertz. How many parts per million is that at 137.9 MHz, and why does it not matter to the decoder?
3. The Doppler swing you measured was smaller than the full swing in Lesson 3's model. Why? (Look at where in the pass your first and last detected slices fall.)
4. What single change would add the most frames: 3 dB more antenna gain, a pass 20 degrees higher, or a quieter site? Use your own numbers.

Then explain the whole chain aloud, from the satellite's scanner to the picture on your screen. Use the tutor prompt in [tutor/lesson-4.md](tutor/lesson-4.md), which covers this session as well.

## 4. Industry note (5 min)

The format you decoded is not a hobby format. The frames, the two error correcting codes and the packet layout are built on the recommendations of the Consultative Committee for Space Data Systems (CCSDS), the standards body that space agencies use so that one agency's ground station can read another's spacecraft. The decoder you ran is the same kind of chain a professional station runs: demodulate, synchronize, correct, count.

One way it could be better: a pass report usually records that data arrived, and the margin it arrived with is lost. You measured the SNR at which frames stopped. Kept over many passes, that one number shows a receiver slowly getting worse (a corroding connector, a new noise source next door) long before a pass fails outright.

## 5. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): satellite, date, frames decoded, best SNR against predicted, time error of the pass in seconds. One photo: the decoded image on your screen with the antenna visible behind it if you can.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [RodeanAzari/ccsds-meteor-lrpt-receiver](https://github.com/RodeanAzari/ccsds-meteor-lrpt-receiver), README, `docs/signal-spec.md` and `data/MANIFEST.md` (the signal as read from SatDump's source: OQPSK, 72,000 symbols per second, a rate one half convolutional code, Reed-Solomon (255,223) with interleave 4. Three recordings: two that did not decode, with a gain of 3.7 dB and then a clipping gain of 12.5 dB with local interference, and one at 29.7 dB that gave 4,583 frames and a peak SNR of 16.5 dB. The command `satdump meteor_m2-x_lrpt cadu`)
- [gdamdam/meteor-satellite-reception](https://github.com/gdamdam/meteor-satellite-reception) (frames of 1,024 bytes, one about every 114 ms, Viterbi and Reed-Solomon, a negative frequency shift in SatDump for a signal recorded above the tuned frequency, images with black bands where rows were lost)
- [SatDump](https://github.com/SatDump/SatDump): `README.md` (offline processing steps and the command line form), `resources/pipelines/Meteor-M.json` (the 72k and 80k pipelines), `src-core/pipeline/modules/demod/module_demod_base.cpp` (the `freq_shift` parameter, the SNR and frequency readouts)
- [CCSDS](https://public.ccsds.org) (the standards body). Named only. Nothing is quoted from its documents

That Reed-Solomon (255,223) repairs up to 16 bytes per block is arithmetic: half of 255 minus 223. No recording was decoded while this session was written. See [TO-VERIFY.md](TO-VERIFY.md).
