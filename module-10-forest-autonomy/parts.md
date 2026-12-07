# Module 10: parts to buy

Everything else comes from earlier modules. Prices were looked up on 2026-12-07. **No seller page could be opened from the course build environment**, so every price below is an estimate. Read the price on the seller's page before you order.

| Item | Why | Quantity | Price | Where | Price checked today? |
| --- | --- | --- | --- | --- | --- |
| Benewake TFmini Plus lidar rangefinder, UART version, with its 4 wire cable | The forward obstacle sensor for Lessons 1 and 3. ArduPilot supports it as rangefinder type 20 | 1 | $52.00 | RobotShop or Mouser | Estimate. A search summary showed $52.00 at RobotShop and $49.90 at Mouser with a note that a US import tariff may be added. Neither page could be opened |
| Rigid foam insulation board, about 1.2 m x 2.4 m (4 ft x 8 ft), 25 mm (1 inch) thick | The soft obstacle for the cart approach and the stop test | 1 | $14.00 | A hardware store | Estimate, not looked up. A large flattened cardboard box of the same size, free, does the same job |
| Garden canes (bamboo or fiberglass), about 1.8 m | Hold the panel upright from its far side | 4 | $6.00 | A hardware or garden store | Estimate, not looked up |
| **Total** |  |  | **$72.00** |  | All estimates |

## Use what you own

- **Wire W10** is made from what Module 1 left over: one pre-crimped JST-GH 6 position lead (28 AWG), solder or two lever connectors, and heat shrink. On the bench you do not need it at all: test lead T1 from Module 1 breaks the GPS2 port out to screw terminals.
- **A mount** for the sensor: a 3D printed clip for the 10 mm rail, or double sided foam tape and two zip ties on the front of the top plate.
- **A cart**: any wagon, trolley or wheeled bin that carries the aircraft level.

## Check before you buy

1. **Buy the UART version of the TFmini Plus.** The lessons use the serial connection. An I2C version exists and needs different settings.
2. **Read the supply voltage and the wire colors on the datasheet in the box** before you connect anything. The values the lessons use (5 V, red, black, white, green) were read on 2026-12-07 in the PX4 project's documentation, not on Benewake's own page, which could not be opened. That page also says the sensor has no protection against over-voltage or reversed power. Lesson 1 has you check with the meter first.
3. **A cheaper sensor exists.** ArduPilot's rangefinder page lists the Benewake TF-Luna (0.2 m to 8 m, 5 g, 3.7 V to 5.2 V), and it usually costs less. The lessons are written for the TFmini Plus because its connector pinout could be read at a source and the TF-Luna's could not. If you buy a TF-Luna, ArduPilot's page gives `RNGFND1_TYPE` 27 for it, and you take the pinout from its own datasheet.

## Sources

- [ArduPilot: Benewake TFmini and TFmini Plus lidar](https://ardupilot.org/copter/docs/common-benewake-tfmini-lidar.html)
- [ArduPilot: Benewake TF02, TF03, TF-Luna and others](https://ardupilot.org/copter/docs/common-benewake-tf02-lidar.html)
- [PX4 documentation: Benewake TFmini LiDAR](https://github.com/PX4/PX4-Autopilot/blob/main/docs/en/sensor/tfmini.md) (specifications and pinout)
- [RobotShop: Benewake TFmini Plus](https://www.robotshop.com/products/benewake-tfmini-plus-micro-lidar-module-uart-i2c-12-m) (price, read as a search summary only)
- [Mouser: Benewake](https://www.mouser.com/c/?m=Benewake) (price, read as a search summary only)
