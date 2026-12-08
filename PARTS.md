# Parts list

One list, in buying order. Prices read or searched on 2026-12-06. Ceiling: **$1,800.00** for parts, tools and fees.

| Total | Amount |
| --- | --- |
| 1. Checked prices only (19 rows, read on the seller or FAA page) | **$382.70** |
| 2. Estimates (40 rows, page could not be opened or a local store item) | **$1,047.90 to $1,652.48**, expected $1,302.42 |
| 3. Expected total: $1,685.12 of goods and fees, plus Massachusetts 6.25% sales tax on the $1,505.12 of goods ($94.07), plus a $60.00 shipping allowance | **$1,839.19** |

**The expected total is $39.19 over the ceiling.** Three rows the lessons cannot do without were added back on 2026-12-06: a hex key set ($12.50), printer filament ($20.00) and spare propellers ($12.00). Before that the list stood at $1,791.91, which was $8.09 under. Nothing else was cut to make room, because what is left is safety equipment or is used by a lesson. You get back under the ceiling by owning any of these already: metric hex keys, filament from the printer owner, a multimeter with a 10 A range. See the reserve list under "What was cut". With every estimate at its low figure the total is $1,568.76. With every estimate at its high figure it is $2,211.13. Two rows decide most of it: the X500 V2 ARF kit and the Pixhawk 6C set are 30% of the money and neither price could be read. Order those two first. If they come to more than $505.00 together, use the reserve list before ordering anything else.

How the prices were found:

- **checked 2026-12-06**: the product page at Adafruit or PiShop, or the fee page at faa.gov, was opened and the price, stock and part number were read from it.
- **estimate, page could not be opened**: the seller's site refuses automated requests (holybro.com, getfpv.com, racedayquads.com, Amazon, DigiKey, Pololu and others). The figure comes from web search results where one showed a price, otherwise from general knowledge, and is given as a range. Expect the real price to differ.
- **estimate, local store**: an ordinary hardware store item with no fixed product.

The shipping allowance covers about seven orders: Adafruit, PiShop, the aircraft seller, a hobby seller for batteries and radio, the Remote ID seller, Pololu and DigiKey. Sales tax is charged on goods, not on the two FAA fees.

Assumed owned and not priced: a laptop, access to a 3D printer, a USB cable for the Pixhawk, a USB cable of 2 m or more that fits the Pico, a way to write the microSD card from the laptop, side cutters, small pliers, scissors, a hobby knife, a flat screwdriver, masking tape and a marker. See also "Use what you own".

## Buy in this order

Tick the "Own?" box on any row you already have and skip it. Then place the orders in this order. The "Buy" column in the tables carries the same numbers.

| Order | When | What | Expected cost before tax |
| --- | --- | --- | --- |
| 1 | Before Module 1 | The two Holybro boxes first (ARF kit, Pixhawk 6C set). Then pack A, charger, cell checker, smoke stopper, metal box, sand, glasses, multimeter, soldering and crimp tools, hex keys, all harness materials, BEC, receiver, Raspberry Pi. The thrust stand electronics ride along on the same Adafruit and PiShop orders to save shipping | $1,010.53 |
| 2 | Before Module 2 | Camera, camera cable, microSD card, standoffs, telemetry radio pair, Remote ID module. Put the PiShop and Adafruit rows on the order 1 carts and the radio pair on the Holybro order | $200.59 |
| 3 | Can wait until Module 3 | Transmitter and its cells, spare propellers, watt meter, stand hardware, filament, fiberglass and epoxy, gloves, dust mask, thread locker, paint marker | $202.00 |
| 4 | Can wait until the certificate is held | Pack B, tarp and stakes, wind meter, FAA registration. The knowledge test fee is paid when you book the test, which is what earns the certificate | $272.00 |

## Totals by group

| Group | Subtotal |
| --- | --- |
| Aircraft | $517.00 |
| Radio and ground | $157.98 |
| Power and batteries | $133.95 |
| Payload | $114.10 |
| Remote ID | $95.00 |
| Harness materials | $82.30 |
| Bench tools and safety | $250.94 |
| Thrust stand | $51.85 |
| Structures | $65.00 |
| Field and test target | $37.00 |
| Fees | $180.00 |
| **Goods and fees** | **$1,685.12** |
| Sales tax, 6.25% of $1,505.12 | $94.07 |
| Shipping allowance | $60.00 |
| **Expected total** | **$1,839.19** |

## Parts by group

"0 on" means Module 0 and every module after it. For an estimate row, the unit price is the expected figure and the range is in the status column.

### Aircraft

| Own? | Buy | Item | Exact part or SKU | Supplier | Qty | Unit price | Line total | Price status | Used in module | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [ ] | 1 | Frame, motors, ESCs, props, power distribution board | Holybro X500 V2 ARF Kit. Resellers show SKU30125 (not confirmed). The bare frame kit is SKU30120 on docs.holybro.com: do not buy that one | [GetFPV](https://www.getfpv.com/holybro-x500-v2-arf-kit.html) or [Holybro store](https://holybro.com/products/x500-v2-kits) | 1 | $265.00 | $265.00 | estimate, page could not be opened. Range $199.00 to $330.00 | 1, 3 | Search on 2026-12-06 showed $329.99 at one US seller, an older $199.00 listing, and UK prices near 230 to 240 pounds. $265 is the midpoint. Holds four 2216 KV920 motors and four BLHeli S 20 A ESCs already fitted, six 1045 propellers, the power distribution board (XT60 in, XT30 out) and hand tools. No soldering. See "What each Holybro box contains". |
| [ ] | 1 | Autopilot, power module, GPS | Holybro Pixhawk 6C set with PM02 V3 power module and M10 GPS, GPS connector option JST-GH 10 pin. SKU not confirmed | [Holybro store](https://holybro.com/) or [GetFPV](https://www.getfpv.com/) | 1 | $240.00 | $240.00 | estimate, page could not be opened. Range $210.00 to $270.00 | 1, 2, 4 | No US listing of this exact set showed a price in search. Nearby sets: 6C with PM02 and M9N GPS $212, 6C with PM06 and M10 GPS $245.99, bare 6C $150.99 to $189.99. Several were out of stock. The set includes the cable set. The Pixhawk arrives with PX4 firmware: Module 2 loads ArduPilot. The M10 GPS needs ArduPilot 4.3 or newer (docs.holybro.com). |
| [ ] | 3 | Spare propellers | Holybro 1045 propellers for the X500 V2, the type with the hub that fits the kit motors, two clockwise and two counterclockwise. SKU not confirmed | The seller of the ARF kit | 1 | $12.00 | $12.00 | estimate, page could not be opened. Range $8.00 to $16.00 | 3, 4, 5, 6 | Added back on 2026-12-06. No price found in search. The ARF kit holds six propellers, two more than the aircraft uses. The thrust stand in Module 3 and the first flights in Modules 4 and 5 are where propellers break, and the Module 6 kit list carries spares. A chipped or bent propeller is never flown. |

**Subtotal, Aircraft: $517.00**

### Radio and ground

| Own? | Buy | Item | Exact part or SKU | Supplier | Qty | Unit price | Line total | Price status | Used in module | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [ ] | 1 | Radio control receiver | RadioMaster RP3 V2 ExpressLRS 2.4 GHz nano receiver. SKU not confirmed | [AMain Hobbies](https://amainhobbies.com/radiomaster-rp3-v2-expresslrs-elrs-2.4ghz-receiver-rm-hp0157.rx-rp3-v2/p1587085) | 1 | $19.99 | $19.99 | estimate, page could not be opened. Range $19.99 to $22.99 | 1, 4 | Earlier search showed $19.99 to $22.99. Solder pads, no connector. W8 feeds it 5 V from TELEM3. Its 5 V rating could not be confirmed on a page, so read the supply voltage printed on the board or its paper insert before W8 is plugged in (Module 1 Lesson 3 has you read the pads). |
| [ ] | 2 | Telemetry radio pair | Holybro SiK Telemetry Radio V3, 915 MHz, 100 mW, pair. Holybro page shows SKU 17012, variant not confirmed | [Holybro store](https://holybro.com/products/sik-telemetry-radio-v3) | 1 | $58.99 | $58.99 | estimate, page could not be opened. Range $58.99 to $90.00 | 2, 3, 4 | Search showed $58.99 on the Holybro page. SparkFun lists the same pair at $149.95: do not pay that. Order it with the Pixhawk set to share shipping. |
| [ ] | 3 | Radio control transmitter | RadioMaster Pocket, ExpressLRS 2.4 GHz version (not CC2500). SKU not confirmed | [RaceDayQuads](https://www.racedayquads.com/products/radiomaster-pocket-edgetx-rc-transmitter-choose-version) | 1 | $65.00 | $65.00 | estimate, page could not be opened. Range $54.99 to $84.49 | 3, 4 | Search showed $54.99 to $84.49 across US sellers. ArduPilot will not run a motor test until the radio is calibrated, so this is needed before Module 3 Lesson 2. |
| [ ] | 3 | Transmitter cells | 18650 lithium-ion cells, the type the Pocket manual names. SKU not confirmed | [RaceDayQuads](https://www.racedayquads.com/) | 2 | $7.00 | $14.00 | estimate, page could not be opened. Range $5.00 to $10.00 each | 3, 4 | The Pocket is normally sold without cells. Read the cell type in its manual before buying. No price found in search. |

**Subtotal, Radio and ground: $157.98**

### Power and batteries

| Own? | Buy | Item | Exact part or SKU | Supplier | Qty | Unit price | Line total | Price status | Used in module | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [ ] | 1 | Flight battery, pack A | 4S 5000 mAh LiPo soft pack with XT60. SKU not confirmed | [RaceDayQuads](https://www.racedayquads.com/) | 1 | $55.00 | $55.00 | estimate, page could not be opened. Range $44.00 to $65.00 | 1, 3, 4 | Search showed 4S 5000 mAh XT60 packs from $44 to about $64, and an RDQ 4S 5500 mAh XT60 pack at $57.99. Check the listing says XT60, not XT90 or EC5. If you buy 5500 mAh, see Corrections. |
| [ ] | 4 | Flight battery, pack B | Same pack as A | Same seller as pack A | 1 | $55.00 | $55.00 | estimate, page could not be opened. Range $44.00 to $65.00 | 5, 6 | First used in the Module 5 flight cards. Buy it with pack A if the first order is running at or under the expected prices. |
| [ ] | 1 | Payload regulator (BEC) | Pololu 5V, 3.2A Step-Down Voltage Regulator D36V28F5, Pololu item 3782 | [Pololu](https://www.pololu.com/product/3782) | 1 | $23.95 | $23.95 | estimate, page could not be opened. Range $23.95 to $28.00 | 1, 2 | Search showed $23.95. Its page gives 5.3 V to 50 V in, so a full 4S pack (16.8 V) is inside the range. Bare board. Before it feeds the Pi, measure its output with no load: 4.8 V to 5.2 V (Module 1 Build Session A, node N7). Adafruit and PiShop were checked for a substitute: see compatibility check 5. |

**Subtotal, Power and batteries: $133.95**

### Payload

| Own? | Buy | Item | Exact part or SKU | Supplier | Qty | Unit price | Line total | Price status | Used in module | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [ ] | 1 | Companion computer | Raspberry Pi 4 Model B, 2 GB. PiShop SKU 2GB-9003, maker part SC0193 | [PiShop.us](https://www.pishop.us/product/raspberry-pi-4-model-b-2gb/) | 1 | $67.50 | $67.50 | checked 2026-12-06, in stock (781) | 1, 2 | Module 1 powers it through the 5 V header pins, so it is needed early. Adafruit lists the same board at $80.00, out of stock. |
| [ ] | 2 | Camera | Raspberry Pi Camera Module 3, standard lens. PiShop SKU 46-1, maker part SC1223 | [PiShop.us](https://www.pishop.us/product/raspberry-pi-camera-module-3/) | 1 | $29.25 | $29.25 | checked 2026-12-06, in stock (605) | 2 | Not Wide, not NoIR. Adafruit product 5657 is the same camera at the same price. |
| [ ] | 2 | Camera cable, 300 mm (W4) | Flex Cable for Raspberry Pi Camera or Display, 300 mm. Adafruit product 1648 | [Adafruit](https://www.adafruit.com/product/1648) | 1 | $1.95 | $1.95 | checked 2026-12-06, in stock | 2, 3 | The camera ships with a short cable. This one lets the pod sit under the frame. |
| [ ] | 2 | microSD card | SanDisk Ultra microSDHC 32 GB, Class 10, blank. PiShop SKU 964, maker part SDSQUNR-032G-GN3MN | [PiShop.us](https://www.pishop.us/product/microsd-card-32-gb-class-10-blank/) | 1 | $13.95 | $13.95 | checked 2026-12-06, in stock (1519) | 2 |  |
| [ ] | 2 | Standoffs | Nylon M2.5 standoff set, pack of 4 with screws and nuts. PiShop SKU 1149 | [PiShop.us](https://www.pishop.us/product/nylon-11mm-m2-5-standoff-set-pack-of-4/) | 1 | $1.45 | $1.45 | checked 2026-12-06, in stock (30) | 2, 3 | The page title says 12 mm and its specification says 11 mm. Either mounts the Pi. |

**Subtotal, Payload: $114.10**

### Remote ID

| Own? | Buy | Item | Exact part or SKU | Supplier | Qty | Unit price | Line total | Price status | Used in module | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [ ] | 2 | Remote ID broadcast module | BlueMark DroneBeacon db120, with battery. FAA declaration of compliance RID000000058 | [DSLRPros](https://www.dslrpros.com/products/dronebeacon-db120-remoteid-broadcast-module-with-battery) or a US seller on [BlueMark where to buy](https://bluemark.io/where-to-buy/) | 1 | $95.00 | $95.00 | estimate, page could not be opened. Range $59.99 to $130.00 | 2, 4, 5, 6 | Search showed $59.99 (sale, sold out), $89, $94, $119 and $130. **On the FAA accepted list, checked 2026-12-06** (see "Remote ID check"). Stand-alone, no wire to the Pixhawk. Module 2 Lesson 3 places it and Module 4 Lesson 1 tests it with a phone app. If money is short it can wait until Module 4. |

**Subtotal, Remote ID: $95.00**

### Harness materials

| Own? | Buy | Item | Exact part or SKU | Supplier | Qty | Unit price | Line total | Price status | Used in module | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [ ] | 1 | Wire, 20 AWG (W2 source leg) | Silicone stranded wire, 20 AWG, red and black, 1 m of each or more. SKU not confirmed | [RaceDayQuads](https://www.racedayquads.com/) | 1 | $6.00 | $6.00 | estimate, page could not be opened. Range $4.00 to $9.00 | 1 | No price found in search. Adafruit has 20 AWG silicone wire in stock (product 6179, $5.50, checked) but only in black, and W2 is a power wire where red and black must be told apart. Order this with the battery. |
| [ ] | 1 | Wire, 22 AWG (W2 load leg) | Silicone stranded wire, 22 AWG, red and black, 1 m of each or more. SKU not confirmed | [RaceDayQuads](https://www.racedayquads.com/) | 1 | $5.00 | $5.00 | estimate, page could not be opened. Range $3.00 to $8.00 | 1, 5 | No price found in search. Also the sample wire for the Module 5 crimp study. Adafruit product 6180 ($4.25, checked) is black only, and its red and black 22 AWG spools were out of stock. |
| [ ] | 1 | Wire, 28 AWG (signal) | Silicone Cover Stranded-Core Ribbon Cable, 10 wires, 28 AWG, 1 m, black. Adafruit product 3890 | [Adafruit](https://www.adafruit.com/product/3890) | 1 | $3.95 | $3.95 | checked 2026-12-06, in stock (89) | 1 | Ten wires that peel apart, all black. Used for test lead T2 and spares, which carry no power. Mark each end with a colored heat shrink band. |
| [ ] | 1 | JST-GH pre-crimped leads | JST GH series pre-crimped leads, 28 AWG, socket contact on both ends, 150 mm or longer. SKU not confirmed | [DigiKey](https://www.digikey.com/) | 20 | $0.75 | $15.00 | estimate, page could not be opened. Range $0.60 to $1.00 each | 1 | Cut in half for 40 single-ended leads. No price found in search. Adafruit product 5754 (checked, $0.95, in stock) is a finished 6 pin JST-GH cable 100 mm long: too short for W3, usable as a spare for test lead T1. |
| [ ] | 1 | JST-GH housings | JST GHR-06V-S, 6 position. Part number from memory, confirm on the seller page | [DigiKey](https://www.digikey.com/) | 10 | $0.30 | $3.00 | estimate, page could not be opened. Range $0.20 to $0.50 each | 1 | TELEM2 and TELEM3 are 6 position. Spares cover housings whose latch wears out in the fault hunt. |
| [ ] | 1 | 0.1 inch housings and contacts | 0.1 inch (2.54 mm) crimp housing and female contact kit, the type sold as Dupont. SKU not confirmed | [DigiKey](https://www.digikey.com/) or any electronics seller | 1 | $10.00 | $10.00 | estimate, page could not be opened. Range $8.00 to $12.00 | 1, 2, 5 | Pi end of W2 and W3. Adafruit sells the housings alone (product 3145, checked, $1.95) but no loose contacts, and PiShop sells neither. |
| [ ] | 1 | XT30 connectors | XT30 male and female pairs, pack of 5 pairs. SKU not confirmed | [RaceDayQuads](https://www.racedayquads.com/) | 1 | $6.00 | $6.00 | estimate, page could not be opened. Range $5.00 to $8.00 | 1 | W2 plugs into the spare XT30 output on the power distribution board (docs.holybro.com). Hold the plug against the board socket before soldering to be sure you fit the mating half. |
| [ ] | 1 | Inline fuse holder | Inline mini blade (ATM) fuse holder with wire leads, rated 32 V DC or higher. SKU not confirmed | auto parts store | 2 | $3.00 | $6.00 | estimate, local store, no page. Range $2.00 to $4.00 each | 1 | One for W2, one spare. Safety item. Neither Adafruit nor PiShop sells one. |
| [ ] | 1 | Fuses, 3 A | Mini blade (ATM) fuses, 3 A, 32 V DC, pack. SKU not confirmed | auto parts store | 1 | $5.00 | $5.00 | estimate, local store, no page. Range $4.00 to $7.00 | 1 | Must fit the holder above. Safety item. |
| [ ] | 1 | Heat shrink | Heat Shrink Tube Assortment Kit, 530 pieces, 1.5 mm to 10 mm, five colors. PiShop SKU 1258-1 | [PiShop.us](https://www.pishop.us/product/heat-shrink-tube-assortment-kit-530-pieces/) | 1 | $6.95 | $6.95 | checked 2026-12-06, in stock (17) | 1 on | Also your wire labels: write the cable name on a yellow sleeve with a fine marker before shrinking it. |
| [ ] | 1 | Screw terminal strip | Terminal block, 4 pin Euro style. Adafruit product 677. Three blocks give 12 positions | [Adafruit](https://www.adafruit.com/product/677) | 3 | $2.50 | $7.50 | checked 2026-12-06, in stock | 1 | For T1, T2 and R-LOAD. The page gives a wire range of 14 to 22 AWG. For a 28 AWG lead, strip 10 mm and fold the bare end double so the screw grips it, then tug. |
| [ ] | 1 | Load resistor | Resistor, 10 ohm, 10 W, wirewound. SKU not confirmed | [DigiKey](https://www.digikey.com/) | 1 | $4.00 | $4.00 | estimate, page could not be opened. Range $2.00 to $6.00 | 1 | R-LOAD. Neither Adafruit nor PiShop sells one. Order it with the JST-GH leads. |
| [ ] | 1 | Resistor, 10 kilohm | Resistor 10K ohm, axial, pack of 10. PiShop SKU 676 | [PiShop.us](https://www.pishop.us/product/resistor-10k-ohm-16w-5-axial-pack-of-10/) | 1 | $0.95 | $0.95 | checked 2026-12-06, in stock (469) | 1 |  |
| [ ] | 1 | Jumper wires | Male to Male Jumper Cable, 40 pieces, 20 cm. PiShop SKU 284 | [PiShop.us](https://www.pishop.us/product/male-to-male-jumper-cable-x-40-20cm/) | 1 | $2.95 | $2.95 | checked 2026-12-06, in stock (45) | 1, 3 | Probe adapters in Module 1, breadboard wiring in Module 3. |

**Subtotal, Harness materials: $82.30**

### Bench tools and safety

| Own? | Buy | Item | Exact part or SKU | Supplier | Qty | Unit price | Line total | Price status | Used in module | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [ ] | 1 | Multimeter | Digital multimeter with DC volts, ohms, continuity, a millivolt range and a 10 A DC range. Model not fixed | hardware store | 1 | $25.00 | $25.00 | estimate, local store, no page. Range $18.00 to $35.00 | 0 on | Adafruit product 2034 and PiShop SKU 2158-1 (model 9205B+, 20 A range, $17.50 on both pages) fit but were out of stock at both on 2026-12-06. Buy that one if it is back. |
| [ ] | 1 | Soldering iron | Adjustable 60W Pen-Style Soldering Iron, 120 VAC. Adafruit product 3685 | [Adafruit](https://www.adafruit.com/product/3685) | 1 | $19.95 | $19.95 | checked 2026-12-06, in stock (97) | 1 on | 280 to 480 degrees C, takes Hakko tips. Comes without a stand. |
| [ ] | 1 | Soldering iron stand | Soldering iron stand with sponge. SKU not confirmed | hardware store | 1 | $9.00 | $9.00 | estimate, local store, no page. Range $6.00 to $11.00 | 1 on | A hot iron needs a stand. Adafruit product 150 is $10.95 but out of stock. |
| [ ] | 1 | Solder | Rosin core solder, 60/40 or 63/37, 0.5 to 0.8 mm, small spool. SKU not confirmed | hardware store | 1 | $10.00 | $10.00 | estimate, local store, no page. Range $8.00 to $14.00 | 1 on | Every solder spool at Adafruit was out of stock (product 1886 is $9.25). Rosin core solder carries its own flux, so the separate flux pen was cut: see "What was cut". |
| [ ] | 1 | Crimp tool | Ratcheting Crimper Pliers, 18 to 28 AWG. Adafruit product 1213 | [Adafruit](https://www.adafruit.com/product/1213) | 1 | $10.00 | $10.00 | checked 2026-12-06, in stock, sale price | 1, 5, 7 | The page shows "On Sale $34.95 $10.00". If the sale has ended, pay $34.95 and take the difference from the reserve list. Ratcheting, three slots, for the 0.1 inch contacts on 28 to 22 AWG wire. See "Two questions settled". |
| [ ] | 1 | Wire strippers | Hakko CSP-30-1 wire stripper, 20 to 30 AWG | hardware store or any electronics seller | 1 | $17.50 | $17.50 | estimate, price read on Adafruit, out of stock there. Range $15.00 to $25.00 | 1 on | Adafruit product 527 is $17.50 but out of stock. The in-stock Adafruit stripper (product 4747) only goes down to 24 AWG, too coarse for the 28 AWG leads. |
| [ ] | 1 | Hex key set | Rainbow Allen Wrench / Hex Key Set, Metric, 9 piece. Adafruit product 5473 | [Adafruit](https://www.adafruit.com/product/5473) | 1 | $12.50 | $12.50 | checked 2026-12-06, in stock (63) | 3, 5 | Added back on 2026-12-06. The frame kit comes with hand tools (docs.holybro.com), but the page does not say which sizes. The lessons use 1.5, 2.0, 2.5 and 3.0 mm keys to assemble the frame and for the Module 5 torque checks, where a key is also the lever arm. Check the sizes when the set arrives. Tick "Own?" and skip this row if you already own metric hex keys or drivers. |
| [ ] | 1 | Cell checker | LiPo cell voltage checker, 1S to 8S, with display. SKU not confirmed | [RaceDayQuads](https://www.racedayquads.com/) | 1 | $10.00 | $10.00 | estimate, page could not be opened. Range $6.00 to $15.00 | 0 on | Used in the power check in SAFETY.md. Safety item. No price found in search. |
| [ ] | 1 | Smoke stopper | XT60 smoke stopper (current-limiting plug), for example VIFLY ShortSaver 2. SKU not confirmed | [GetFPV](https://www.getfpv.com/) | 1 | $13.00 | $13.00 | estimate, page could not be opened. Range $10.00 to $16.00 | 1 on | Safety item. No price found in search. |
| [ ] | 1 | Balance charger | ToolkitRC M6AC, 1S to 6S, XT60 output. SKU not confirmed | [RaceDayQuads](https://www.racedayquads.com/products/toolkitrc-m6ac-300w-15a-1-6s-ac-charger-xt60) | 1 | $71.99 | $71.99 | estimate, page could not be opened. Range $71.99 to $90.00 | 0 on | Earlier search showed $71.99. Safety item: not swapped for a cheaper charger. If its box has no XT60 charge lead, add one (about $6). |
| [ ] | 1 | Metal battery box | Steel ammo can, .50 caliber size | hardware or surplus store | 1 | $20.00 | $20.00 | estimate, local store, no page. Range $15.00 to $25.00 | 0 on | Safety item. SAFETY.md: charge with the lid resting on top, not latched. |
| [ ] | 1 | Sand for the fire bucket | One bag of dry play sand, in a metal bucket you own | hardware store | 1 | $6.00 | $6.00 | estimate, local store, no page. Range $5.00 to $8.00 | 0 on | Safety item. If you own no metal bucket, add about $6 for one. |
| [ ] | 1 | Safety glasses | Safety glasses marked ANSI Z87.1 | hardware store | 1 | $8.00 | $8.00 | estimate, local store, no page. Range $5.00 to $12.00 | 0 on | Safety item. |
| [ ] | 3 | Dust mask | N95 mask, 2 pack | hardware store | 1 | $5.00 | $5.00 | estimate, local store, no page. Range $3.00 to $8.00 | 3 | For cutting cured fiberglass in Module 3. |
| [ ] | 3 | Thread locker | Medium strength (blue) thread locker, smallest tube | hardware store | 1 | $8.00 | $8.00 | estimate, local store, no page. Range $6.00 to $10.00 | 3, 5 | For metal to metal screws only. |
| [ ] | 3 | Paint marker | Paint marker in a color that shows on black carbon | hardware store | 1 | $5.00 | $5.00 | estimate, local store, no page. Range $4.00 to $7.00 | 3, 5 | Witness marks in Module 3 and torque stripes in Module 5. |

**Subtotal, Bench tools and safety: $250.94**

### Thrust stand

| Own? | Buy | Item | Exact part or SKU | Supplier | Qty | Unit price | Line total | Price status | Used in module | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [ ] | 1 | Load cell, 5 kg | Strain Gauge Load Cell, 4 wires, 5 kg, 75 mm long. Adafruit product 4541 | [Adafruit](https://www.adafruit.com/product/4541) | 1 | $3.95 | $3.95 | checked 2026-12-06, in stock | 3, 5, 7 | Choose the "5Kg, 75mm long" option on the page. The page gives no hole or thread sizes: measure the holes on the part before you drill the stand or buy bolts. |
| [ ] | 1 | Load cell amplifier | Adafruit HX711 24-bit ADC for Load Cells. Adafruit product 5974 | [Adafruit](https://www.adafruit.com/product/5974) | 1 | $9.95 | $9.95 | checked 2026-12-06, in stock | 3, 5, 7 | Screw terminals marked E+, E-, A-, A+. Module 3 Lesson 2 already cites this board. |
| [ ] | 1 | Microcontroller | Raspberry Pi Pico H (headers fitted). PiShop SKU 35-1, maker part SC0917 | [PiShop.us](https://www.pishop.us/product/raspberry-pi-pico-h-pre-soldered-headers/) | 1 | $5.00 | $5.00 | checked 2026-12-06, in stock (407) | 3, 5, 7 |  |
| [ ] | 1 | Breadboard | Half Sized Premium Breadboard, 400 tie points. Adafruit product 64 | [Adafruit](https://www.adafruit.com/product/64) | 1 | $4.95 | $4.95 | checked 2026-12-06, in stock (9) | 3 | If it has sold out, the full size board (product 239, $5.95, in stock) does the same job. |
| [ ] | 3 | Inline watt meter | Inline DC watt meter (volts, amps, watts), 60 V and 100 A class, with XT60 connectors fitted on both ends. SKU not confirmed | [RaceDayQuads](https://www.racedayquads.com/) or the battery seller | 1 | $20.00 | $20.00 | estimate, page could not be opened. Range $15.00 to $25.00 | 3, 5 | Buy one with XT60 plugs already fitted so no heavy wire or loose XT60s are needed. The Adafruit panel meter (product 3626, $17.50) stops at 20 A, which is the ESC rating, so it was not chosen. |
| [ ] | 3 | Stand hardware | Bolts to fit the load cell, wood base, small screws | hardware store | 1 | $8.00 | $8.00 | estimate, local store, no page. Range $5.00 to $10.00 | 3 | Buy after measuring the load cell holes. |

**Subtotal, Thrust stand: $51.85**

### Structures

| Own? | Buy | Item | Exact part or SKU | Supplier | Qty | Unit price | Line total | Price status | Used in module | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [ ] | 3 | Fiberglass and epoxy | Small fiberglass kit: woven glass cloth plus two-part epoxy resin and hardener | hardware or marine store | 1 | $35.00 | $35.00 | estimate, local store, no page. Range $25.00 to $45.00 | 3 | Pick epoxy, not polyester resin, for indoor work. |
| [ ] | 3 | Nitrile gloves | Nitrile disposable gloves, small box | hardware store | 1 | $10.00 | $10.00 | estimate, local store, no page. Range $8.00 to $12.00 | 3 |  |
| [ ] | 3 | Printer filament | PETG or PLA filament, 1.75 mm or the size the printer takes, smallest spool sold (250 g to 1 kg) | the printer owner, or any 3D printing seller | 1 | $20.00 | $20.00 | estimate, local store, no page. Range $15.00 to $25.00 | 3, 5 | Added back on 2026-12-06. The pod, its caps and the test coupons in Module 3 are printed, and so are the Module 5 study coupons if you pick design (c). Ask the owner of the printer what it runs before you buy. If the makerspace or school supplies filament, tick "Own?" and skip this row. |

**Subtotal, Structures: $65.00**

### Field and test target

| Own? | Buy | Item | Exact part or SKU | Supplier | Qty | Unit price | Line total | Price status | Used in module | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [ ] | 4 | Brown tarp | Brown poly tarp, 8 ft x 10 ft nominal, folded to 2 m x 2 m, plus four stakes | hardware store | 1 | $12.00 | $12.00 | estimate, local store, no page. Range $10.00 to $15.00 | 4, 5, 6 | A 6 ft x 8 ft tarp is too small on one side. |
| [ ] | 4 | Wind meter | Handheld anemometer reading in m/s. SKU not confirmed | [Amazon](https://www.amazon.com/) or a sporting goods store | 1 | $25.00 | $25.00 | estimate, page could not be opened. Range $20.00 to $40.00 | 4, 5, 6 | For the 8 m/s wind limit in MR-9. Adafruit and PiShop sell only bare wind sensors (Adafruit product 1733, $44.95), not a handheld meter. |

**Subtotal, Field and test target: $37.00**

### Fees

| Own? | Buy | Item | Exact part or SKU | Supplier | Qty | Unit price | Line total | Price status | Used in module | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [ ] | 4 | FAA knowledge test | Unmanned Aircraft General, Small (UAG), paid to the testing center when you book | [FAA](https://www.faa.gov/faq/how-much-does-it-cost-get-remote-pilot-certificate) | 1 | $175.00 | $175.00 | checked 2026-12-06 on faa.gov, approximate | FAA study | The FAA page says testing centers charge "approximately $175". The testing vendor site could not be opened, so the exact fee is the one shown when you book. No sales tax. |
| [ ] | 4 | FAA registration | Part 107 registration in FAADroneZone, per aircraft, valid three years | [FAA](https://www.faa.gov/uas/getting_started/register_drone) | 1 | $5.00 | $5.00 | checked 2026-12-06 on faa.gov | 4 | $5 per aircraft under Part 107, also set in 14 CFR 48.30. You enter the Remote ID module serial number here. No sales tax. |

**Subtotal, Fees: $180.00**

## What was cut to fit the ceiling

The first priced list came to $1,874.91 before tax, shipping and about $95 of items the modules added later. With tax and shipping that is well over $1,800. These changes are already applied in the tables above. On 2026-12-06 three of the cuts were reversed, because the lessons need the items: hex keys, printer filament and spare propellers. That puts the expected total back over the ceiling, as the top of this file says. No safety item was cut: the metal box, sand, glasses, smoke stopper, fuses and holders, cell checker and the ToolkitRC charger all stay, and a soldering iron stand and a dust mask were added.

| Cut or swap | Was | Now | Why it is safe to cut |
| --- | --- | --- | --- |
| Torque driver | $60.00 | Not bought | Module 5 Lesson 2 measures torque with the load cell and a lever. The driver is optional there |
| Soldering iron | Pinecil V2 plus 65 W USB-C supply, $60.00 | Adafruit 60 W adjustable iron, $19.95 checked, plus a $9.00 stand | Same joints, less money, and the price could be read |
| Crimp tool | Engineer PA-09, $45.00 (now $49.95 at Adafruit) | Adafruit ratcheting crimper, $10.00 on sale, $34.95 list | See "Two questions settled" |
| Spare propellers | $12.00 | **Added back**, $12.00 | The kit's two spares cover one breakage of each direction. A second breakage would stop the flight cards |
| 14 AWG wire and XT60 connector pack | $17.00 | Not bought | No lesson solders an XT60. The watt meter is specified with XT60 plugs fitted |
| Charge lead | $6.00 | Not bought | Only needed if the charger box has no XT60 lead |
| Wire labels | $10.00 | Yellow heat shrink from the PiShop kit and a fine marker, or masking tape and a pen | Every cable still gets a label at both ends |
| Hex drivers | $15.00 | **Added back** as Adafruit product 5473, $12.50 checked | docs.holybro.com says tools for installation are in the frame kit but not which sizes. The lessons name 1.5, 2.0, 2.5 and 3.0 mm |
| Flux pen | $7.95 checked (Adafruit product 3468) | Not bought | Rosin core solder carries flux. Add it back first if money is left: it helps on the XT30 joints |
| Printer filament | $20.00 | **Added back**, $20.00 | The pod and coupons must be printed. Ask the printer's owner what filament it runs before buying any |
| Kitchen scale, first aid kit, mixing cups, zip ties, cooler, cones | About $69 | Use what you own | See the next section |

**Reserve list.** The expected total is over the ceiling, so start here, and use it in this order:

1. Tick every "Own?" box that is true. Metric hex keys ($12.50), filament supplied with the printer ($20.00) and a multimeter are the likely ones.
2. Borrow a multimeter with a 10 A DC range instead of buying one (frees about $25), or buy the 9205B+ at $17.50 if Adafruit or PiShop has it back in stock.
3. Buy the Remote ID module from whichever US seller on BlueMark's list is cheapest on the day. The search range was $59.99 to $130.
4. Wait on pack B until the Module 5 flight cards are a week away.
5. If the two Holybro rows together cost more than $505, the list cannot meet $1,800 with tax and shipping unless items 1 to 3 free more than the overrun. Stop and tell the course builder before ordering the rest. Do not save money on the safety rows.

## Use what you own

These are needed but are not in the total, because most households have them. If you have to buy one, the total goes over the ceiling by about that much.

| Item | Used in | Price if you must buy |
| --- | --- | --- |
| Digital kitchen scale, 5 kg, 1 g steps | Module 3 on (weight budget, MR-8) | About $13 |
| First aid kit | All field sessions | About $15 |
| Disposable cups and stir sticks for epoxy | Module 3 | About $6 |
| Zip ties, 100 mm | Module 1 on | About $5 |
| Small insulated cooler and a thermometer | Module 6 | About $20 |
| Four cones or stakes for the takeoff area | Modules 4 to 6 | About $10 |
| Hand warmers, a takeoff pad (a doormat or a square of plywood) | Module 6 | About $8 |
| Binoculars for the wildlife observer | Module 6 | Borrow |
| Metal bucket for the sand | Module 0 on | About $6 |
| Two bench clamps, plywood offcut, 12 litre bucket, string, dowel | Module 3 | Household |
| Tape measure (5 m), 30 m tape or measuring wheel, steel ruler, double-sided foam tape, a scrap plate about 150 x 100 mm | Module 2 on | Household or borrow |
| Hand drill with bits, fine-tooth saw, sandpaper, calipers if you can borrow them | Module 3 | Household or borrow |
| A nut driver or small wrench for M3 nuts (small pliers will do) | Modules 3 and 5 | Household |
| A stiff bar about 250 mm long, a pivot bolt, red paper tags | Module 5 | Household |
| A magnifier, 10x loupe or USB microscope, and locking pliers | Module 1 (magnifier or phone camera), Module 7 | About $20, or borrow |

## Two questions settled

**Which crimp tool.** Buy the Adafruit ratcheting crimper (product 1213), not the Engineer PA-09. The PA-09 is not a ratcheting tool. Module 1 Lesson 4 says aerospace practice calls for a ratcheting tool, and the JST-GH ends are bought already crimped, so the only contacts you crimp are the 0.1 inch ones on 28 to 22 AWG wire, which is inside this tool's 18 to 28 AWG range. Module 5 Lesson 4 design (a) then compares this tool (group A) against the same contact closed with plain pliers (group B), with a soldered joint as an optional group C. Every tool for that study is already on this list. No second crimp tool is needed.

**Torque driver.** Not bought. No maker's torque value for the frame screws was found, and Module 5 Lesson 2 gets a reference torque from the load cell and a lever. If you later want one, buy it after that lesson, when you know the range you need.

## What each Holybro box contains

Read on docs.holybro.com on 2026-12-06. The Holybro store itself could not be opened, so check the "includes" list on the page you buy from against this.

| Box | Contains | Does not contain |
| --- | --- | --- |
| **X500 V2 ARF Kit** (buy this) | The X500 V2 frame kit (carbon plates, arms, landing gear, platform board, rails, battery mount with two straps, hand tools), with four Holybro 2216 KV920 motors and four BLHeli S 20 A ESCs fitted and wired to XT30 plugs, six 1045 propellers, and the power distribution board (XT60 for the battery, XT30 for ESCs and peripherals) | Autopilot, power module, GPS, radios, battery |
| **X500 V2 Frame Kit**, SKU30120 (do not buy) | The frame parts only | Motors, ESCs, propellers |
| **Pixhawk 6C set with PM02 V3 and M10 GPS** (buy this) | Pixhawk 6C, PM02 V3 power module (XT60, 2S to 12S input), M10 GPS with compass and safety switch, cable set | Telemetry radios, receiver |
| **PX4 Development Kit X500 V2** (do not buy) | Everything in the ARF kit, plus a Pixhawk 6C, a PM02 V3, a SiK Telemetry Radio V3 and a GPS. The docs page lists the GPS as **M8N**, not M10 | Receiver, transmitter, battery. Search showed $769.00, about $200 more than the three separate rows here |

Rules that stop a double purchase:

- If you buy the ARF Kit, buy the Pixhawk 6C set and the SiK radio pair separately, as this list does.
- If you ever buy the PX4 Development Kit instead, strike the ARF kit, the Pixhawk set and the SiK radio rows. Its GPS is listed as M8N, so AIRCRAFT.md would need changing.
- Sellers offer the Pixhawk 6C with different power modules (PM02, PM06, PM07) and GPS units (M8N, M9N, M10). Pick PM02 V3 and M10. The standard M10 GPS comes with three connector options: pick the JST-GH 10 pin one. If only an M9N or M8N set is in stock, it plugs into the same port, but tell the course builder so AIRCRAFT.md is changed.
- The ARF kit motors are 920 KV. Read the label on a motor when the kit arrives.

The ARF kit contents come from the "preinstalled items" list on the Holybro development kit page and from reseller listings. Holybro has no separate docs page for the ARF kit.

## Remote ID check

Checked 2026-12-06 against the FAA declaration of compliance system at [uasdoc.faa.gov/listDocs](https://uasdoc.faa.gov/listDocs). The page is a script-driven app that a plain page fetch cannot read, so the list was read through the public search the page itself calls (`https://uasdoc.faa.gov/api/v1/publicDOCRev?search=bluemark`). To see it yourself, open the first link in a browser and type "BlueMark" in the search box.

| Maker and model | FAA tracking number | Type | Status |
| --- | --- | --- | --- |
| **BlueMark db120** (the module in this list) | **RID000000058** | Broadcast Module | **accepted** (2022-11-23) |
| BlueMark db121 (no battery, powered from the aircraft) | RID000000088 | Broadcast Module | accepted |
| BlueMark db121pcb | RID000000089 | Broadcast Module | accepted |
| BlueMark db150 | RID000001962 | Broadcast Module | accepted |
| Dronetag Beacon | RID000000045 | Broadcast Module | accepted |
| Dronetag Mini | RID000000025 | Broadcast Module | accepted |
| uAvionix pingRID | RID000000132 | Broadcast Module | accepted |
| Zing Drone Solutions Z-RID Lite V2 | RID000001141 | Broadcast Module | accepted |
| Holybro (any model) | none | none | **not on the list** |

Any accepted stand-alone broadcast module with its own GPS and battery can replace the db120 without changing the aircraft. The Holybro Remote ID module is not a substitute: Holybro's own page says it is aimed at manufacturers who file their own declaration with the FAA. When the module arrives, check that the serial number on it is the one you type into FAADroneZone.

## Do not buy

| Item | Why | Rough price |
| --- | --- | --- |
| PX4 Development Kit X500 V2 | Duplicates three rows of this list and costs more | $769.00 in search |
| X500 V2 Frame Kit (SKU30120) | No motors or ESCs | $166.99 in search |
| Holybro Remote ID module, CubePilot Cube ID | Not on the FAA list for an individual builder | |
| Adafruit UBEC, product 1385 | Input is 6 to 16 V recommended and the page says its input capacitor may be rated 16 V. A full 4S pack is 16.8 V | $9.95 checked |
| Thermal camera | MISSION.md sets a visual-only payload | $250 to $2,000 or more |
| Tag telemetry receiver | Not in the mission | About $40 and up |
| Spare frame or arms | Buy single parts after a crash | |
| Raspberry Pi 5 | Different camera connector, more power than the BEC is sized for, changes W2 | $77.50 for 2 GB at PiShop, checked |

## Compatibility checks

**1. Battery connector and voltage match the power module. Confirmed.**
docs.holybro.com lists the PM02 V3 with an XT60 port, an input of 2S to 12S, a 5.2 V 3 A output and a 6 pin JST-GH cable, for the Pixhawk 6C. A 4S pack with XT60 fits. The board is listed at 60 A continuous and 100 A burst, but the same site says the XT60 plug and 12 AWG lead fitted to it are rated **30 A continuous and 60 A for under one minute**. Treat 30 A as the continuous limit of W1.
Sources: [Holybro power module comparison](https://docs.holybro.com/power-module-and-pdb/power-module-comparison), [Holybro connector and wire rating](https://docs.holybro.com/power-module-and-pdb/power-module/connector-and-wire-rating)

**2. Receiver and port.**
ExpressLRS receivers speak CRSF, which needs a full serial port. AIRCRAFT.md puts the receiver on TELEM3 through W8. Module 4 confirmed the port on ardupilot.org on 2026-12-06: TELEM3 is SERIAL5, set with `SERIAL5_PROTOCOL` 23, `RSSI_TYPE` 3 and bit 13 of `RC_OPTIONS`. TELEM3 pins 4 and 5 stay empty. The receiver's 5 V rating was not confirmed on a page: read it off the board before connecting W8.

**3. Remote ID.** See "Remote ID check". The db120 is accepted and needs no connection to ArduPilot.

**4. Pi 4 and the Camera Module 3 cable. Confirmed on the product pages.**
Stay with the Pi 4. The Adafruit 300 mm flex cable (product 1648) is the cable for the Pi 4 camera port. The Pi 5 uses a different, 22 pin cable.

**5. BEC input range covers 4S.**
The Pololu D36V28F5 is kept: its page (from search, not opened) gives 5.3 V to 50 V in and 5 V at up to 3.2 A out. Substitutes at the two stores that could be read:
- Adafruit UBEC, product 1385, $9.95, in stock: **does not fit.** The page says 6 V to 16 V recommended and that the input capacitor may be rated 16 V. A full pack is 16.8 V.
- Waveshare 29036 mini buck module at PiShop, SKU 351-1, $3.25: fits on paper (6 V to 36 V in, 5 V out, 0 to 4 A) but was **out of stock** on 2026-12-06. If it is in stock when you order, it saves about $20 and a separate shipment.
Whichever you buy, measure its output before it meets the Pi.
Sources: [Adafruit 1385](https://www.adafruit.com/product/1385), [PiShop SKU 351-1](https://www.pishop.us/product/mini-dc-dc-step-down-buck-converter-module-6-36v-input-3-3v-5v-switchable-output-4a-power-supply-regulator/), [Pololu 3782](https://www.pololu.com/product/3782)

**6. W2 tap. Confirmed.**
The X500 V2 power distribution board has XT30 outputs for ESCs and peripherals. W2 plugs into the spare one, so the XT30 pack on this list is needed.
Source: [Holybro X500 V2 kit page](https://docs.holybro.com/drone-development-kit/px4-development-kit-x500v2)

## Could not confirm

- The price, stock and SKU of every row marked "estimate". The two Holybro boxes matter most.
- What the Holybro store's Pixhawk 6C set page lists as included. docs.holybro.com describes the parts but not the store bundles.
- The RadioMaster RP3 V2 supply voltage and the BEC's pad names and output tolerance. Both are read off the parts in Module 1.
- The hole and thread sizes of the Adafruit load cell. Measure the part.
- The exact knowledge test fee. The FAA says "approximately $175".
- Whether every seller collects Massachusetts sales tax, and each seller's shipping charge.

## Corrections to AIRCRAFT.md

Applied on 2026-12-06 and no longer open: W8 on TELEM3, stand-alone Remote ID and retired W5, ARF kit named, Pi 2 GB, and the W2 row, which now names the spare XT30 output on the power distribution board. Module 3 Lesson 2 now names the Adafruit load cell this list buys.

Still open, and only if you buy something different from this list:

1. **Battery row, if you buy a 5500 mAh pack.** The capacity there and the 5.0 A charge figure in SAFETY.md change with it (1C becomes 5.5 A), and so does the 1,500 mAh reserve in Module 4.
2. **Autopilot row, if the M10 set cannot be bought.** If the set in stock has an M9N or M8N GPS, or you buy the PX4 Development Kit (M8N per the docs page), the "M10 GPS" wording changes.

## Parts for Modules 8 to 11

These are not in the list or the total above. Buy them only when you reach the module. Every price is an estimate: no seller page could be opened when these modules were written.

| Module | What you buy | Estimated cost | Full list |
| --- | --- | --- | --- |
| 8. Aircraft design | Balsa and small supplies for a hand-thrown glider | $17.50 | [module-8-aircraft-design/parts.md](module-8-aircraft-design/parts.md) |
| 9. Radio and Meshtastic mesh | Three Meshtastic radios (two Heltec Mesh Node T114, one SenseCAP T1000-E) and mounting supplies | about $128 | [module-9-radio-mesh/parts.md](module-9-radio-mesh/parts.md) |
| 10. Autonomy in forests | Benewake TFmini Plus lidar rangefinder, a foam panel and canes | about $72 | [module-10-forest-autonomy/parts.md](module-10-forest-autonomy/parts.md) |
| 11. South American forests | Nothing | $0 | [module-11-jungle-applications/parts.md](module-11-jungle-applications/parts.md) |
| **Total** |  | **about $218** |  |

## Parts for the space track

Not in any total above. Buy them when you reach the module. Every price is an estimate.

| Module | What you buy | Estimated cost | Full list |
| --- | --- | --- | --- |
| Space 1. Physics and orbits | String, tennis ball, tape measure, coffee filters, kitchen scale | about $34 | [space-1-physics-orbits/parts.md](space-1-physics-orbits/parts.md) |
| Space 2. Model rockets | A beginner kit, launch set, motors, parts for your own design, an altimeter. The capstone parts are listed separately in the same file | about $213, plus about $383 for the capstone | [space-2-model-rockets/parts.md](space-2-model-rockets/parts.md) |
| Space 3. Communication and satellites | Three Meshtastic radios and an RTL-SDR Blog V4 dipole kit. The radios are the same ones Module 9 uses | about $178 | [space-3-comms-satellites/parts.md](space-3-comms-satellites/parts.md) |
| Space 4. Rover | Chassis parts, motors, drivers, Raspberry Pi, sensors, AA NiMH cells | about $174 | [space-4-rover/parts.md](space-4-rover/parts.md) |
| **Total** |  | **about $600, or about $980 with the capstone** |  |

## Sources

Pages opened and read on 2026-12-06:

- PiShop.us product pages linked in the tables (Raspberry Pi 4 2 GB, Camera Module 3, Pico H, microSD, heat shrink kit, standoffs, jumper cables, 10K resistors, 9205B+ multimeter, Waveshare buck module)
- Adafruit product pages linked in the tables (1648, 3890, 677, 3685, 1213, 4541, 5473, 5974, 64, and for comparison 350, 527, 6179, 6180, 1385, 2034, 3145, 3468, 3626, 4292, 4747, 5657, 5754)
- [Holybro docs, PX4 Development Kit X500 V2](https://docs.holybro.com/drone-development-kit/px4-development-kit-x500v2)
- [Holybro docs, power module comparison](https://docs.holybro.com/power-module-and-pdb/power-module-comparison)
- [Holybro docs, connector and wire rating](https://docs.holybro.com/power-module-and-pdb/power-module/connector-and-wire-rating)
- [Holybro docs, standard M10, M9N and M8N GPS](https://docs.holybro.com/gps-and-rtk-system/m8n-m9n-m10-gps/standard-m10-m9n-m8n-gps/overview)
- [Holybro docs, Remote ID module](https://docs.holybro.com/radio/remote-id/overview-and-spec)
- [FAA, how much does it cost to get a remote pilot certificate](https://www.faa.gov/faq/how-much-does-it-cost-get-remote-pilot-certificate)
- [FAA, register your drone](https://www.faa.gov/uas/getting_started/register_drone)
- [FAA, Remote ID](https://www.faa.gov/uas/getting_started/remote_id)
- [FAA declaration of compliance system](https://uasdoc.faa.gov/listDocs)

Search results used for estimates on 2026-12-06. These pages were not opened:

- [GetFPV, Holybro X500 V2 ARF Kit](https://www.getfpv.com/holybro-x500-v2-arf-kit.html)
- [NewBeeDrone, Holybro X500 V2 kits](https://newbeedrone.com/a/p/products/holybro-x500-v2-kits)
- [Holybro store, PX4 Development Kit X500 V2](https://holybro.com/products/px4-development-kit-x500-v2)
- [Pyrodrone, Pixhawk 6C PM06 M10 set](https://pyrodrone.com/collections/tariffed-products/products/holybro-pixhawk-6c-plastic-case-pm06-power-module-m10-gps-flight-controller-set)
- [GetFPV, Pixhawk 6C PM02 V3 M9N set](https://www.getfpv.com/holybro-pixhawk-6c-pm02-v3-m9n-gps-plastic-case.html)
- [Holybro store, SiK Telemetry Radio V3](https://holybro.com/products/sik-telemetry-radio-v3)
- [SparkFun, SiK Telemetry Radio V3](https://www.sparkfun.com/sik-telemetry-radio-v3-915mhz-100mw.html)
- [RaceDayQuads, RadioMaster Pocket](https://www.racedayquads.com/products/radiomaster-pocket-edgetx-rc-transmitter-choose-version)
- [Rotor Riot, Pocket radio controller ELRS](https://rotorriot.com/products/pocket-radio-controller-elrs)
- [AMain Hobbies, RadioMaster RP3 V2](https://amainhobbies.com/radiomaster-rp3-v2-expresslrs-elrs-2.4ghz-receiver-rm-hp0157.rx-rp3-v2/p1587085)
- [RaceDayQuads, RDQ Series 4S 5500 mAh XT60](https://www.racedayquads.com/products/rdq-series-14-8v-4s-5500mah-14-8v-70c-lipo-xt60)
- [RaceDayQuads, ToolkitRC M6AC](https://www.racedayquads.com/products/toolkitrc-m6ac-300w-15a-1-6s-ac-charger-xt60)
- [Pololu D36V28F5](https://www.pololu.com/product/3782)
- [DSLRPros, db120](https://www.dslrpros.com/products/dronebeacon-db120-remoteid-broadcast-module-with-battery)
- [Dronefly, db120](https://www.dronefly.com/products/dronebeacon-db120-remoteid-broadcast-module-with-battery)
- [BlueMark, where to buy](https://bluemark.io/where-to-buy/)
