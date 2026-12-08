# Module 9, Lesson 4: The airborne relay

**Goal:** fit the relay node to the aircraft as a self-powered payload, prove by measurement that it and the aircraft's other radios do not disturb each other, and send "photo taken" positions from the Raspberry Pi over the mesh.

**Serves:** MR-8 (takeoff weight 2.0 kg or less with the node on), MR-7 (flight time with the added weight), MR-9 and MR-11 (the control link, telemetry, GPS and Remote ID keep working with one more transmitter on board), MR-6 (the notice carries the same position stamp the logger wrote).

**You need:**

- The aircraft, props off, payload fitted, charged battery, ground station on the laptop
- Node M (T1000-E) charged, its magnetic cable, the small pouch, hook and loop strap and lanyard from [parts.md](parts.md)
- Node A on the laptop
- Kitchen scale (1 g), ruler, your Module 5 weight and balance sheet and `build-record/parts/weight_budget.csv`
- Your Module 2 Lesson 3 interference table and antenna drawing
- SSH to the Pi, multimeter
- A place outdoors where the aircraft gets a GPS position and you can carry it 60 m

> **Safety check.** Do the power check in [SAFETY.md](../SAFETY.md) before connecting a battery. Props off.

Radio rules as in Lesson 2. Nothing in this lesson flies.

## 1. On the job (3 min)

An integration engineer is handed "one more small radio" for an aircraft three weeks before a campaign. It weighs 30 grams and has its own battery, so the weight and power reviews take a minute each. The radio review takes two days: the new transmitter is 20 cm from a receiver in the same band, and nobody knows what each does to the other until someone measures it with everything switched on. Adding a radio to an aircraft is a radio problem first.

## 2. Concept (12 min)

A relay in the air helps for one reason: **height**. From Lesson 1, each doubling of one antenna's height is worth 6 dB over flat ground, and a high node also looks over banks and trees that block a ground path.

![Airborne relay](diagrams/l4-concept-airborne-relay.svg)

The aircraft does not go anywhere to do this. It climbs over the launch spot and holds there, in sight. **Only the radio path gets longer.**

What the relay costs the aircraft:

- **Weight.** Every gram counts against MR-8 and shortens the hover. You weigh it and rerun the Module 3 budget.
- **Balance.** A mass away from the center moves the center of gravity (CG). Module 5 set a 5 mm target.
- **A transmitter in the same band as telemetry.** The SiK radio and the mesh node both use 902 to 928 MHz. A receiver a few centimeters from a transmitter in its own band can be **desensitized**: the strong nearby signal swamps its input, and it loses weak signals even on other frequencies in the band. This works in both directions. The cure is distance between the antennas, and the proof is a measurement with both switched on.
- **Noise near the GPS.** Any electronics can radiate near 1575 MHz. You repeat the Module 2 satellite count check.
- **Magnets.** The T1000-E's cable holds on magnetically, so expect magnetic material in the card. The compass sits in the GPS mast. You check the heading with the card on and off.

**Power.** The node runs on **its own battery** and has no wire to the aircraft. A fault in it cannot reach the flight battery or the autopilot, and it keeps relaying after the aircraft lands.

**Retention.** Anything that can fall from an aircraft needs two independent holds. Here that is a strap and a lanyard.

**The photo notice.** On the bench, and when you carry the aircraft, the Pi can send a short text each time the logger takes a photo: `PH,12,42.23012,-71.34012,60` is photo 12, its latitude, longitude and height. It is a progress report for a person on the ground. It is sent as a broadcast, nothing waits for a reply, and a lost notice loses nothing: the photo and its position are already on the SD card.

The notice link uses a USB cable held by magnets. That is not a flight connector. **In flight the node rides alone and only relays.**

**Picture it.** Think of two people on opposite sides of a tall hedge who cannot hear each other, and a third person on a stepladder between them who repeats what each one calls out. The person on the ladder is Node M on the aircraft and the ladder is the hover height: nobody moves closer, the path just clears the hedge. Now put a second person on the same ladder talking loudly into a megaphone, which is the SiK radio: the relayer's ears are swamped and faint calls are missed even though they are at a different pitch, and that is desensitization. The cure is the same in both cases, more distance between the two, and the proof is to listen with the megaphone on and then off. Where the picture breaks: the ladder shows only the looking over part of height, and the 6 dB for each doubling of height over flat ground comes from the ground reflection in Lesson 1, which the hedge does not show.

## 3. Bench demo (20 min)

### Weigh, place, hold (battery disconnected)

![Node placement](diagrams/l4-bench-node-placement.svg)

1. **Predict:** the weight of the card with its pouch, strap and lanyard, and how far the CG will move if it sits 120 mm ahead of the center. Part 5 gives the sum.
2. Weigh the card alone, then with pouch, strap and lanyard. Write both in grams. Add a row to `build-record/parts/weight_budget.csv` (group `payload`) and rerun the Module 3 tool:

```
python3 module-3-propulsion-airframe/code/weight_budget.py build-record/parts/weight_budget.csv
```

   Takeoff weight must stay at **2000 g or less** (MR-8). Write the new margin.

3. Choose the position by the rules in the diagram, in order. Under the front of the rails usually satisfies all five. Put the card in the pouch, strap the pouch to the rail, and tie the lanyard through the pouch's loop and around a rail with a knot you have pulled hard on. The lanyard must be short enough that a loose pouch cannot reach a propeller.
4. Measure and add to your Module 2 antenna drawing: **d1** node to SiK antenna, **d2** node to GPS mast, **d3** node to ExpressLRS antenna, in millimeters.
5. Hold the aircraft by the pouch alone and shake it gently. Then release the strap and let the lanyard take it. Neither may let go.
6. Balance check as in Module 5 Lesson 2. If the CG moved more than 5 mm from the motor center, slide the battery to bring it back and mark the new battery position. Fill in a new copy of the weight and balance sheet: this is a configuration change.

## 4. Build task (35 min)

Outdoors, GPS position held, props off. Node M at its Lesson 2 settings (Long Fast, default power): that is the worst case for the aircraft's other radios.

### Step 1: what the node does to the aircraft (12 min)

Copy the Module 2 Lesson 3 payload comparison table into `build-record/test-cards/mesh-node-integration.md` and add two rows:

| Reading | Node off | Node on and transmitting | Change |
| --- | --- | --- | --- |
| GPS satellites | | | |
| HDOP | | | |
| `noise` (laptop radio) | | | |
| `remnoise` (aircraft radio) | | | |
| Compass heading, aircraft not moved | | | |
| Receiver link quality or RSSI shown by the ground station | | | |

1. **Node off** (hold its button to shut it down, leave it in the pouch). Power check, battery on, transmitter on. Wait 3 minutes after the 3D fix. Fill the first column.
2. **Node on.** Switch it on in place. From the laptop, 10 m away, make it transmit every 10 seconds for 3 minutes:

```
cd module-9-radio-mesh/code
python3 tools/mesh_logger.py --probe '!M-ID' --label onboard --count 18 --interval 10 --probes-out l4-probes.csv
```

   Each probe makes Node M send an ACK. While it runs, fill the second column. Watch `remnoise` for the highest value it reaches.

**Limits** (the first two are from Module 2, the third is a course target): satellites change by **2 or fewer**, `remnoise` rises by **10 counts or fewer**, heading changes by **3 degrees or less**. The telemetry link must stay connected and the receiver reading must not fall. If a limit fails, move the node farther from that antenna (or, for heading, farther from the mast) and repeat.

### Step 2: what the aircraft does to the node (6 min)

The telemetry radio transmits all the time, 20 cm from the node. A traceroute shows the SNR at which **Node M heard Node A**.

1. Aircraft powered, telemetry connected. Run `meshtastic --traceroute '!M-ID'` twice, 40 seconds apart. Write the SNR toward M.
2. Disconnect the flight battery. Wait 10 seconds. Run it twice again.

Write both in the test card. If the SNR toward M is more than 6 dB lower with the aircraft powered, the node is being desensitized: increase d1 and repeat. If both read 10 dB or more at this distance the test is not sensitive: walk Node A away until the powered-off reading is under 5 dB, and repeat.

### Step 3: photo notices from the Pi (17 min)

![Notice data flow](diagrams/l4-build-notice-dataflow.svg)

1. **Work out the interval.** A notice is at most 32 bytes. Allow for one relay repeat:

```
python3 tools/airtime.py --bytes 32 --transmissions 2 --max-percent 5
```

   Read `min_interval_s` on your preset's row, round it **up** to a whole number of seconds, and set `NOTIFY_MIN_INTERVAL_S` in `code/meshlab/my_site.py`. Then:

```
LEARNER=1 python3 -m pytest tests/test_learner_exercises.py -k lesson_4
```

2. Copy this module's `code/` folder to the Pi (`scp -r` or pull the repository there). On the Pi:

```
~/payload-venv/bin/pip install "meshtastic[cli]"
~/payload-venv/bin/python tools/photo_notify.py ~/survey-data/run_NNN/photos.csv --dry-run --idle-stop 5
```

   Use a run folder from Module 2. The dry run prints the notices it would send and transmits nothing.

3. Battery off. Take Node M out of the pouch and connect it to a USB port on the Pi with the magnetic cable. Tape the cable so it cannot pull off. Power check, battery on.
4. **The Pi's supply now also charges the card.** Measure between Pi pin 2 and pin 9 as in Module 2 Build Session A, and run `vcgencmd get_throttled`. You need **4.80 V or more** and `throttled=0x0`.
5. On the laptop, with Node A, start listening:

```
python3 tools/mesh_logger.py --out l4-heard.csv --seconds 600
```

6. On the Pi, start the Module 2 logger and then the notifier on the run it is writing (the newest `run_` folder):

```
~/payload-venv/bin/python tools/photo_notify.py ~/survey-data/run_NNN/photos.csv --port /dev/ttyACM0 --idle-stop 60
```

   `/dev/ttyACM0` is the usual name for the node. It is not `/dev/serial0`, which is wire W3 to the autopilot.

7. Carry the aircraft, props off, 60 m along a line and back at a walk, as in the Module 2 walk test. The logger takes a photo each trigger distance. The notifier sends one notice per interval and passes over the photos in between.
8. Stop both. On the laptop:

```
python3 tools/notice_table.py l4-heard.csv
```

   For each notice, find the row with the same `seq` in the Pi's `photos.csv` and compare latitude and longitude.

9. Battery off. Remove the cable. Put Node M back in its pouch, strapped and tied.

### Definition of done

- The new row is in `weight_budget.csv`, takeoff weight is **2000 g or less**, CG is within **5 mm**, and the pouch held on strap alone and on lanyard alone.
- d1, d2 and d3 are on the drawing.
- With the node transmitting: satellites changed by **2 or fewer**, `remnoise` by **10 counts or fewer**, heading by **3 degrees or less**, and telemetry stayed connected. The traceroute SNR toward M with the aircraft on and off is written down and within 6 dB.
- The laptop logged **3 or more notices**, each matching its `photos.csv` row to **5 decimal places**, no two closer together than your interval.
- Pi supply **4.80 V or more** with the card connected, `throttled=0x0`.

## 5. Predict and explain (10 min)

**The prediction.** CG shift = added mass x its distance from the center / total mass. For a 45 g pouch 120 mm ahead of center on a 1900 g aircraft that is 45 x 120 / 1900, about 2.8 mm. Do the sum with your own three numbers before step 6 of the bench demo.

After measuring:

1. Measured CG shift against predicted. If they differ by more than 2 mm, which of your three numbers is the weak one?
2. Which reading moved most when the node transmitted? Which antenna is nearest the node? Are those two facts connected?
3. Your notifier passed over most photos. Work out what share of photos got a notice. What would you change, and what would it cost in airtime, to notify every photo?
4. Why does the notice go out as a broadcast with no acknowledgment, when your probes used direct messages with one?

Then explain to the tutor why the node has its own battery and two holds. Use [tutor/lesson-4.md](tutor/lesson-4.md).

## 6. Industry note (5 min)

Fitting a new transmitter to an aircraft triggers an **electromagnetic compatibility** check, often run as a source and victim matrix: every transmitter is switched on in turn while every receiver is watched for a change. Aircraft programs do it to written standards before first flight, and again after any change to antennas or wiring.

One way it could be better: the matrix is usually pass or fail at one moment on the ground. Your Step 1 table holds numbers, so you can do what the matrix does not: keep it, repeat it after any change to the payload, and see a slow drift (a ribbon cable that has moved, a ground strap working loose) before it becomes a failure.

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): node weight as fitted, new takeoff weight and margin, the largest change in the interference table, notices received out of notices sent. One photo: the node in its pouch under the rails with strap and lanyard both visible.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [Meshtastic: SenseCAP Card Tracker T1000-E](https://github.com/meshtastic/meshtastic/blob/master/docs/hardware/devices/seeed-studio/sensecap/card-tracker.mdx) (built-in battery and GPS, magnetic cable, button functions)
- [Meshtastic Python library](https://github.com/meshtastic/python), version 2.7.11 (`SerialInterface`, `sendText`, the `meshtastic.receive` topic)
- [Meshtastic: Traceroute](https://github.com/meshtastic/meshtastic/blob/master/docs/configuration/module/traceroute.mdx) (SNR at each hop in both directions)
- [Meshtastic: Mesh broadcast algorithm](https://github.com/meshtastic/meshtastic/blob/master/docs/about/overview/mesh-alg.mdx) (broadcasts and implicit acknowledgment)
- [ArduPilot: SiK Radio advanced configuration](https://ardupilot.org/copter/docs/common-3dr-radio-advanced-configuration-and-technical-information.html) (`noise` and `remnoise`)
- [Holybro: SiK Telemetry Radio V3](https://docs.holybro.com/radio/sik-telemetry-radio-v3) (902 to 928 MHz, 20 dBm)
- [ArduPilot: Compass calibration](https://ardupilot.org/copter/docs/common-compass-calibration-in-mission-planner.html)
- [14 CFR 107.23](https://www.ecfr.gov/current/title-14/section-107.23) (no object may be dropped from a small unmanned aircraft in a way that creates an undue hazard: the reason for two holds)
- Module 2 Lesson 3 and Build Session A of this course (the satellite and `remnoise` limits, the 4.80 V limit), and Module 5 Lesson 2 (the 5 mm CG target)

The 3 degree heading limit and the 6 dB SNR limit are course targets, not published limits. The T1000-E's weight is not stated here because it was not read at a source: you weigh it. See [TO-VERIFY.md](TO-VERIFY.md).
