# Module 9, Build Session B: mesh fault hunt and relay test

**This is the module's fault hunt.** You find faults in your own mesh from its logs, then measure what a raised relay adds: on the ground, on a pole, and, if you are legal to fly, under the hovering aircraft.

**Goal:** know what each common mesh fault looks like from one laptop, and finish with a measured delivery rate for the same link with the relay down, on a mast, and in the air.

**Serves:** MR-9 and MR-11 (the flight part runs inside the existing flight rules and the Module 5 test card method), MR-7 and MR-8 (the hover is flown at the weight recorded in Lesson 4, inside the flight time limit).

**You need:**

- Nodes A, B and M, two USB-C data cables, B's power bank, M charged, M's pouch, strap and lanyard
- Laptop with `~/mesh-venv`, your private `mesh-baseline.json` from Lesson 2
- The pole from Build Session A, able to hold Node M at **3 m**, tape measure
- A site with dry open ground and a place 100 to 300 m away where Node B can sit low with a bank, a rise or a building between it and you. Your launch spot is ideal
- A card for Node B: "Radio test. Back by (time)"
- Four slips of paper
- For Part 4 only: the aircraft, everything the flight check in [SAFETY.md](../SAFETY.md) lists, and the card in [templates/test-card-relay-hover.md](templates/test-card-relay-hover.md)

> **Safety check.** Parts 1 to 3 use no flight battery and the aircraft stays in its case. Part 4 is a flight: do the power check and the flight check in [SAFETY.md](../SAFETY.md). **Props on in Part 4 only.**

**Rules for planting faults.** Plant only the faults on this page. Each leaves every antenna on, the region inside the US band and the power at or below its Lesson 2 value. **Never remove an antenna from a powered node, and never power a node that has no antenna.** That fault is in this session as a description only.

## 1. On the job (3 min)

A relay that worked in the workshop is silent on the riverbank. The crew has one laptop, one hour of light and three radios that all show a green light. The technician who has seen each fault once, on purpose, reads two columns of a log and knows which node to pick up. Then the same technician has to answer the question the project lead actually asked: was the relay worth carrying? That takes a controlled comparison, not an impression.

## 2. Build task (70 min, plus the flight)

![Fault map](diagrams/bsb-fault-map.svg)

Keep a table in `build-record/test-cards/mesh-fault-hunt.md`:

| Fault | Predicted symptom | First evidence (exact log row or message) | Check that pinned it | Minutes to find |
| --- | --- | --- | --- | --- |

### Part 1: two signatures (12 min)

You know these two are in. The value is committing to what each will look like.

**S1. Notices sent with hop limit 0.** A script option copied from a bench test into the field.

1. Plug both T114s into the laptop. Find which port is which (`meshtastic --port PORT --info` and read the owner name).
2. In one terminal, listen on Node A:

```
cd module-9-radio-mesh/code
python3 tools/mesh_logger.py --port PORT-A --out s1-heard.csv --seconds 150
```

3. In a second terminal, send one notice from Node B the normal way, wait 30 seconds, then one with the fault:

```
python3 tools/photo_notify.py data/sample_photos.csv --port PORT-B --interval 10 --idle-stop 2
python3 tools/photo_notify.py data/sample_photos.csv --port PORT-B --interval 10 --idle-stop 2 --hop-limit 0
```

   The sample file is made-up data, used here only as something to send.

4. **Predict before you open the log:** does the second notice arrive? Which columns differ between the two rows?
5. Open `s1-heard.csv` and compare `hop_start` and `hop_limit` on the two rows.

Write in the table what this fault would have done in your Lesson 3 line, with B out of A's reach, and why the bench did not show it.

**S2. Antenna left off. Described only. Do not plant it.**

The small press-on antenna connector on a T114 can pop off in a bag and still look attached. A node powered like that radiates almost nothing, and the Meshtastic documentation warns that the reflected signal can damage the radio. Without powering anything:

1. Write the predicted symptom from the other nodes' side: what `rx_rssi_dbm` would you expect from that node at 4 m, compared with your Lesson 2 figure?
2. Write the inspection that finds it with the power off. Then do that inspection on both T114s: look at the connector from the side, and press it down with a fingernail.
3. Add the inspection as a line in your own preflight checklist for the mesh.

### Part 2: two blind faults (25 min)

1. All three nodes healthy, 4 m apart. Confirm: `mesh_logger.py --probe` to B and to M, 3 of 3 each.
2. Plant:

```
python3 tools/plant_fault.py plant ~/mesh-private/mesh-baseline.json --count 2
```

   The script asks you to plug in each node in turn. It writes to every node, so the prompts do not tell you which got a fault. It picks 2 of 5 faults at random, each on a different node, and hides its choice in a sealed file.

3. Put B and M back on their own power, 4 m from the laptop, Node A on the laptop.
4. **Evidence first.** Before you read any node's settings, collect symptoms with the two tools you have:

```
python3 tools/mesh_logger.py --probe '!B-ID' --label b --count 3 --interval 15 --out hunt-heard.csv --probes-out hunt-probes.csv
python3 tools/mesh_logger.py --probe '!M-ID' --label m --count 3 --interval 15 --out hunt-heard.csv --probes-out hunt-probes.csv
```

   Press M's button twice to make it send a position. Look in `hunt-heard.csv`: who is heard at all, at what level, and what the `portnum` column says for each sender.

5. For each fault, write on a slip the node and the fault you suspect, and the evidence. Use the fault map.
6. **Then confirm** by cable: `meshtastic --get lora`, `meshtastic --get device.role` and `meshtastic --info` on the node you suspect, compared with your `mesh-settings.md`. Fill in the table row.
7. When both are found:

```
python3 tools/plant_fault.py reveal
python3 tools/plant_fault.py restore ~/mesh-private/mesh-baseline.json
```

8. Repeat the probes of step 1. 3 of 3 each. Run `meshtastic --get lora` on every node and compare with the settings record.

If a fault resists you for 12 minutes, run `reveal`, then go back and find the evidence you missed. Write that in the table too.

### Part 3: relay down and on the mast (33 min)

![Relay test](diagrams/bsb-relay-test.svg)

The question: with Node A and Node B fixed, how many probes get from A to B and back when Node M is on the ground, at 3 m, and at 30 m?

At full settings your mesh would deliver everything in all three cases at any distance you can walk in an hour. So you use the **short range test settings** from Lesson 3, which bring the edge of the link to a distance you can walk.

1. On all three nodes: `meshtastic --set lora.modem_preset SHORT_TURBO --set lora.tx_power 1`. Read each back.
2. **Node A** stays with you and the laptop at the launch spot, held or set at 1.3 m.
3. **Node B:** with Node M switched off, carry B out and set it on the ground beyond the obstacle. Walk back and probe it with `--label try1`. Move it until the direct result is **0 of 6**. Leave the card with it. Write its position, the distance and what is in the way.
4. **Predict** (part 3 of this page) and write the three numbers down.
5. **Down.** Node M switched on, lying on the ground at the launch spot, 10 m from you:

```
python3 tools/mesh_logger.py --probe '!B-ID' --label down --count 15 --interval 10 --probes-out relay-probes.csv
```

6. **Mast.** Node M on the pole at **3 m**, same spot. Same command with `--label mast`.
7. Report:

```
python3 tools/relay_compare.py relay-probes.csv
```

If you are not flying today, or not yet legal to fly, go to the last step of Part 4 now. Your result is down against mast, and it is a complete result.

### Part 4: relay in the air (flight, outside the 70 minutes)

Only if **all** of these are true. Otherwise the mast is your relay.

- You hold the remote pilot certificate, the aircraft is registered and marked, Remote ID is broadcasting, and you have written permission for this launch spot (MR-11).
- Module 5 cards TC-05 to TC-08 are passed. TC-08 took this aircraft to 60 m.
- The Lesson 4 integration test passed, and the weight and balance sheet with the node fitted is in the build record.
- You have flown this card in the simulator: takeoff in Loiter, climb to 30 m, hold 4 minutes, descend, land. And once more with return to launch switched on from 30 m, so you have seen the aircraft climb to its 60 m return height first.

The flight is one climb and one descent **over the launch spot**. The aircraft goes nowhere else. It stays in your sight and well inside the height you have already tested. It does not fly over the marsh, over Node B or over people.

1. Copy [templates/test-card-relay-hover.md](templates/test-card-relay-hover.md) to `build-record/test-cards/` and fill in everything above the line before you leave home.
2. Node M in its pouch under the rails, strap and lanyard, switched on. Do the preflight inspection, the power check and the flight check.
3. Laptop and Node A **10 m or more** from the aircraft, ground station connected. Start one long probe run before you arm, so that your hands are free for the whole flight:

```
python3 tools/mesh_logger.py --probe '!B-ID' --label flight --count 40 --interval 10 --probes-out flight-probes.csv
```

4. Fly the card: take off, hold at 2 m for 30 seconds to check control at the new weight, climb to **30 m**, hold **4 minutes**, descend, land, disarm. Say the time aloud, or have your observer note it, when you reach 30 m and when you leave it.
5. Battery off. From the autopilot log, read the times the aircraft reached and left 30 m. In `flight-probes.csv`, change the label of the probes sent between those two times to `up`. Append those rows to `relay-probes.csv` and run `relay_compare.py` again.
6. **Everyone:** restore all three nodes and check them.

```
meshtastic --set lora.modem_preset LONG_FAST --set lora.tx_power 0
meshtastic --get lora
```

   Collect Node B. Copy `relay-probes.csv` and the report into `build-record/test-cards/mesh-relay-test.md`, with a sketch of where A, B and M were.

### Definition of done

- The fault table has **four rows**: S1 with both log rows quoted, S2 with its inspection, and the two blind faults, each with the evidence that came before the settings were read.
- After `restore`, probes to B and to M are 3 of 3 and every node matches the settings record.
- `relay_compare.py` shows **15 probes each for `down` and `mast`**, and for `up` if you flew, with delivery percent for each. The direct check with M off was 0 of 6.
- If you flew: the test card is complete, the flight log row is written, and the highest altitude in the log is 30 m plus or minus 3 m.
- All three nodes are back on `LONG_FAST` and `tx_power` 0.

## 3. Predict and explain (10 min)

**The prediction, before step 5 of Part 3.** Write a delivery percent for `down`, `mast` and `up`. Base it on arithmetic: in the flat ground model each doubling of the relay's height adds 6 dB on each of its two links. From 0.1 m to 3 m is about five doublings. From 3 m to 30 m is a little over three more. Then say what the model leaves out at your site.

After measuring:

1. Where did the largest jump in delivery come: ground to mast, or mast to air? Does the dB arithmetic agree?
2. In the relayed rows, `ack_rssi_dbm` is the M to A link. Why is it about the same in `mast` and `up` rows even when delivery differs? Which link decided the result?
3. The hover used a share of a battery to raise a pocket-sized radio for four minutes. Name one job on your survey where that is worth it and one where a 3 m pole is the better engineering answer.
4. Of the two blind faults, which took longer, and what was the first piece of evidence you should have looked at?

Then use the tutor prompt in [tutor/lesson-4.md](tutor/lesson-4.md), which covers this session.

## 4. Industry note (5 min)

Raising a relay is an old answer to rough ground: a repeater on a ridge, on a mast, under a balloon or on an aircraft, so that teams in separate valleys can talk. The method you used to judge yours is the standard one too: fix everything except one factor, run the same number of trials in each condition, and report counts, not impressions.

One way it could be better: fifteen probes per condition is a small sample. If `mast` gave 9 of 15 and `up` gave 13 of 15, repeat both before you tell anyone the aircraft is better. Field tests are usually reported once. Add a line to your report saying how many times each condition was run, and run the close ones twice.

## 5. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): minutes to find each blind fault, and delivery for down, mast and up (or "not flown"). One photo: Node M on the 3 m pole, or the aircraft on the ground with the pouch fitted before the flight.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md). If you flew, add the row to `build-record/flight-log.csv`.

### Sources

- [Meshtastic: LoRa configuration](https://github.com/meshtastic/meshtastic/blob/master/docs/configuration/radio/lora.mdx) (region unset means no transmission, presets must match, `lora.tx_enabled`, `lora.tx_power`, hop limit)
- [Meshtastic: Channel configuration](https://github.com/meshtastic/meshtastic/blob/master/docs/configuration/radio/channels.mdx) and [Encryption](https://github.com/meshtastic/meshtastic/blob/master/docs/about/overview/encryption/index.mdx) (channel keys, and which packets use the channel key)
- [Meshtastic: Device configuration](https://github.com/meshtastic/meshtastic/blob/master/docs/configuration/radio/device.mdx) (`CLIENT_MUTE` does not forward)
- [Meshtastic: Mesh broadcast algorithm](https://github.com/meshtastic/meshtastic/blob/master/docs/about/overview/mesh-alg.mdx) (a packet with hop limit 0 is not repeated)
- [Meshtastic firmware, `src/mesh/Router.cpp`](https://github.com/meshtastic/firmware/blob/master/src/mesh/Router.cpp) (a hop limit of 0 on a message that asks for an ACK is replaced by the node's default, which is why S1 uses a notice and not a probe)
- [Meshtastic: LoRa antenna selection](https://github.com/meshtastic/meshtastic/blob/master/docs/hardware/antennas/lora-antennas.mdx) (never operate without an antenna)
- [14 CFR Part 107](https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-107) (the flight rules Part 4 stays inside), with this course's [SAFETY.md](../SAFETY.md) and Module 5 test cards TC-05 to TC-08

No fault on this page has been planted on real nodes, and the relay test has not been run. Expect to adjust distances. See [TO-VERIFY.md](TO-VERIFY.md).
