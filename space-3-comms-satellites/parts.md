# Space 3: parts

Three radio nodes, one receiver, and the makings of an antenna.

**Total new cost: about $178. Every price below is an estimate.** No seller's page could be opened on 2026-12-08: the makers' and resellers' sites were blocked by the authoring network, and the prices were read only as search result summaries. Expect the total to land between about $160 and $215 depending on seller, stock and shipping. **Read the price, the frequency band and the "antenna included" line on the seller's own page before you buy.**

The Meshtastic documentation's hardware pages were opened that day: both boards are on its supported device list. The RTL-SDR Blog driver repository was opened that day: it supports the V4 receiver and was last changed on 2026-12-03.

## To buy

| Item | Why | Quantity | Price | Where | Checked today or estimate |
| --- | --- | --- | --- | --- | --- |
| Heltec Mesh Node T114, **915 MHz (US) version**, with its LoRa antenna. The version with the small display is worth the few dollars | Node A (on the laptop) and Node B (far end). nRF52840 processor with Bluetooth, SX1262 LoRa radio, USB-C | 2 | $37 each, $74 | Heltec's own store, or a US reseller of Meshtastic hardware | Estimate. A search summary on 2026-12-08 showed $36.97 with the display at one US reseller |
| Seeed Studio SenseCAP Card Tracker T1000-E, **US915 version**, with its magnetic USB cable | Node M, the relay. Sealed card with its own battery, GPS and internal antenna, so it can sit on a pole or a windowsill with no wire | 1 | $49 | Seeed Studio, or a US reseller | Estimate. Search summaries on 2026-12-07 showed about $40 to $55 depending on seller |
| RTL-SDR Blog V4 USB receiver **with the dipole antenna kit** (dipole base, two pairs of telescopic elements, cable, tripod and suction mounts) | The software defined radio for Lesson 4 and Build Session B. The kit's long telescopic elements, set to 53.3 cm and opened to 120 degrees, are the V-dipole | 1 | $50 | The RTL-SDR Blog store, or a US electronics reseller | Estimate. Search summaries on 2026-12-08 showed $49.95 at the maker's store and up to about $85 at resellers, with several listings out of stock |
| Wood strip or a 30 cm ruler, tape and cable ties, to hold the two legs flat and at 120 degrees on a pole or tripod | Mounting the V-dipole level | 1 set | $5 | Hardware store. You may own all of it | Estimate |
| **Total** | | | **$178** | | **Estimate** |

Check when you order:

- **The band.** Both Meshtastic boards are sold in several frequency versions. You need the one marked 902 to 928 MHz, 915 MHz or US915.
- **The antenna.** The T114 must come with its own antenna. Use that one. Do not add a different antenna or an amplifier to a Meshtastic node (Lesson 2 explains why).
- **The FCC ID.** Lesson 2 has you read it off each board or its box. The course could not check either board's certification.
- **A genuine RTL-SDR Blog unit.** Clones with similar names are common. Buy from the maker's store or a reseller it lists.
- **Which receiver version.** The maker also sells a lower cost V4L and the older V3. Either will do this module. The driver step in Lesson 4 is written for the V4.
- **The LR1110 note.** The T1000-E uses a Semtech LR1110 radio. The Meshtastic documentation says it cannot receive packets from older SX127x based boards. The T114's SX1262 is not one of those.

## Optional, only if passes keep failing

| Item | Why | Price | Checked today or estimate |
| --- | --- | --- | --- |
| A low noise amplifier with a 137 MHz filter (for example the Nooelec SAWbird NOAA), fitted between the antenna and the cable, powered from the receiver's bias tee | Lifts a weak signal above the receiver's own noise and rejects strong local stations. The decoded hobbyist recording this module cites used one | about $40 | Estimate. A search summary showed $39.95 for the SAWbird NOAA at the maker's store. One reviewer in the same results noted the "plus" model draws more current: check that your receiver's bias tee can supply it |
| Two 60 cm lengths of 3 mm rod or stiff wire and a two-way screw terminal block | To make the V-dipole entirely yourself in place of the kit's telescopic elements | about $5 | Estimate |

Build Session B tells you when the amplifier is worth trying: after three recorded passes with a visible band and no lock. Do not buy it first.

## Substitutes

Any three boards from the [Meshtastic supported hardware list](https://github.com/meshtastic/meshtastic/tree/master/docs/hardware/devices) will do the mesh lessons, if they are 915 MHz versions with their own antennas and Bluetooth. Any software defined radio that SatDump and SDR++ support and that tunes 137 MHz at 1 MS/s or more will do the satellite lessons.

## Use what you own

| Item | From |
| --- | --- |
| Laptop with Python 3, Wi-Fi and 5 GB of free disk | Yours |
| Phone with Bluetooth | Yours |
| A USB-C **data** cable | A phone cable. Charge-only cables will not work |
| A USB power bank or phone charger | Yours. It powers Node B |
| A pole 2 to 3 m long: painter's pole, broom handle and a stake | Garage or hardware store (about $15 if you must buy one, not in the total) |
| A camera tripod or a second pole for the antenna | Yours. The kit's small tripod works on a table or a car roof |
| Tape measure, masking tape, a compass or phone compass | Yours |
| A Raspberry Pi, if you have one from the aircraft track | Optional. It can replace the laptop as a recorder left by the antenna. No lesson needs it |

## Not needed

No license, no transmitter for satellites, no dish, no rotator, no second laptop. Everything is done from one laptop, one phone, and free software: the `meshtastic` command line tool, SDR++, SatDump and, optionally, Gpredict.
