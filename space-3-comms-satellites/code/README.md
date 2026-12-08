# Space 3 code

Python 3.9 or newer. The standard library and numpy. `pytest` runs the tests.

Two more libraries are installed on purpose, each in the lesson that needs it:

```
pip install "meshtastic[cli]"     # Lesson 2: mesh_logger.py and plant_fault.py talk to a node
pip install skyfield              # Lesson 3: predict_passes.py turns orbit elements into pass times
```

## How this code was tested. Read this first

**No part of it has talked to a real radio or read a real recording.** No Meshtastic node, receiver or antenna was connected while this module was written.

What was run on 2026-12-08:

- `python3 -m pytest -q` in this folder with numpy only: **104 passed, 8 skipped**. Six skips are your exercises (`LEARNER=1` turns them on). One is the pass prediction test file, which needs skyfield. One is a test that needs the Meshtastic library.
- The same command with skyfield 1.55 installed: **109 passed, 7 skipped**.
- The same command with skyfield and `meshtastic` 2.7.11 installed: **110 passed, 6 skipped**. The extra test builds a real protobuf packet, pushes it through the library's own receive path and checks the row `mesh_logger.py` writes.
- The pass prediction tests use the space station elements printed in the sgp4 library's documentation (from 2019), and check that the passes found agree with the simple circular orbit model in `commslab/orbit.py`.
- The recording tools were tested on recordings made by `make_practice_recording.py`: a made-up signal of known strength and known drift, in made-up noise.

What that does not prove:

1. That a node on your USB cable behaves as the Meshtastic documentation says (`commslab/probe.py`, `commslab/faults.py`).
2. That a real recording from SDR++ or SatDump has the layout `commslab/iq.py` expects. It reads two channel WAV files and raw `.cu8`, `.cs16` and `.cf32` files. Lesson 4 has you run it on a local FM station first.
3. That the simple orbit model's signal strength matches a real pass. It assumes a circular orbit, a satellite power that is a guess, and an antenna with the same gain in every direction.
4. The airtime formula in `commslab/lora.py`. Its data rates match the Meshtastic table. Its airtimes were not checked against the chip maker's calculator.

Where real hardware disagrees with this code, the hardware is right. Fix the code and note it in [../TO-VERIFY.md](../TO-VERIFY.md).

## Run the tests

```
cd space-3-comms-satellites/code
python3 -m pytest -q
LEARNER=1 python3 -m pytest -q tests/test_learner_exercises.py
```

The second line runs your exercises. They fail until you fill in `commslab/my_site.py` and `commslab/my_orbit.py`.

## Files

| File | Use | Session |
| --- | --- | --- |
| `commslab/linkbudget.py` | Wavelength, dBm, free space and flat ground path loss, Fresnel radius, noise floor, margin, exponent fit | 1 |
| `commslab/lora.py` | The nine Meshtastic presets, data rate, airtime estimate | 2 |
| `commslab/packets.py` | One received packet to one CSV row | 2, A |
| `commslab/probe.py` | Numbered direct messages and which got a real ACK | 2, A |
| `commslab/analysis.py` | Range table, exponent fit, relay comparison | 2, A |
| `commslab/geo.py` | Distance between two positions | 2 |
| `commslab/faults.py` | The plantable faults and the restore commands | A |
| `commslab/orbit.py` | Circular orbit speed and period, slant range, footprint, Doppler shift, light time, a model pass | 3 |
| `commslab/satlink.py` | The downlink budget from a satellite at a given elevation | 3 |
| `commslab/passes.py` | Real pass times and tracks from two line elements. Needs skyfield | 3, 4 |
| `commslab/targets.py` | The satellites this module names, with frequencies and catalog numbers | 3, 4 |
| `commslab/antenna.py` | Dipole leg length from frequency | 4 |
| `commslab/iq.py` | Reads a recording, makes spectra, measures noise, signal and center frequency. Needs numpy | 4, B |
| `commslab/dopplerfit.py` | Lines a measured frequency track up against a predicted one | B |
| `commslab/my_site.py` | **Your numbers.** `TODO(learner)` | 1 to 4 |
| `commslab/my_orbit.py` | **Your two functions**: Doppler shift and slant range. `TODO(learner)` | 3 |
| `tools/link_budget.py` | Link budget calculator | 1 |
| `tools/airtime.py` | Data rate and airtime for each preset | 2 |
| `tools/mesh_logger.py` | Logs every packet heard. With `--probe`, runs the active test | 2, A |
| `tools/range_report.py` | Report for the range walk | 2 |
| `tools/relay_compare.py` | Report for the relay test | A |
| `tools/plant_fault.py` | Plants blind faults, reveals them, restores the baseline | A |
| `tools/pass_model.py` | A model pass: elevation, range, Doppler and loss against time | 3 |
| `tools/sat_link.py` | Downlink budget at several elevations | 3 |
| `tools/predict_passes.py` | Next passes over your site, and the track of one of them | 3, 4 |
| `tools/dipole.py` | Leg length for a frequency | 4 |
| `tools/waterfall_report.py` | Noise, signal, SNR and center frequency through a recording | 4, B |
| `tools/doppler_compare.py` | Measured against predicted Doppler, and the time offset between them | B |
| `tools/make_practice_recording.py` | Writes a made-up recording to practice on | 4 |
| `tools/make_samples.py` | Rewrites the made-up mesh logs in `data/` | none |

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
| `seq`, `label` | Probe number and the label you gave: a distance, or `near`, `direct`, `relay`, `mute` |
| `sent_utc`, `packet_id` | When it was sent and its id |
| `result` | `ack`: the destination confirmed it. `implicit_only`: another node repeated it but the destination never confirmed. `timeout`: nothing came back. `nak`: your node gave up |
| `seconds` | Time from send to ACK |
| `ack_rssi_dbm`, `ack_snr_db` | Signal of the ACK as your node heard it. For a relayed ACK this is the relay's signal |
| `ack_hops`, `ack_relay_node` | How many times the ACK was repeated, and the last byte of the node you heard it from (the destination itself when `ack_hops` is 0) |

## Recordings

`waterfall_report.py` reads:

| File | Layout |
| --- | --- |
| `.wav` with two channels | Channel 1 is I and channel 2 is Q. 16 bit or 8 bit samples. The sample rate comes from the file |
| `.cu8` | Raw unsigned 8 bit I and Q pairs, as the `rtl_sdr` command writes. Give the sample rate with `--rate` |
| `.cs16`, `.cf32` | Raw signed 16 bit or 32 bit float pairs. Give the sample rate with `--rate` |

It prints one row per time slice: the noise level, the height of the signal hump above the noise, the SNR, and the center of the signal as an offset in Hz from the satellite's nominal frequency. For a `.cu8` file it also prints the share of samples at the top or bottom of the range, which shows a gain set too high. All levels are relative to the recording's own scale, not dBm. An SNR is only as good as the bandwidth you give it with `--bw`.

## Made-up data

`data/sample_range_probes.csv` and `data/sample_relay_probes.csv` come from `tools/make_samples.py`, and practice recordings come from `tools/make_practice_recording.py`: a model plus random scatter. They exist so the tools run before you own a radio. **Never copy a number from them into your build record.**
