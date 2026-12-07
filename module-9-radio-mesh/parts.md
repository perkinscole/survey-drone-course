# Module 9: parts

Three radio nodes and something to hold one of them under the aircraft.

**Total new cost: about $128. Every price below is an estimate.** No seller's page could be opened on 2026-12-07: the makers' and resellers' sites were blocked by the authoring network, and the prices were read only as search result summaries. Expect the total to land between about $115 and $150 depending on seller and shipping. **Read the price, the frequency band and the "antenna included" line on the seller's own page before you buy.**

The Meshtastic documentation's hardware pages were opened that day. Both boards below are on its supported device list, and both are named among its community favorites.

## To buy

| Item | Why | Quantity | Price | Where | Checked today or estimate |
| --- | --- | --- | --- | --- | --- |
| Heltec Mesh Node T114, **915 MHz (US) version**, with its LoRa antenna. The version with the small display is worth the few dollars: it shows received messages when the node is away from the laptop | Node A (on the laptop) and Node B (far end). nRF52840 processor and SX1262 radio, USB-C, low power use | 2 | $37 each, $74 | Heltec's own store, or a US reseller of Meshtastic hardware | Estimate. Search summaries on 2026-12-07 showed about $33 without the display and about $37 with it at one US reseller |
| Seeed Studio SenseCAP Card Tracker T1000-E, **US915 version**, with its magnetic USB cable | Node M, the relay. Sealed card with its own battery, GPS and internal antenna, so it can ride under the aircraft with no wire to it | 1 | $49 | Seeed Studio, or a US reseller | Estimate. Search summaries showed about $40 to $55 depending on seller |
| Small mesh or zip pouch with a loop, a hook and loop strap about 200 mm long, 1 m of 2 mm cord | Holds Node M under the rails with two independent holds (Lesson 4) | 1 set | $5 | Hardware or outdoor store. You may own all three | Estimate |
| **Total** | | | **$128** | | **Estimate** |

Check when you order:

- **The band.** Both boards are sold in several frequency versions. You need the one marked 902 to 928 MHz, 915 MHz or US915. A 433 MHz or 868 MHz board is not legal to use on the US setting and will not hear the others.
- **The antenna.** The T114 must come with its own antenna. Use that one. Do not add a different antenna or an amplifier (Lesson 2 explains why).
- **The FCC ID.** Lesson 2 has you read it off each board or its box and write it down. The course could not check either board's certification.
- **A plain T114, not a kit that needs soldering.** If a GPS add-on is offered, you do not need it: Nodes A and B take fixed positions typed from a map.
- **The LR1110 note.** The T1000-E uses a Semtech LR1110 radio. The Meshtastic documentation says it cannot exchange packets with older SX127x based boards. The T114's SX1262 is not one of those. If you substitute boards, stay with SX126x or LR11xx radios.

## Substitutes

Any three boards from the [Meshtastic supported hardware list](https://github.com/meshtastic/meshtastic/tree/master/docs/hardware/devices) will do the ground lessons, if they are 915 MHz versions with their own antennas. The relay node must have **its own battery and a case**, because Lesson 4 depends on it having no wire to the aircraft. A third T114 with a small lithium cell in a printed case would work but adds a battery to buy, charge and secure, and needs its own weight and retention check.

## Use what you own

| Item | From |
| --- | --- |
| Two USB-C **data** cables | Module 2 or a phone. Charge-only cables will not work |
| A USB power bank or phone charger | Yours. It powers Node B |
| A pole 2 to 3 m long: painter's pole, broom handle and a stake, or a length of timber | Garage or hardware store (about $15 if you must buy one, not in the total) |
| 5 m tape measure, 30 m tape or measuring wheel | Modules 2 and 6 |
| 1 g kitchen scale, ruler | Module 3 |
| Multimeter | Module 1 |
| The aircraft, its radios, the Pi payload and the payload logger | Modules 1 to 5 |
| Laptop with Python 3 | Yours |

## Not needed

No license, no amplifier, no directional antenna, no second laptop, no phone app. Everything in the module is done from one laptop with the `meshtastic` command line tool.
