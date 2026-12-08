# Module 2, Lesson 4: Logging position-stamped data on an onboard computer

**Goal:** get the Pi and the autopilot talking over W3, set the photo trigger distance from the overlap requirement, and run the payload logger as a service that starts by itself.

**Serves:** MR-5 (75% overlap along the line), MR-6 (every photo logged with latitude, longitude, height and time, 5 m or less of error).

**You need:**

- The aircraft, props off, payload plate fitted, camera settings locked in `config.py` (Build Session A), charged battery
- Autopilot parameters from Lesson 1 (`SERIAL2_PROTOCOL` 2, `SERIAL2_BAUD` 921)
- Laptop, SSH to the Pi, this repository cloned on the Pi at `~/survey-drone-course`
- Multimeter, your W3 drawing from Module 1
- A spot where the GPS gets a fix (outdoors, or a bench by an open window)
- `code/payload_logger/`

> **Safety check.** Do the power check in [SAFETY.md](../SAFETY.md) before connecting a battery. Props off.

## 1. On the job (3 min)

An integration engineer gets a payload from one team and an autopilot from another. Each works alone. Together they produce a log full of photos stamped 1 January 1970, because the payload computer had no clock battery and nobody had written down which box owns the time. Most payload failures are like this: both sides are fine and the agreement between them is missing.

## 2. Concept (12 min)

The Pi is a **companion computer**: a second computer on the aircraft that does the mission work the autopilot has no room for. It needs three things from the autopilot: position, a GPS quality report, and the time.

![Logger data flow](diagrams/l4-concept-logger-dataflow.svg)

**The wire.** W3 is a serial link, also called a UART: one wire for each direction plus ground. Each side's transmit pin (TX) goes to the other side's receive pin (RX), so the two data wires cross. Both ends must use the same speed, the **baud rate**, in bits per second. A mismatch produces garbage, not an error message.

**The messages.** The link carries MAVLink. The autopilot always sends a `HEARTBEAT` once a second. Anything else you ask for. The logger asks for `GLOBAL_POSITION_INT` (the fused position, 10 times a second), `GPS_RAW_INT` (fix type, satellites, HDOP) and `SYSTEM_TIME` (GPS time). The asking is useful in itself: if positions arrive, the autopilot heard the Pi, so both wires work.

**The trigger.** Photos are taken by distance, not by time. Every photo must overlap the next by 75% (MR-5), whatever the wind does to ground speed. The logger remembers where the last photo was taken and fires when the aircraft is one **trigger distance** away. The trigger can only fire when a position message arrives, so the real spacing is always a little longer than the setting.

**The stamp.** The row written for a photo holds the position from the message that fired the trigger. Two things separate that from the truth: GPS error, which you measured in Lesson 1, and delay. At 5 m/s, each tenth of a second between the position and the exposure is half a meter.

**The time.** The Pi 4 has no clock battery. Away from a network it wakes up believing it is whenever it last shut down. So the logger takes time from the GPS, through `SYSTEM_TIME`, and never from the Pi clock. Until the GPS knows the time, the logger takes no photos.

**The service.** On the aircraft nobody types a command. **systemd**, the program that starts everything on the Pi, starts the logger at power-up and restarts it if it stops. Power also disappears without warning when the battery is unplugged, so each CSV row is forced onto the SD card before the next photo.

**Picture it.** Think of setting fence posts by pacing along a field edge. You put in a post each time your count reaches a set distance from the last post, however fast you walk, so the posts stay evenly spaced when you hurry. Each footfall is one position message (10 a second), each post is a photo, and the set distance is the trigger distance. You can only stop on a footfall, never mid-stride, so each gap comes out a little longer than the setting, never shorter. Where the picture breaks: a walker stands still to set the post, while the aircraft keeps moving between the position message and the exposure, half a meter for each tenth of a second at 5 m/s, and its stride over the ground changes with the wind.

## 3. Bench demo (20 min)

### Stage 1: W3 and the Pi's serial port (12 min)

![W3 wiring](diagrams/l4-bench-w3-wiring.svg)

1. **Battery off.** Find pin 1 of TELEM2 first. Holybro's ports page says pin 1 is the 5 V pin, at the right-hand end of the connector in its pin order picture, and that it is the red wire on Holybro's own cables. Plug one of the 6 pin cables that came with the Pixhawk into TELEM2 once, see which end the red wire is on, mark that end "1" on your drawing, and unplug it. Then, with the meter on continuity, check W3 against the diagram and your Module 1 drawing, end to end, all three wires. Then check that TELEM2 pin 2 does **not** connect to Pi pin 8. That catches a swap.
2. Plug W3 into TELEM2 and P-PI onto Pi header pins 4 to 14 (outer row). Check the plug position twice against the drawing.
3. Power check, then battery on. SSH into the Pi.
4. Turn the serial port on and the serial login off:

```
sudo raspi-config
```

   Choose `3 Interface Options`, then `I6 Serial Port`. Answer **No** to "Would you like a login shell to be accessible over serial?" and **Yes** to "Would you like the serial port hardware to be enabled?". Finish and reboot.

   Why both: out of the box the Pi offers a text login on these pins. It would talk over MAVLink.
5. After the reboot:

```
ls -l /dev/serial0
```

   `/dev/serial0` is the name Raspberry Pi OS gives the UART on GPIO 14 and 15 on every model. On a Pi 4 it points to `ttyS0`, the "mini UART".
6. Install the software and run the link check:

```
sudo apt install -y python3-picamera2
python3 -m venv --system-site-packages ~/payload-venv
~/payload-venv/bin/pip install pymavlink
cd ~/survey-drone-course/module-2-sensing-payloads/code/payload_logger
~/payload-venv/bin/python tools/link_check.py
```

You want both lines: `PASS  Pi hears the autopilot` and `PASS  autopilot hears the Pi`, then one status line a second.

If the first PASS never comes, the message tells you what to check, in order. If the link works but drops messages, the cause may be the mini UART: Raspberry Pi's documentation says it is more prone to losing characters at higher baud rates. Set `SERIAL2_BAUD` to 115 on the autopilot and pass `--baud 115200` here. Ten positions a second is well under a thousand bytes a second, far inside what 115200 baud carries.

### Stage 2: two clocks (8 min)

![Pi clock against GPS time](diagrams/l4-bench-time-sync.svg)

1. Look at the last number on each status line of `link_check.py`: GPS time minus Pi clock. With Wi-Fi up, the Pi has set its clock from the network and the difference is small.
2. Now make the Pi clock wrong, the way it would be in the field:

```
sudo timedatectl set-ntp false
sudo date -u -s "2021-06-01 12:00:00"
~/payload-venv/bin/python tools/link_check.py --seconds 10
```

3. **Predict before you run it:** roughly what will the difference be, and will its sign be positive or negative?
4. Put the clock back:

```
sudo timedatectl set-ntp true
```

The logger writes this difference into every row as `clock_offset_s`. It is your evidence, after the flight, of which clock the stamps came from.

## 4. Build task (35 min)

### Step 1: the trigger distance (15 min)

![Footprints and trigger distance](diagrams/l4-build-trigger-spacing.svg)

On paper, in `build-record/mission/camera-sheet.md` under your Lesson 2 lines:

| Line | Work out |
| --- | --- |
| 8 | Footprint along the flight line at 60 m (the short side of the image, from line 2) |
| 9 | Spacing between photo centers for exactly 75% overlap |
| 10 | How far the aircraft flies between two position messages at 5 m/s and 10 messages a second |
| 11 | The trigger distance to set, so that the worst case spacing still gives 75% |
| 12 | Seconds between photos at 5 m/s. Is it longer than the capture time you measured in Build Session A? |
| 13 | Photos in one 300 m survey line, and in a 3 hectare flight with lines 28 m apart (about 1,050 m of line) |

Then finish `trigger_distance_m()` in `payload_logger/config.py`, with the arithmetic in a comment. Test it on the laptop or the Pi:

```
LEARNER=1 ~/payload-venv/bin/python -m pytest tests/test_learner_exercises.py -v
```

All four learner tests should pass now. One of them fails if you used line 9 without line 10. That is the point of it.

### Step 2: run it by hand (8 min)

```
~/payload-venv/bin/python -m payload_logger --out ~/bench-run
```

With a fix and GPS time, it takes photo 1 at once. Pick the aircraft up and walk it 25 m in a straight line and back. Stop it with Ctrl-C. Look at `~/bench-run/photos.csv`. The column list is in the [code README](code/payload_logger/README.md).

### Step 3: install the service (12 min)

1. Follow the comment at the top of `deploy/payload-logger.service`. If your user name on the Pi is not `pi`, change it in the unit file and in `PAYLOAD_OUT` in the settings file.
2. Check it:

```
systemctl status payload-logger
journalctl -u payload-logger -n 20
```

3. **The unattended test.** Shut the Pi down cleanly (`sudo shutdown now`), wait for its green light to stop, disconnect the battery. Close the laptop. Reconnect the battery and touch nothing for 3 minutes. Then walk the aircraft 25 m out and back.
4. SSH in and list `~/survey-data`. There should be a new `run_NNN` folder with a `photos.csv` and photos.

### Definition of done

- `link_check.py` prints **both PASS lines**.
- All four learner tests pass, and `config.py` shows your arithmetic for the trigger distance.
- After a power cycle with no keyboard touched, a new `run_NNN` folder holds a CSV with **at least 4 rows**, every row with `time_source` of `gps` and `fix_type` of 3 or more.
- `time_utc` on the first row agrees with a phone clock (converted to UTC) to within a minute. The Pi clock was not used, and this proves it only roughly. Build Session B checks it properly.

## 5. Predict and explain (10 min)

Before running this on the laptop, write down:

1. How many photos the logger will take on the built-in 200 m straight line at 5 m/s with your trigger distance.
2. The lowest forward overlap `check_log.py` will report, to one decimal place.
3. What changes in both answers if position messages came 5 times a second.

```
python -m payload_logger --source synthetic --camera fake --out /tmp/predict
python tools/check_log.py /tmp/predict/photos.csv --photos /tmp/predict
```

Then explain the path of one photo's stamp aloud, from satellite to CSV row, naming every place it can pick up error. Use the tutor prompt in [tutor/lesson-4.md](tutor/lesson-4.md).

## 6. Industry note (5 min)

When two teams build two boxes, the agreement between them is written in an **interface control document** (ICD): connector and pins, voltages, baud rate, every message, its units and its rate, and who owns shared things such as time. NASA's Systems Engineering Handbook treats this as a process of its own, interface management. The ICD is signed by both sides and changed only with both signatures. On most aircraft one side, usually GPS, is named as the single source of time and everything else follows it.

One way it could be better: an ICD is a document, and documents drift from the code. Yours is partly executable. The CSV column list lives in `csvlog.py`, a test fails if a required column goes missing, and the pin assignments are on a drawing you check with a meter. Module 6 and Module 7 both read that CSV. If you change a column, the tests should fail before a teammate finds out in the field.

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): the trigger distance you chose and why, and what the unattended test did. One photo: plug P-PI on the Pi header, close enough to count pins.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [ArduPilot: Communicating with Raspberry Pi via MAVLink](https://ardupilot.org/dev/docs/raspberry-pi-via-mavlink.html) (TELEM2 to the Pi's ground, TX and RX pins. `SERIAL2_PROTOCOL` 2, `SERIAL2_BAUD` 921. `/dev/serial0`. Not powering the Pi from the TELEM port)
- [ArduPilot: Requesting data from the autopilot](https://ardupilot.org/dev/docs/mavlink-requesting-data.html) (`MAV_CMD_SET_MESSAGE_INTERVAL`, command 511, interval in microseconds. Stream rate parameters renamed from `SRn_` to `MAVn_` in ArduPilot 4.7)
- [ArduPilot Copter 4.7.3: complete parameter list](https://ardupilot.org/copter/docs/parameters-Copter-stable-V4.7.3.html) (`SERIAL2_PROTOCOL`, `SERIAL2_BAUD`)
- [Raspberry Pi: Configuration, serial port and UARTs](https://www.raspberrypi.com/documentation/computers/configuration.html) (`raspi-config` Interface Options, I6 Serial Port. Primary UART on GPIO 14, pin 8, and GPIO 15, pin 10. Mini UART on the Pi 4. `/dev/serial0`. 3.3 V only)
- [Raspberry Pi: GPIO and the 40 pin header](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html) (pin functions, 5 V power pins, 3.3 V logic warning, power supply requirements)
- [Raspberry Pi: Using Python, virtual environments](https://www.raspberrypi.com/documentation/computers/os.html) (`venv`, `--system-site-packages`)
- [Holybro: Pixhawk 6C ports](https://docs.holybro.com/autopilot/pixhawk-6c/pixhawk-6c-ports) (TELEM2 pinout)
- [MAVLink common messages](https://mavlink.io/en/messages/common.html) (`HEARTBEAT`, `GLOBAL_POSITION_INT`, `GPS_RAW_INT`, `SYSTEM_TIME`)
- [NASA Systems Engineering Handbook](https://www.nasa.gov/reference/systems-engineering-handbook/) (interface management)

The TELEM2 pinout in the diagram was checked against Holybro's ports page on 2026-12-06: pin 1 VCC 5 V, pin 2 TX (out), pin 3 RX (in), pin 4 CTS (in), pin 5 RTS (out), pin 6 GND, 3.3 V signals. The ArduPilot and MAVLink facts were checked on ardupilot.org and mavlink.io the same day. Raspberry Pi's website could not be opened, so its facts were checked in the documentation source that the site is built from. What is still open is listed in [TO-VERIFY.md](TO-VERIFY.md).
