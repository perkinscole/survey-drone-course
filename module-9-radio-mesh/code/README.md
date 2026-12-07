# Module 9 code

Python 3, standard library only. `pytest` runs the tests. The three scripts that talk to a real node also need the Meshtastic library, which Lesson 2 has you install on purpose:

```
pip install "meshtastic[cli]"
```

## How this code was tested. Read this first

**No part of it has talked to a real radio.** No Meshtastic node was connected while this module was written.

What was run on 2026-12-07:

- `python3 -m pytest -q` in this folder: **89 passed, 5 skipped**. Four skips are your exercises (`LEARNER=1` turns them on). The fifth is a test that needs the Meshtastic library.
- The same command inside a virtual environment with `meshtastic` 2.7.11 installed: **90 passed, 4 skipped**. The extra test builds a real protobuf packet, pushes it through the library's own receive path and publish step, and checks the row `mesh_logger.py` writes.
- The packet dictionaries in `data/sample_packets.jsonl` were produced by that library, so the field names (`rxRssi`, `rxSnr`, `hopLimit`, `hopStart`, `relayNode`) are the real ones. The values are made up.

What that does not prove: that a node on your USB cable behaves as the documentation says. Three things rest on reading the documentation and the source, not on a test with hardware:

1. A direct message gets a real ACK from the destination, and the ACK's `from` field is the destination (`meshlab/probe.py`).
2. The `meshtastic` commands in `meshlab/faults.py` plant and undo each fault.
3. The airtime formula in `meshlab/lora.py`. Its data rates match the Meshtastic table. Its airtimes could not be checked against Semtech's calculator.

Lesson 2 has a calibration step for the first: 5 probes at 4 m must give 5 real ACKs before you trust any other result. Where a real node disagrees with this code, the node is right. Fix the code and note it in [../TO-VERIFY.md](../TO-VERIFY.md).

## Run the tests

```
cd module-9-radio-mesh/code
python3 -m pytest -q
```

## Files

| File | Use | Lesson |
| --- | --- | --- |
| `meshlab/linkbudget.py` | Wavelength, dBm, free space and flat ground path loss, Fresnel radius, margin, exponent fit | 1 |
| `meshlab/lora.py` | The nine Meshtastic presets, data rate, airtime estimate, minimum send interval | 2 |
| `meshlab/packets.py` | One received packet to one CSV row | 2, A |
| `meshlab/probe.py` | Numbered direct messages and which got a real ACK | A, 3, B |
| `meshlab/analysis.py` | Range table, exponent fit, relay comparison | A, B |
| `meshlab/notify.py` | Photo notice text, throttle, CSV follower | 4 |
| `meshlab/faults.py` | The five plantable faults and the restore commands | B |
| `meshlab/my_site.py` | **Your numbers.** Every `TODO(learner)` is here | 1, 2, 4 |
| `tools/link_budget.py` | Link budget calculator | 1 |
| `tools/airtime.py` | Airtime and minimum interval for each preset | 2, 4 |
| `tools/mesh_logger.py` | Logs every packet heard. With `--probe`, runs the active test | 2 onward |
| `tools/range_report.py` | Report for the range walk | A |
| `tools/relay_compare.py` | Report for the relay test | B |
| `tools/photo_notify.py` | Runs on the Pi. Sends a notice for photos in the logger's CSV | 4 |
| `tools/notice_table.py` | Lists the notices in a logger CSV | 4, B |
| `tools/plant_fault.py` | Plants blind faults, reveals them, restores the baseline | B |
| `tools/make_samples.py` | Rewrites the made-up logs in `data/` | none |

## The two CSV files

`mesh_logger.py` writes `heard.csv`, one row per packet your node receives:

| Column | Meaning |
| --- | --- |
| `time_utc` | Laptop clock when the packet arrived |
| `from_id`, `to_id` | Node ids in the `!a1b2c3d4` form. `^all` is a broadcast |
| `packet_id` | The sender's id for this packet |
| `portnum` | Kind of packet: `TEXT_MESSAGE_APP`, `POSITION_APP`, `ROUTING_APP` (ACKs), `ENCRYPTED` if your node lacks the key |
| `rx_rssi_dbm` | Received signal strength in dBm, measured by your node on the last hop |
| `rx_snr_db` | Signal to noise ratio in dB, measured by your node on the last hop |
| `hop_start`, `hop_limit` | The hop limit the sender set, and what was left on arrival |
| `hops` | `hop_start` minus `hop_limit`: how many times it was repeated. Empty if unknown |
| `relay_node` | Last byte, in hex, of the number of the node whose transmission you heard. When `hops` is 0 that is the sender itself. When `hops` is 1 or more it is the last node that repeated the packet. Empty if the firmware did not fill it |
| `request_id`, `error_reason` | For ACKs: the packet being answered, and `NONE` or the failure |
| `text` | The text, for text messages |
| `lat`, `lon`, `alt_m` | For position packets |

With `--probe`, it also writes `probes.csv`, one row per probe:

| Column | Meaning |
| --- | --- |
| `seq`, `label` | Probe number and the label you gave: a distance, or `down`, `mast`, `up` |
| `sent_utc`, `packet_id` | When it was sent and its id |
| `result` | `ack`: the destination confirmed it. `implicit_only`: another node repeated it but the destination never confirmed. `timeout`: nothing came back. `nak`: your node gave up |
| `seconds` | Time from send to ACK |
| `ack_rssi_dbm`, `ack_snr_db` | Signal of the ACK as your node heard it. For a relayed ACK this is the relay's signal |
| `ack_hops`, `ack_relay_node` | How many times the ACK was repeated, and the last byte of the node you heard it from (the destination itself when `ack_hops` is 0) |

## Made-up data

`data/sample_range_probes.csv`, `data/sample_relay_probes.csv` and `data/sample_photos.csv` come from `tools/make_samples.py`: a model plus random scatter. They exist so the reports run before you own a radio. **Never copy a number from them into your build record.**
