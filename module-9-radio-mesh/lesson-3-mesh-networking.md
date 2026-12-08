# Module 9, Lesson 3: Mesh networking

**Goal:** understand how a mesh moves a packet from node to node and what that costs, then build a three node line and prove from your own logs that the middle node carried the message.

**Serves:** MR-9 (you add radios to the site without crowding the band the telemetry link uses, because you know what each repeat costs in airtime). It sets up the relay test in Build Session B.

**You need:**

- Nodes A, B and M as configured in Lesson 2, B on its USB power bank, M charged, M's magnetic cable
- Laptop with `~/mesh-venv`, your `mesh-settings.md` with the three `!` ids
- The pole from Build Session A, or a windowsill, a shelf or a fence post about 2 m up
- Somewhere to put Node B where a building, a floor or a bank of earth is between it and the laptop: the far side of the house, a basement, a garage. Outdoors works too
- Your Build Session A report with the fitted exponent n

No aircraft and no flight battery today. Every antenna stays on. Region stays `US`. The only power change in this lesson is **down**.

## 1. On the job (3 min)

A trail crew sets out eight radios along a valley and one on the ridge "so everything gets through". Messages now arrive twice, late, or not at all. The ridge node hears every packet in the valley and repeats every one of them, and while it talks, nobody in its sight can. More relays did not make more capacity. They divided the same airtime among more talkers. A mesh is a shared room, and designing one is deciding who repeats what.

## 2. Concept (12 min)

A **mesh** is a network in which nodes pass each other's packets along, so two nodes that cannot hear each other can still talk through a third. Each pass is a **hop**.

**Flooding** is the simplest way to do it: every node repeats every new packet it hears. It needs no map of the network. It is wasteful, because five nodes in one room repeat the same packet five times.

Meshtastic uses **managed flooding**:

![Managed flooding](diagrams/l3-concept-managed-flooding.svg)

- A node that hears a packet waits a short random time before repeating it. The wait is **shorter when the packet arrived weakly** (low SNR), so the farthest node tends to repeat first.
- A node that hears someone else repeat the packet during its wait **cancels its own repeat**.
- Before sending, every node listens. If the channel is busy it holds off.

**Hop limit** is a counter in each packet. Each repeat lowers it by one. At zero the packet is delivered but not repeated. The default is **3** and the maximum is 7. The documentation's advice is that 3 is enough for nearly every mesh.

**Roles** decide whether a node repeats.

| Role | Repeats others' packets? |
| --- | --- |
| `CLIENT` | Yes, with the wait and cancel rule. The recommended role |
| `CLIENT_MUTE` | Never |
| `ROUTER` | Always, even if another node already did |

The documentation tells users to avoid `ROUTER` except on a well placed, planned site, because a node that always repeats spends airtime the others needed.

**Acknowledgment.** A direct message asks its destination for an ACK, which travels back the same way. The sender retries up to five times in total. A broadcast gets only an **implicit ACK**: the sender hears some node repeat it and assumes the rest.

**What it costs.** Each repeat puts the whole packet on the air again. A 30 byte text on Long Fast is about 0.6 s per copy. One relay doubles that.

**What a Meshtastic mesh is not for:**

- Not for **controlling the aircraft**. Delivery takes seconds and is never guaranteed. Control stays on ExpressLRS and telemetry on the SiK radio.
- Not for **images or files**. At about 1 kbps, one survey photo would take hours.
- Not for **safety of life**.

It is for short, occasional facts: "photo 41 taken here", "node alive".

**Picture it.** Think of passing an announcement across a large field of people by shouting, where nobody can be heard from one end to the other. Everyone who hears it gets ready to shout it on, the people who barely heard it (the far ones, low SNR) wait the shortest time, and anyone who hears a neighbor repeat it first stays quiet, which is managed flooding. The message carries a count, "pass this on 3 more times", which is the hop limit, and a `ROUTER` is the person who shouts it again even after a neighbor already has. Only one person near you can usefully shout at a time, which is the airtime cost of every repeat. Where the picture breaks: people can tell voices apart and often follow two shouts at once, while two packets that overlap on one frequency can both be lost, and a node knows a broadcast went on only by hearing one repeat (the implicit ACK).

## 3. Bench demo (20 min)

All three nodes in one room at their Lesson 2 settings, a few meters apart.

### Stage 1: read the hop fields (10 min)

![Hop fields in one log row](diagrams/l3-bench-hop-fields.svg)

1. Node A on the laptop. Start the logger for four minutes:

```
cd module-9-radio-mesh/code
python3 tools/mesh_logger.py --out bench-heard.csv --seconds 240
```

2. **Predict first:** when Node M sends a position and A hears it directly, what will `hop_start`, `hop_limit` and `hops` be in the row? Write the three numbers.
3. Press the button on Node M **twice quickly**. On the T1000-E that sends its position to the mesh. Wait a minute and do it again.
4. When the logger stops, open `bench-heard.csv`. Find the rows with `portnum` `POSITION_APP` from M's id. Read `hop_start`, `hop_limit`, `hops`, `relay_node`, `rx_rssi_dbm`, `rx_snr_db`, `lat`, `lon`.
5. Compare `relay_node` with the last two characters of M's `!` id. On a packet you heard directly, the relay byte is the sender's own.

The signal columns are measured by Node A on the transmission it actually heard. On a repeated packet they describe the relay's signal, not the original sender's.

### Stage 2: trace a route, and count the airtime (10 min)

1. With the logger stopped, ask for the route to Node B:

```
meshtastic --traceroute '!B-ID'
```

   It prints the route toward B and the route back, with the SNR at each hop. In one room the route is direct. The firmware allows one traceroute every 30 seconds.

2. Now the cost of repeating:

```
python3 tools/airtime.py --bytes 30 --transmissions 1
python3 tools/airtime.py --bytes 30 --transmissions 2
```

   Read the Long Fast row in each. `min_interval_s` is how often you could send that message and stay under 5% of the airtime. Write both numbers. Lesson 4 uses them.

## 4. Build task (35 min)

![Three node line](diagrams/l3-build-three-node-line.svg)

You make a line of three nodes in which **A and B truly cannot hear each other**, and M, placed between and higher, can hear both.

At Lesson 2 settings your nodes reach hundreds of meters, as Build Session A showed. To get the same situation inside a house and a yard you use **short range test settings**: the lowest transmit power and the fastest preset, the same on all three nodes. Both changes only reduce what the radios do.

### Step 1: short range test settings (8 min)

On each node in turn, by cable:

```
meshtastic --set lora.modem_preset SHORT_TURBO --set lora.tx_power 1
meshtastic --get lora
```

All three must show the same preset. Then, with B and M at 4 m from A as in Lesson 2:

```
python3 tools/mesh_logger.py --probe '!B-ID' --label near --count 6 --interval 10 --probes-out l3-probes.csv
```

**Predict first:** your Lesson 2 run at 4 m used the default power. Power is now set to 1 dBm. By how many dB should `ack_rssi_dbm` fall? Write it, then compare the two means. The measured fall tells you what your board's default power really was, relative to 1 dBm.

### Step 2: put B out of reach (10 min)

1. Switch Node M **off**: hold its button until it shuts down (about 5 seconds).
2. Carry Node B, on its power bank, to a place with an obstacle between it and the laptop. Set it **low**, on the floor or the ground. Lesson 1 told you why low is weak.
3. Back at the laptop:

```
python3 tools/mesh_logger.py --probe '!B-ID' --label direct --count 6 --interval 10 --probes-out l3-probes.csv
```

4. You need **0 of 6**. If any probe got through, make the path worse: farther, lower, one more wall, the laptop's node lower as well. Run it again. Keep the `direct` label only for the final position (delete earlier `direct` rows from the file, or use the label `try1`, `try2` until it works).

Write down where B ended up and what is in the way.

### Step 3: add the relay (7 min)

1. Switch Node M on (hold the button). Put it between the two, **as high as you can and in view of both**: the pole, a windowsill, the top of a fence post.
2. Probe B again:

```
python3 tools/mesh_logger.py --probe '!B-ID' --label relay --count 6 --interval 10 --probes-out l3-probes.csv
meshtastic --traceroute '!B-ID'
```

3. In `l3-probes.csv`, the `relay` rows should read `ack`, with **`ack_hops` 1** and **`ack_relay_node` equal to the last two characters of M's id**. The traceroute should print three nodes: A, M, B. Save its output to `build-record/test-cards/mesh-three-node-line.md`.

If it fails, move M. It must reach both. Probe M itself (`--probe '!M-ID' --label m-check`) to find out which side is weak.

### Step 4: prove it was the relay's role (7 min)

1. Bring M to the laptop. Put it on its cable and run `meshtastic --set device.role CLIENT_MUTE`. Put it back in exactly the same place.
2. Probe B with `--label mute`. **Predict first:** delivered count out of 6.
3. Bring M back. `meshtastic --set device.role CLIENT`. Read it back with `meshtastic --get device.role`.

### Step 5: report and restore (3 min)

```
python3 tools/relay_compare.py l3-probes.csv
```

Paste the table into `mesh-three-node-line.md`. Then put **all three nodes** back to the Lesson 2 settings, and check:

```
meshtastic --set lora.modem_preset LONG_FAST --set lora.tx_power 0
meshtastic --get lora
```

### Definition of done

- `relay_compare.py` shows: `near` 6 of 6 direct. `direct` **0 of 6**. `relay` **5 or more of 6, all counted as relayed**. `mute` 0 of 6.
- The `relay` rows carry M's byte in `ack_relay_node`, and the saved traceroute lists A, then M, then B.
- All three nodes read `LONG_FAST`, `tx_power` 0 and role `CLIENT` again.

## 5. Predict and explain (10 min)

Predictions made above: the hop fields of a directly heard packet, the dB fall at 1 dBm, and the `mute` count.

After measuring:

1. In the `relay` rows, `ack_rssi_dbm` is strong even though B is out of reach. Whose transmission was measured? What do those rows tell you about the M to B link?
2. With `CLIENT_MUTE`, Node M still heard every probe. Name the log you would look at, and on which node, to prove that.
3. Suppose you add two more `CLIENT` nodes beside M. How many times does each probe go on the air now, in the best case and in the worst?
4. If all your nodes were `ROUTER`, what would change in question 3?

Then explain managed flooding aloud, using your own three nodes as the example. Use the tutor prompt in [tutor/lesson-3.md](tutor/lesson-3.md).

## 6. Industry note (5 min)

Networks that must be designed, not just grown, publish their rules: who may transmit, how often, and what each kind of traffic is allowed to cost. Aviation data links, public safety radio and satellite relay systems all have a traffic plan and a way to measure channel loading against it.

One way it could be better: community meshes mostly have advice in place of a plan, and the node count grows until the channel is full. Meshtastic's firmware now counts channel use and slows its own periodic messages on crowded meshes, which is the right direction. Your mesh has three nodes and one author, so write the plan: in `mesh-settings.md` add a line for each kind of message you will send (probe, photo notice, position), its size, how often, and its share of airtime. Lesson 4 fills in the photo notice row.

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): the dB fall at 1 dBm, and the delivered counts for `direct`, `relay` and `mute`. One photo: Node M in its relay position with A's and B's directions marked on it.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [Meshtastic: Mesh broadcast algorithm](https://github.com/meshtastic/meshtastic/blob/master/docs/about/overview/mesh-alg.mdx) (managed flooding, the SNR based wait, listen before talk, hop limit in the header, the relay byte, implicit and real ACKs, three and five transmissions, next hop routing for direct messages since 2.6, periodic broadcasts scaled back on large meshes)
- [Meshtastic: Device configuration](https://github.com/meshtastic/meshtastic/blob/master/docs/configuration/radio/device.mdx) and [Configuration tips](https://github.com/meshtastic/meshtastic/blob/master/docs/configuration/tips.mdx) (what each role repeats, the advice to use `CLIENT` and avoid `ROUTER`)
- [Meshtastic: LoRa configuration](https://github.com/meshtastic/meshtastic/blob/master/docs/configuration/radio/lora.mdx) (hop limit default 3, maximum 7, `lora.tx_power`, the preset names)
- [Meshtastic: Traceroute](https://github.com/meshtastic/meshtastic/blob/master/docs/configuration/module/traceroute.mdx) (SNR for each hop from firmware 2.5, one request every 30 seconds)
- [Meshtastic: SenseCAP Card Tracker T1000-E](https://github.com/meshtastic/meshtastic/blob/master/docs/hardware/devices/seeed-studio/sensecap/card-tracker.mdx) (double press sends a position, long press shuts down)
- [Meshtastic firmware, `src/mesh/Router.cpp`](https://github.com/meshtastic/firmware/blob/master/src/mesh/Router.cpp) (the relay byte is set by whichever node transmits. The ignore list filters on the original sender, which is why this lesson uses real separation and not the ignore list)
- [Meshtastic: Radio Settings](https://github.com/meshtastic/meshtastic/blob/master/docs/about/overview/radio-settings.mdx) (preset data rates and link budgets)

The airtime figures come from `code/meshlab/lora.py`, which could not be checked against Semtech's own calculator. No step in this lesson has been run on real nodes. See [TO-VERIFY.md](TO-VERIFY.md).
