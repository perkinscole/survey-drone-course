# Module 9, Build Session A: ground range test

**Goal:** measure how received signal level, signal to noise ratio and delivery change with distance and antenna height at your own site, and put the measured numbers next to the Lesson 1 best case.

**Serves:** MR-9 (links with known margin). It also produces the site numbers that Lesson 4 and Build Session B use to decide where the relay goes.

**You need:**

- Node A (T114) on the laptop, Node M (T1000-E) fully charged. Node B stays at home today
- A pole 2 m or longer that stands on its own or can be tied to a fence post or a stake (a painter's pole, a broom handle and a stake), tape or a strap to hold Node M on it, a tape measure
- A straight path you may walk for 400 to 800 m from the pole: the trail or bank beside your survey site is best. A playing field works for the shorter marks
- A map viewer or a measuring wheel to set the marks
- Laptop with a charged battery, `~/mesh-venv` from Lesson 2, your `link-budget.md` from Lesson 1
- A small card that says "Radio range test. Back by (time)" to leave on the pole

**No aircraft and no flight battery today.** Walk only where you are allowed to walk. Stay on dry ground and out of the marsh, and keep to the wildlife limits in MR-10: if you see an active nest of a large bird near the path, choose another path. Every antenna stays on. Region, power and antennas stay as set in Lesson 2.

## 1. On the job (3 min)

Before a relay tower goes up, someone walks the route with a test transmitter and a receiver, and writes down the level every few hundred meters. The survey costs a day. The tower costs a season. The walk nearly always finds one thing the map did not show: a dip, a wet stand of trees, a building. Today you do that survey at the scale of your site.

## 2. Build task (70 min)

![Range walk](diagrams/bsa-range-walk.svg)

**How the measurement works.** From the laptop, `mesh_logger.py` sends numbered direct messages from Node A to Node M. Node M answers each one with an **ACK** (acknowledgment). The tool counts the ACKs that came from M itself, and records the level (RSSI, received signal strength indication, in dBm) and the SNR (signal to noise ratio, in dB) at which A heard each ACK. A probe counts as delivered only when both directions worked.

### Part 1: set up and predict (15 min)

1. Set six marks along your path at **25, 50, 100, 200, 400 and 800 m** from where the pole will stand. Measure them on the map or with the wheel. If your path is shorter, stop at the last mark you can reach and note it. Write the latitude and longitude of the pole and of the farthest mark.
2. Fix Node M to the pole, flat face toward the path, **2.0 m** above the ground. Measure the height. Switch it on. Leave the card on the pole.
3. Decide how you carry Node A: antenna upright, at a height you can repeat. Measure that height (the diagram assumes 1.3 m). Hold it the same way at every mark, with **your body not between the two nodes**.
4. **Predict.** In `build-record/test-cards/mesh-range-walk.md` make this table and fill the first three columns before you walk:

| Mark m | Best-case dBm (calculator) | My predicted dBm | Measured mean RSSI dBm | Mean SNR dB | Delivered of 6 |
| --- | --- | --- | --- | --- | --- |

   The best case for each mark:

```
cd module-9-radio-mesh/code
python3 tools/link_budget.py --distance 100 --h-tx 2.0 --h-rx 1.3 --tx-dbm 22
```

   Use the transmit power you recorded for the T1000-E in Lesson 2 in place of 22 if you found one. For your own prediction, take the best case and subtract the "antenna and board loss" you measured for Node M at 4 m in Lesson 2. Also write one sentence: at which mark, if any, you expect the first lost probe.

5. Check the link before you walk. Standing 5 m from the pole:

```
python3 tools/mesh_logger.py --probe '!M-ID' --label 5 --count 3 --interval 15 --out walk-heard.csv --probes-out walk-check.csv
```

   Three results of `ack`. If not, fix that now.

### Part 2: the walk, pole at 2.0 m (25 min)

At each mark, stop, face the pole, and run:

```
python3 tools/mesh_logger.py --probe '!M-ID' --label 25 --count 6 --interval 20 --out walk-heard.csv --probes-out walk-2m.csv
```

Change `--label` to the mark's distance each time. Each run takes about two minutes. Stand still while it runs. The files are appended to, so one file holds the whole walk.

At each mark also write one line in the test card: what is between you and the pole (open, reeds, a bank, trees, a bend).

If two marks in a row deliver nothing, stop walking out. You have found the edge.

### Part 3: the pole lowered (15 min)

Walk back. Move Node M down to **0.3 m** above the ground on the same pole. Measure it.

**Predict first:** the flat ground model says the received level follows the product of the two antenna heights. Going from 2.0 m to 0.3 m is a factor of 6.7 in height. Write down what that is in dB before you run anything. (Each doubling of one height is worth 6 dB.)

Then repeat the probes at the **100 m and 200 m** marks, into a different file:

```
python3 tools/mesh_logger.py --probe '!M-ID' --label 100 --count 6 --interval 20 --out walk-heard.csv --probes-out walk-0.3m.csv
```

Collect Node M and the pole when you are done.

### Part 4: the report (15 min)

```
python3 tools/range_report.py walk-2m.csv --h-base 2.0 --h-walker 1.3 --tx-dbm 22
python3 tools/range_report.py walk-0.3m.csv --h-base 0.3 --h-walker 1.3 --tx-dbm 22
```

1. Copy the measured columns into the test card table.
2. The report prints a **fitted path loss exponent n**. Write it next to the n you fitted from your SiK readings in Lesson 1.
3. For 100 m and 200 m, write the difference in mean RSSI between the pole at 2.0 m and at 0.3 m, next to your prediction.
4. Open `build-record/mission/link-budget.md`. In the "pole to ground" row, fill the **Measured received dBm** column with the reading from the mark nearest your distance D. Add a line under the table: "site loss beyond best case at D: ___ dB".
5. Copy `walk-2m.csv`, `walk-0.3m.csv` and `walk-heard.csv` into `build-record/test-cards/`. They hold node ids and signal levels, no channel key.

**Reading the numbers.** RSSI and SNR are measured by Node A on the ACK it received, so they describe the M to A direction. When SNR is well above 0, RSSI is the signal. When SNR falls to 0 or below, the signal is weaker than the noise and the RSSI figure stops falling, because the receiver is now reporting mostly noise. **At the far marks, trust SNR and the delivery count, not RSSI.**

### Definition of done

- The test card has a row for every mark you reached, with the prediction written before the measurement, the **mean RSSI, mean SNR and delivered count out of 6**.
- You have a **fitted exponent n** for your site and the measured **dB change from lowering the pole** at two marks, each next to its prediction.
- `link-budget.md` has a measured level in the pole to ground row and the site loss in dB.
- The three CSV files are in the build record.

## 3. Predict and explain (10 min)

1. Your predicted and measured levels at 25 m: how many dB apart? At 400 m? If the gap grows with distance, what does that say about the ground between the marks?
2. The flat ground model predicted about 16 dB for the pole change. What did you measure at 100 m and at 200 m? If they differ from each other, look up the break distance for your two heights with the calculator and say which side of it each mark is on.
3. At your farthest delivered mark, how many dB of SNR were left? Long Fast decodes below 0 dB. What does that tell you about how much farther the edge is?
4. Was your first lost probe where you said it would be?

Then explain your table to the tutor in [tutor/lesson-2.md](tutor/lesson-2.md), which covers this session as well.

## 4. Industry note (5 min)

This is a **site survey**, sometimes called a drive test: a known transmitter, a calibrated receiver, a route, and a log of level against position. Its output is a correction to the planning model for that place. Published models for built-up and wooded ground began as fitted curves through exactly this kind of walk.

One way it could be better: surveys are usually done once, in one season. Your site is a marsh. Reeds stand tall and green in August and are dry or flattened in March. If you repeat the walk in the other season you will have a number few planning tools hold: what a reed bed costs at 915 MHz, at your site, in dB.

## 5. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): farthest mark with 6 of 6 delivered, fitted n, and the dB cost of lowering the pole. One photo: Node M on the pole with the tape measure showing its height.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [Meshtastic: Range tests](https://github.com/meshtastic/meshtastic/blob/master/docs/about/overview/range-test.mdx) and [Antenna testing](https://github.com/meshtastic/meshtastic/blob/master/docs/hardware/antennas/testing.mdx) (range depends on height and a clear Fresnel zone, compare antennas by RSSI and SNR at a fixed distance)
- [Meshtastic: Mesh broadcast algorithm](https://github.com/meshtastic/meshtastic/blob/master/docs/about/overview/mesh-alg.mdx) (a direct message is acknowledged by its destination)
- [Meshtastic Python library](https://github.com/meshtastic/python), version 2.7.11 (the `rxRssi` and `rxSnr` fields on every received packet, `sendText` with `wantAck`)
- [Meshtastic: Radio Settings](https://github.com/meshtastic/meshtastic/blob/master/docs/about/overview/radio-settings.mdx) (the 153 dB link budget for Long Fast)

The path loss predictions are arithmetic from `code/meshlab/linkbudget.py`. The probe method has not been run on real nodes: the 4 m calibration in Lesson 2 and step 5 of Part 1 are your check on it. See [TO-VERIFY.md](TO-VERIFY.md).
