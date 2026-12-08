# Space 3, Build Session A: a three node mesh and the fault hunt

**This is the module's fault hunt.** You add a third node, prove from your own logs that it relayed a message between two nodes that cannot hear each other, then find faults in the mesh by evidence before you read any settings.

**Goal:** a working three node mesh with the relay proven from logs, and a table of what each common mesh fault looks like from one laptop.

**Serves:** the module's first deliverable (a small working radio network). The relay idea returns in Lesson 3 as store and forward and relay satellites, and in Space 4, where your rover's low-rate link has the same limits.

**You need:**

- Nodes A and B as configured in Lesson 2, B on its USB power bank
- The SenseCAP Card Tracker T1000-E from [parts.md](parts.md) with its magnetic USB cable, charged. This is **Node M**
- Laptop with `~/mesh-venv`, your `mesh-settings.md`, your private `mesh-baseline.json` and channel URL
- The pole from Lesson 2, or a windowsill, a shelf or a fence post about 2 m up
- Somewhere to put Node B where a building, a floor or a bank of earth is between it and the laptop: the far side of the house, a basement, a garage
- Three slips of paper

The T1000-E has a small built-in lithium cell: charge it from USB on a surface that does not burn, and stop using it if the case swells.

**Rules for planting faults.** Plant only the faults on this page. Each leaves every antenna on, the region inside the US band and the power at or below its Lesson 2 value. **Never remove an antenna from a powered node, and never power a node that has no antenna.** That fault is in this session as a description only.

## 1. On the job (3 min)

A cubesat team's ground test rig has three radios that all show a green light, and the telemetry page is blank. The engineer who has seen each fault once, on purpose, reads two columns of a log and knows which box to pick up. The one who has not starts changing settings, and an hour later nobody knows what state the rig is in. Fault finding on a radio network is evidence first, settings second.

## 2. Build task (70 min)

**The new idea today is the mesh.** A **mesh** is a network in which nodes pass each other's packets along, so two nodes that cannot hear each other can still talk through a third. Each pass is a **hop**. Meshtastic uses **managed flooding**:

![Managed flooding](diagrams/bsa-managed-flooding.svg)

- A node that hears a packet waits a short random time before repeating it. The wait is shorter when the packet arrived weakly, so the farthest node tends to repeat first.
- A node that hears someone else repeat the packet during its wait cancels its own repeat.
- **Hop limit** is a counter in each packet. Each repeat lowers it by one. At zero the packet is delivered but not repeated. The default is **3** and the maximum is 7.
- **Roles** decide whether a node repeats: `CLIENT` repeats with the wait and cancel rule, `CLIENT_MUTE` never repeats, `ROUTER` always repeats. The documentation says to stay on `CLIENT`.

**Picture it.** A message is passed down a long field by people standing far apart, each of whom shouts on what they hear. The rule is that the person who only just heard it (the farthest one) shouts first, and anyone who hears that shout keeps quiet, so the message jumps as far as it can each time with one voice. The people are nodes, each shout is one transmission on the shared channel, and a tally on the note that drops by one at every shout is the hop limit. Where the picture breaks: people can see who is standing where, but a node knows nothing about the layout and decides only from how weakly the packet arrived and whether it hears a repeat.

### Part 1: add Node M (10 min)

1. Connect the T1000-E with its magnetic cable. If it needs firmware, run `meshtastic --enter-dfu` and copy the `firmware-tracker-t1000-e-...uf2` file to the drive that appears.
2. Configure it the way you did Node B:

```
meshtastic --set-owner "Station M" --set-owner-short STM
meshtastic --seturl "PASTE-THE-URL-FROM-NODE-A"
meshtastic --set device.role CLIENT --set device.rebroadcast_mode LOCAL_ONLY
meshtastic --get lora
```

3. Read its FCC ID off the case or the box. Add its row to `mesh-settings.md` and add `"M": {"role": "CLIENT"}` to `mesh-baseline.json`.
4. With all three nodes a few meters apart:

```
cd space-3-comms-satellites/code
python3 tools/mesh_logger.py --probe '!M-ID' --label near --count 3 --interval 15 --probes-out bsa-probes.csv
python3 tools/mesh_logger.py --probe '!B-ID' --label near --count 3 --interval 15 --probes-out bsa-probes.csv
```

   Six results of `ack`, all with `ack_hops` 0.

### Part 2: the three node line (25 min)

![Three node line](diagrams/bsa-three-node-line.svg)

At Lesson 2 settings your nodes reach hundreds of meters. To make A and B truly unable to hear each other inside a house and a yard you use **short range test settings**: the lowest transmit power and the fastest preset, the same on all three nodes. Both changes only reduce what the radios do.

1. On each node in turn, by cable:

```
meshtastic --set lora.modem_preset SHORT_TURBO --set lora.tx_power 1
meshtastic --get lora
```

2. Switch Node M **off** (hold its button about 5 seconds). Carry Node B to a place with an obstacle between it and the laptop. Set it **low**, on the floor or the ground.
3. Probe it:

```
python3 tools/mesh_logger.py --probe '!B-ID' --label direct --count 6 --interval 10 --probes-out bsa-probes.csv
```

   You need **0 of 6**. If any probe got through, make the path worse (farther, lower, one more wall) and use the labels `try1`, `try2` until it works. Keep `direct` for the final position.

4. Switch Node M on. Put it between the two, **as high as you can and in view of both**.
5. **Predict first:** the delivered count, and the value of `ack_hops`.

```
python3 tools/mesh_logger.py --probe '!B-ID' --label relay --count 6 --interval 10 --probes-out bsa-probes.csv
meshtastic --traceroute '!B-ID'
```

   The `relay` rows should read `ack`, with **`ack_hops` 1** and **`ack_relay_node` equal to the last two characters of M's id**. The traceroute should print A, M, B. Save its output to `build-record/space-3/mesh-three-node-line.md`.

6. Prove it was M's role. Bring M to the laptop, run `meshtastic --set device.role CLIENT_MUTE`, and put it back in exactly the same place. **Predict the count**, then probe B with `--label mute`. Set M back to `CLIENT` and read it back.
7. Report:

```
python3 tools/relay_compare.py bsa-probes.csv
```

   Paste the table into `mesh-three-node-line.md`.

### Part 3: the fault hunt (30 min)

![Fault map](diagrams/bsa-fault-map.svg)

Bring all three nodes within 4 m of the laptop. Leave the short range settings on. Keep a table in `build-record/space-3/mesh-fault-hunt.md`:

| Fault | Predicted symptom | First evidence (exact log row or message) | Check that pinned it | Minutes to find |
| --- | --- | --- | --- | --- |

**S1. A known fault: wrong preset.** You know this one is in. The value is committing to what it will look like.

1. **Predict:** if Node B alone is on a different preset, what will a probe to B return, and what will a probe to M return?
2. By cable on B: `meshtastic --set lora.modem_preset MEDIUM_FAST`. Put B back on its power bank.
3. Probe B and M, 3 probes each, with `--label s1`. Write the evidence row.
4. Restore B: `meshtastic --set lora.modem_preset SHORT_TURBO`. Probe again: 3 of 3.

**S2. Antenna left off. Described only. Do not plant it.**

The small press-on antenna connector on a T114 can pop off in a bag and still look attached. A node powered like that radiates almost nothing, and the Meshtastic documentation warns that the reflected signal can damage the radio. Without powering anything:

1. Write the predicted symptom from the other nodes' side: what `ack_rssi_dbm` would you expect from that node at 4 m, compared with your Lesson 2 figure?
2. Write the inspection that finds it with the power off. Then do it on both T114s: look at the connector from the side and press it down with a fingernail.

**S3. Hop limit. A question, not a plant.** In your Part 2 line, what would a packet sent with hop limit 0 have done at Node M? Write the answer. (It is not planted because the firmware source shows it replaces a hop limit of 0 on a packet that asks for an acknowledgment, so a probe would not show the fault.)

**Two blind faults.**

1. Plant:

```
python3 tools/plant_fault.py plant ~/mesh-private/mesh-baseline.json --count 2
```

   The script asks you to plug in each node in turn. It writes to every node, so the prompts do not tell you which got a fault. It picks 2 of 5 faults at random, each on a different node, and hides its choice in a sealed file. Its restore step returns the nodes to your **Lesson 2 baseline** (Long Fast), not to the short range settings.

2. Put B and M back on their own power, Node A on the laptop.
3. **Evidence first.** Before you read any node's settings:

```
python3 tools/mesh_logger.py --probe '!B-ID' --label b --count 3 --interval 15 --out hunt-heard.csv --probes-out hunt-probes.csv
python3 tools/mesh_logger.py --probe '!M-ID' --label m --count 3 --interval 15 --out hunt-heard.csv --probes-out hunt-probes.csv
```

   Press M's button twice to make it send a position. Look in `hunt-heard.csv`: who is heard at all, at what level, and what the `portnum` column says for each sender.

4. For each fault, write on a slip the node and the fault you suspect, and the evidence. Use the fault map.
5. **Then confirm** by cable: `meshtastic --get lora`, `meshtastic --get device.role` and `meshtastic --info` on the node you suspect, compared with `mesh-settings.md`.
6. When both are found, or after 12 minutes on one:

```
python3 tools/plant_fault.py reveal
python3 tools/plant_fault.py restore ~/mesh-private/mesh-baseline.json
```

### Part 4: restore and check (5 min)

On every node, by cable:

```
meshtastic --set lora.modem_preset LONG_FAST --set lora.tx_power 0
meshtastic --get lora
meshtastic --get device.role
```

Probe B and M once more: 3 of 3 each. Compare each node with the settings record.

### Definition of done

- `relay_compare.py` shows: `near` all direct. `direct` **0 of 6**. `relay` **5 or more of 6, all counted as relayed**. `mute` 0 of 6.
- The `relay` rows carry M's byte in `ack_relay_node`, and the saved traceroute lists A, then M, then B.
- The fault table has **S1 with its evidence, S2 and S3 answered in writing, and two blind faults**, each with the evidence that came before the settings were read, and the minutes each took.
- All three nodes read `LONG_FAST`, `tx_power` 0, region `US` and role `CLIENT` again, and 3 of 3 probes reach B and M.

## 3. Predict and explain (10 min)

Predictions made above: the `relay` count and hops, the `mute` count, and the S1 symptoms.

After measuring:

1. In the `relay` rows, `ack_rssi_dbm` is strong even though B is out of reach. Whose transmission was measured?
2. With `CLIENT_MUTE`, Node M still heard every probe. Which log, on which node, would prove that?
3. Which of your two blind faults could you tell apart from "node switched off" using the laptop alone, and how?
4. A Meshtastic mesh carries about 1 kbps and never guarantees delivery. Name one job in this course it is right for, and one it must never be given.

Then explain managed flooding aloud, using your own three nodes. Use the tutor prompt in [tutor/lesson-2.md](tutor/lesson-2.md), which covers this session as well.

## 4. Industry note (5 min)

Networks that must be designed, not just grown, publish their rules: who may transmit, how often, and what each kind of traffic may cost. Satellite relay systems have a traffic plan and a way to measure channel loading against it, and a fault on one is worked from a written fault tree: symptom, evidence, the check that separates two causes.

One way it could be better: fault trees are usually written after the first bad day. Yours was written from faults you planted on purpose, with the minutes each took. Keep the table. The row that took longest is the one to add to a pre-session checklist.

## 5. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): the delivered counts for `direct`, `relay` and `mute`, and the two blind faults with the minutes each took. One photo: Node M in its relay position with the directions to A and B marked on it.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [Meshtastic: Mesh broadcast algorithm](https://github.com/meshtastic/meshtastic/blob/master/docs/about/overview/mesh-alg.mdx) (managed flooding, the SNR based wait, hop limit, the relay byte, real and implicit ACKs)
- [Meshtastic: Device configuration](https://github.com/meshtastic/meshtastic/blob/master/docs/configuration/radio/device.mdx) (what each role repeats, the advice to use `CLIENT`)
- [Meshtastic: LoRa configuration](https://github.com/meshtastic/meshtastic/blob/master/docs/configuration/radio/lora.mdx) (hop limit default 3, maximum 7, `lora.tx_power`, `lora.tx_enabled`, the preset names)
- [Meshtastic: Traceroute](https://github.com/meshtastic/meshtastic/blob/master/docs/configuration/module/traceroute.mdx)
- [Meshtastic: SenseCAP Card Tracker T1000-E](https://github.com/meshtastic/meshtastic/blob/master/docs/hardware/devices/seeed-studio/sensecap/card-tracker.mdx) (nRF52840 with LR1110, built-in battery, `--enter-dfu`, double press sends a position, long press shuts down)
- [Meshtastic firmware, `src/mesh/Router.cpp`](https://github.com/meshtastic/firmware/blob/master/src/mesh/Router.cpp) (the relay byte, and the replacement of a zero hop limit on packets that ask for an ACK)
- [Meshtastic: LoRa antenna selection](https://github.com/meshtastic/meshtastic/blob/master/docs/hardware/antennas/lora-antennas.mdx) (never operate without an antenna)

No step in this session has been run on real nodes, and the `meshtastic` commands in `code/commslab/faults.py` come from the documentation. See [TO-VERIFY.md](TO-VERIFY.md).
