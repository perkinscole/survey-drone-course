# Space 4: parts

One small four wheel rover, built on a deck you cut yourself.

**Total: about $174. About $202 if you also need a soldering iron and solder. About $147 if you already own a USB power bank.** Shipping and tax are not included.

How the prices were checked: every line marked "read today" is the price returned by Adafruit's own product listing on 2026-12-08, with the stock status it showed that day. Adafruit was the one parts seller the authoring network could reach, so every part with a pinout or a rating in this module comes from there, and its product page was read. Lines marked "estimate" were not checked anywhere. **Read the price and the stock on the seller's page before you buy.**

## To buy

| Item | Why | Quantity | Price | Where | Read today or estimate |
| --- | --- | --- | --- | --- | --- |
| Raspberry Pi Zero 2 W **with header** (Adafruit product 6008) | The rover's computer. Runs ordinary Python, has Wi-Fi, and the 40 pin header is already soldered | 1 | $19.80 | Adafruit, or any approved Raspberry Pi reseller | Read today. **Out of stock at Adafruit that day.** See Substitutes |
| microSD card, 16 GB or larger, from a known brand | The Pi's disk | 1 | $8 | Any electronics or office store | Estimate |
| USB power bank, 5000 mAh, 5 V at 2.1 A, two outputs (Adafruit 4288) | Powers the computer. Its charger and converter are inside it | 1 | $26.95 | Adafruit. **Use one you own if it gives 5 V at 2 A or more** | Read today, in stock |
| USB A to micro B cable, 1 m (Adafruit 4111) | Power bank to the Pi's power socket | 1 | $3.95 | Adafruit, or a spare phone cable that carries power | Read today, in stock |
| DC gearbox motor, "TT motor", 200 RPM, 3 to 6 V (Adafruit 3777) | Drive. One per wheel. Comes with two 200 mm wires with breadboard pins | 4 | $2.95 each, $11.80 | Adafruit | Read today, in stock |
| Orange and clear TT motor wheel, 63 mm (Adafruit 3766) | Press-fit wheel with a silicone tread | 4 | $1.50 each, $6.00 | Adafruit | Read today, in stock |
| TT motor encoder, pack of 2 (Adafruit 3782) | Slotted discs that snap on the inner end of a motor's shaft | 1 pack | $0.95 | Adafruit | Read today, in stock |
| T-slot photo interrupter with 1 m cable (Adafruit 3985) | Reads the slots as the disc turns. One per side | 2 | $3.95 each, $7.90 | Adafruit | Read today, 67 in stock |
| 0.1 inch pitch terminal block, 4 pin (Adafruit 2137) | Clamps each interrupter's four wires so they plug into the breadboard | 2 | $1.55 each, $3.10 | Adafruit | Read today, 30 in stock |
| Adafruit DRV8833 DC motor driver breakout (Adafruit 3297) | Two H-bridges, 1.2 A each, 2.7 to 10.8 V. One board per side, one bridge per motor. **Needs its header strip soldered on** | 2 | $5.95 each, $11.90 | Adafruit | Read today, in stock |
| Ultrasonic distance sensor, 3 V or 5 V, HC-SR04 compatible (Adafruit 4007) | Hazard sensing. Runs at 3 V, so it connects straight to the Pi | 1 | $3.95 | Adafruit | Read today, in stock |
| Adafruit LSM6DSOX accelerometer and gyro, STEMMA QT (Adafruit 4438) | Heading from the gyro, tilt from the accelerometer | 1 | $11.95 | Adafruit | Read today, in stock |
| Adafruit INA219 current sensor breakout, STEMMA QT, with terminal block (Adafruit 904) | Motor pack voltage and current: the battery monitor and the power budget | 1 | $9.95 | Adafruit | Read today, in stock |
| STEMMA QT cable with female sockets, 150 mm (Adafruit 4397) | IMU to the Pi's header, no soldering | 1 | $0.95 | Adafruit | Read today. Stock unclear that day |
| STEMMA QT cable, 50 mm (Adafruit 4399) | IMU to INA219 | 1 | $0.95 | Adafruit | Read today, in stock |
| Half-size breadboard with mounting holes (Adafruit 4539) | Holds both drivers and the terminal blocks | 1 | $5.00 | Adafruit | Read today, in stock |
| Jumper wires, female to male, 40 x 150 mm (Adafruit 826) | Pi header to breadboard | 1 pack | $3.95 | Adafruit | Read today, in stock |
| Jumper wires, male to male, 40 x 150 mm (Adafruit 758) | Breadboard to breadboard | 1 pack | $3.95 | Adafruit | Read today, in stock |
| 4 x AA battery holder with on/off switch (Adafruit 830) | The motor pack. Leads end in breadboard pins | 1 | $2.95 | Adafruit | Read today, in stock |
| Four AA NiMH rechargeable cells and a NiMH charger | Motor power: 4.8 V nominal | 1 set | $20 | Supermarket, hardware store or electronics store | Estimate |
| Deck and fixings: 200 x 150 mm of 3 to 5 mm plywood or corrugated plastic, 20 small zip ties, double-sided foam tape, four M2.5 screws and standoffs for the Pi | The chassis | 1 set | $10 | Hardware store. You may own most of it | Estimate |
| **Total** | | | **$173.95** | | Four lines are estimates |

If you do not own them:

| Item | Price | Where | Read today or estimate |
| --- | --- | --- | --- |
| Adjustable 60 W pen-style soldering iron, 120 V (Adafruit 3685) | $19.95 | Adafruit | Read today, 96 in stock |
| Rosin core electronics solder, small spool | $8 | Hardware store. Adafruit's spools were out of stock that day | Estimate |

## Check when you order

- **"With header".** The plain Pi Zero 2 W has empty holes where the 40 pins go. You want the one sold with the header fitted.
- **The motors' wires.** Adafruit's page says each motor comes with two wires ending in breadboard pins. If yours arrive with bare tabs, the wires must be soldered on.
- **The encoder disc's slot count.** The product page does not state it. Lesson 2 has you count the slots and type the number into the configuration.
- **The interrupter's supply.** Its page says the supply must be at least 5 V and the output is open collector. Lesson 2's wiring depends on both.
- **NiMH, not alkaline.** Four alkaline cells give about 6.4 V fresh, by the battery holder's own product page. That is inside the motor's and the driver's range, but the fault limits in this module are set for NiMH.
- **The cell capacity.** Read the mAh figure printed on your NiMH cells and write it down for Lesson 3.
- **The power bank's rating label.** Read its capacity (mAh or Wh) and its output current off the case.

## Why these batteries

A USB power bank is a finished consumer product: the lithium cell, its charger and a 5 V converter are sealed inside, and you charge it from any USB port. NiMH AA cells are the same cells a camera flash uses, and they charge in a store-bought charger. Neither asks you to handle a bare lithium cell, balance-charge a pack or keep a fire kit by the bench. The aircraft track used a bare lithium polymer pack because an aircraft needs the power for the weight, and [SAFETY.md](../SAFETY.md) is the price. A rover at walking pace does not need it.

Two more reasons for two separate batteries: a stalled motor pulls enough current to dip its supply, and a computer whose supply dips restarts. Separate supplies keep the motors' noise away from the computer. The power bank's product page also warns that its output flickers when charging starts or stops, so do not charge it while the rover is running.

## Substitutes

- **Computer.** Any Raspberry Pi with the 40 pin header runs this module unchanged: the first 26 pins, which are all this build uses, are the same. A Raspberry Pi 3 Model B was $35.00 and in stock at Adafruit on 2026-12-08. **If you own the Raspberry Pi 4 from the aircraft track's payload, use it**: borrow it for this module, keep its SD card aside and use a fresh one. It draws more power than a Zero, so measure it in Lesson 3 before trusting the sol budget.
- **Camera (optional).** A Raspberry Pi Camera Module 3 was $29.25 at Adafruit that day. A Pi Zero needs the narrower camera cable, which was out of stock. If you own the aircraft track's camera and it fits your Pi, use it. The mission works without a camera: the science measurement is a ring of range readings.
- **Distance sensor.** Adafruit's VL53L1X time of flight sensor ($14.95, read today) plugs into the same STEMMA QT chain and measures with light. It would need a small change in `roverlab/hardware.py`. Sunlight outdoors weakens it. The ultrasonic sensor is cheaper and its physics is simpler to see.
- **A ready-made four wheel chassis kit.** Kits with an acrylic deck, four TT motors, wheels and encoder discs are sold by many sellers for about $15 to $25. That is an estimate from memory, not checked today, and the parts vary. One would replace the motors, wheels, discs and deck. Check that the motors have wires and that the discs fit a photo interrupter with a 5 mm slot.
- **Link radios (optional).** Two Meshtastic nodes from Space 3, each with a USB data cable. Nothing to buy if you did Space 3.

## Use what you own

| Item | Note |
| --- | --- |
| Laptop with Python 3.9 or newer | |
| Tape measure, ruler, masking tape, kitchen scale | |
| Drill with a 3 mm bit, or an awl, and side cutters | For the deck |
| A board about 1 m long and some books | The ramp |
| Two hard boxes or bins | Obstacle and landmark |
| Multimeter | Helpful, not required. The INA219 reports the motor pack voltage |
| USB power meter | Optional, about $10 to $15 as an estimate. Makes the Lesson 3 power measurement quicker |

## Not needed

No 3D printer, no bare lithium pack, no radio licence, no joystick. The rover is never driven live.
