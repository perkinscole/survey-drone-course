# Module 9: Radio and mesh networking

Two weeks. Six sessions of 90 minutes. Take it after Module 5, when the aircraft has a weight and balance sheet and has passed its altitude steps card. The first five sessions need no flight at all.

**The gap this module closes:** your aircraft carries four radios and you have treated each as a box that works or does not. This module teaches how a radio link is budgeted, measured and shared, and adds a second network to the survey: a mesh of small text radios along the river, with one node carried by the aircraft.

## Outcome

You understand how radios carry data, and you can design, measure and debug a small radio network. Concretely, at the end you can:

- Write a link budget in decibels and say which term to change to gain range.
- Explain what LoRa's spreading factor, bandwidth and coding rate trade against each other, and choose a preset for a job.
- Configure Meshtastic nodes from the command line and keep a settings record that matches the hardware.
- Measure received level, signal to noise ratio and delivery against distance and height, and compare them with a model.
- Explain managed flooding, hop limit and node roles, and prove from logs which node relayed a packet.
- Integrate a new transmitter on the aircraft and show by measurement that it and the other radios leave each other alone.
- Find a mesh fault from one laptop.

## What gets built

- **A link budget calculator** with tests, checked against your own Module 2 telemetry measurements.
- **A working Meshtastic mesh of three nodes**: two on the ground and one relay that rides on a pole or under the aircraft on its own battery.
- **A range survey of your site**: level and delivery at six distances and two antenna heights.
- **A photo notice link**: the Raspberry Pi reads the Module 2 logger's `photos.csv` and sends "photo taken here" over the mesh to the laptop, on the bench and when the aircraft is carried.
- **A measured answer to one question**: what does raising the relay add? Delivery for the same link with the relay on the ground, on a 3 m pole, and (if you are legal to fly) under the aircraft hovering at 30 m.

## State at the start

Modules 0 to 5 are done. The aircraft is built, weighed and balanced, and has flown its Module 5 cards up to TC-08, or those cards are marked "waiting on legal gate". You need from your build record:

| Record | Where it came from |
| --- | --- |
| `build-record/parts/radio-inventory.md` and `build-record/test-cards/sik-range-table.md` | Module 2 Lesson 3 |
| The antenna drawing and the payload on and off interference table | Module 2 Lesson 3 |
| `build-record/parts/weight_budget.csv` | Module 3 Lesson 1 |
| The weight and balance sheet | Module 5 Lesson 2 |
| The payload logger running as a service, and one `run_NNN` folder with a `photos.csv` | Module 2 Lesson 4 |
| Test cards TC-05 to TC-08, for the flight part only | Module 5 |

If you are not yet legal to fly, do the whole module with the pole as the relay. That is a complete result, not a lesser one.

## Session order

| Session | File | What you do |
| --- | --- | --- |
| 1 | [Lesson 1: Radio fundamentals and the link budget](lesson-1-link-budget.md) | Decibels, path loss, sensitivity, margin, why height matters. A calculator with tests, checked against your SiK telemetry readings |
| 2 | [Lesson 2: LoRa and Meshtastic](lesson-2-lora-meshtastic.md) | Chirps, spreading factor, presets. Flash and configure three nodes, region US, exchange a message and a position, record the settings |
| 3 | [Build Session A](build-session-a.md) | Ground range test: RSSI, SNR and delivery at six distances and two pole heights, logged from Python and compared with the link budget |
| 4 | [Lesson 3: Mesh networking](lesson-3-mesh-networking.md) | Managed flooding, hop limit, roles, airtime, what a mesh is not for. A three node line with the relay proven from logs |
| 5 | [Lesson 4: The airborne relay](lesson-4-airborne-relay.md) | The relay as a self-powered payload: weight, balance, retention, interference checks in both directions with props off. Photo notices from the Pi |
| 6 | [Build Session B](build-session-b.md) | **Fault hunt** on the mesh, then the relay test: ground, 3 m mast and, inside the existing flight rules, a 30 m hover over the launch spot |

Each lesson has a tutor prompt in [tutor/](tutor/). Paste it into an AI assistant for the Predict and explain step. The Lesson 2 prompt also covers Build Session A, and the Lesson 4 prompt covers Build Session B.

## Mission requirements this module serves

The mesh is a new capability, so no mission requirement asks for it. What the requirements do is limit how it may be added.

| ID | How |
| --- | --- |
| MR-6 | Lesson 4: a photo notice carries the position the logger stamped, to 5 decimal places of a degree (about 1 m) |
| MR-7 | Build Session B: the relay hover is 6 minutes or less and lands with 30% or more |
| MR-8 | Lesson 4: the node is weighed, added to the weight budget, and the takeoff weight stays at 2.0 kg or less |
| MR-9 | Lessons 1, 3 and 4: the telemetry and control links keep their margin with a new transmitter on board. The aircraft stays in sight over the launch spot for the whole relay flight |
| MR-10 | Both build sessions: you walk only dry ground you are allowed on, and the wildlife limits apply to the range walk as well as to the flight |
| MR-11 | Lesson 2: the nodes are unlicensed FCC Part 15 radios kept at region US, stock antenna, default power or lower. Build Session B: the flight needs the full legal gate |

## You need

New parts are in [parts.md](parts.md): **two Heltec Mesh Node T114 boards and one SenseCAP Card Tracker T1000-E, about $128 in total, every price an estimate.**

From earlier modules: the aircraft with its radios, the Pi payload and logger, the multimeter, the 1 g scale, tape measures, a charged flight battery.

Also:

- Laptop with Python 3.9 or newer. Chrome or Edge if a node needs new firmware.
- Two USB-C data cables and a USB power bank.
- A pole 2 to 3 m long.
- A path you may walk for 400 to 800 m, ideally beside your survey site.
- A place where a building or a bank of earth can sit between two nodes.

## Radio rules for the whole module

- Region `US`, the antenna the node came with, `lora.tx_power` at the default or lower. No amplifier, no licensed mode, no frequency override.
- Antenna on before power. Never transmit into a missing antenna, including in the fault hunt.
- A private channel key, kept out of the repository and out of photos.
- The mesh carries short reports about your own equipment. It never controls the aircraft and it is not used to track people.

## Code in this module

| Folder | What | Tests |
| --- | --- | --- |
| [code/meshlab/](code/README.md) | Link budget, LoRa airtime, packet rows, probes, range and relay analysis, photo notices, the fault list | `python3 -m pytest -q` in `code/`. 89 pass, 5 skipped (4 learner exercises, 1 that needs the Meshtastic library). With the library installed: 90 pass, 4 skipped |
| [code/tools/](code/README.md) | Command line tools for each session: `link_budget.py`, `airtime.py`, `mesh_logger.py`, `range_report.py`, `relay_compare.py`, `photo_notify.py`, `notice_table.py`, `plant_fault.py` | Covered by the same run |

The code is standard library Python. Lesson 2 installs the `meshtastic` package on purpose, for the tools that talk to a node. **None of it has been run against a real radio.** [code/README.md](code/README.md) says exactly what was and was not tested.

## How this module is graded

No scores. The module is done when all of these are in `build-record/`, each with its evidence:

1. **Link budget.** `build-record/mission/link-budget.md` with four links, a best-case margin for each, and a measured level added in Build Session A. Your predicted and measured SiK drop from 1 m to 8 m.
2. **Settings record.** `build-record/parameters/mesh-settings.md`: three nodes on region US with the same preset, each with its FCC ID and firmware version, and no key in it. A message acknowledged by both other nodes.
3. **Range survey.** `build-record/test-cards/mesh-range-walk.md`: prediction, mean RSSI, mean SNR and delivered count at every mark reached, a fitted path loss exponent, and the measured cost in dB of lowering the pole.
4. **Relay proven.** `build-record/test-cards/mesh-three-node-line.md`: direct 0 of 6, relayed 5 or more of 6 with the relay's byte in the log, muted 0 of 6, and a traceroute listing A, M, B.
5. **Integration.** `build-record/test-cards/mesh-node-integration.md`: takeoff weight 2000 g or less, CG within 5 mm, satellites, `remnoise` and heading inside their limits with the node transmitting, and three or more photo notices matching `photos.csv`.
6. **Faults found.** `build-record/test-cards/mesh-fault-hunt.md`: two signature faults and two blind faults, each with the evidence that came before the settings were read.
7. **Relay measured.** `build-record/test-cards/mesh-relay-test.md`: 15 probes each with the relay down and on the mast, and in the air if flown, with the completed card [TC-M9-1](templates/test-card-relay-hover.md).
8. **Restored.** All three nodes back on the Lesson 2 settings, checked against the settings record.

## Other files

- [parts.md](parts.md): what to buy, with every price marked as an estimate.
- [PHOTOS-NEEDED.md](PHOTOS-NEEDED.md): the photos to take for the build record.
- [TO-VERIFY.md](TO-VERIFY.md): what was read at its source on 2026-12-07 and what is still open, with the lesson step that covers each open item.
- [templates/test-card-relay-hover.md](templates/test-card-relay-hover.md): the flight card for the relay hover.
- [quiz-area.json](quiz-area.json): the placement questions for this module, for the course site.
