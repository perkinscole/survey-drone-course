# Module 2, Build Session B: payload fault hunt and walk test

**This is the module's fault hunt.** You put real faults into your own payload, find each one by measurement and logs, then prove the repaired payload with a walk along a measured line.

**Goal:** know what each common payload fault looks like from the outside, and finish with a real position-stamped photo set that passes MR-5 and MR-6.

**Serves:** MR-5 (75% forward overlap), MR-6 (position stamp, 5 m or less of error).

**You need:**

- The aircraft, props off, payload plate fitted, logger service installed (Lesson 4), charged battery
- Multimeter, smoke stopper, a pin or fine tweezers, masking tape, a coin
- A weak USB charger (an old phone charger, 1 A or less) and a long thin USB-C cable
- Laptop with SSH to the Pi
- A straight 100 m line you may walk, with two end points you can find on a published map, and a 30 m tape or measuring wheel
- Four small cards or slips of paper
- `code/payload_logger/tools/plant_fault.py`, `link_check.py`, `check_log.py`

> **Safety check.** Do the power check in [SAFETY.md](../SAFETY.md) before connecting a battery. Props off.

**Rules for planting faults.** Battery disconnected whenever you touch a connector. Use the smoke stopper for the first power-up after every hardware change. Plant only the faults on this page. Each was chosen because it cannot damage a part. Do not invent others: a plug shifted one pin along the Pi header, for example, puts 5 V on a ground pin.

## 1. On the job (3 min)

On survey morning the payload does not log. The launch permission is for today only and the light is going. The technician who has seen this fault before, on purpose, on a quiet day, reads one log line and reseats one connector. The technician who has not starts swapping parts. Fault hunts are how the first kind of technician is made.

## 2. Build task (70 min)

![Fault map](diagrams/bsb-fault-map.svg)

Keep a table in `build-record/test-cards/payload-fault-hunt.md`:

| Fault | Predicted symptom | First evidence (exact log line or reading) | Measurement that pinned it | Minutes to find |
| --- | --- | --- | --- | --- |

### Part 1: four hardware faults (28 min)

You work alone, so you will know which hardware fault is in. The value here is the **signature**: you commit to what each fault will look like, then see how right you were.

Write H1 to H4 on the four cards. Shuffle them face down and work through them in that order. For each: plant, predict in writing, look, record, restore, and confirm the payload is healthy (`link_check.py` gives both PASS lines and `rpicam-hello --list-cameras` lists the camera) before the next card.

Stop the service while you use the serial port by hand: `sudo systemctl stop payload-logger`. Start it again when a step needs it.

**H1. A contact backed out of plug P-PI.**
Flip the coin. Heads is the green wire (position 3, Pi pin 8), tails is the yellow wire (position 4, Pi pin 10). With a pin, lift the plastic latch on that position and pull the contact back 5 mm so it looks seated but does not reach the header pin. This is one of the most common real harness faults.
Predict: which of the two PASS lines of `link_check.py` fails?
Look: run `link_check.py`. Read the message. Then battery off, and find the open wire with the meter on continuity, TELEM2 plug to Pi header pin.

**H2. TX and RX swapped at P-PI.**
Release the green and yellow contacts and put each in the other's position. **Do not power the aircraft with this fault in.** Two outputs would be wired to each other.
Predict: what would `link_check.py` have said? Which pin of TELEM2 now reaches Pi pin 8?
Look: battery stays off. Find it with the meter and the W3 drawing alone. This is why Lesson 4 started with a continuity check before power.

**H3. A weak supply.**
Battery disconnected. Unplug P-PI from the Pi. Power the Pi from the weak charger through the long cable into its USB-C socket. (W3 is unplugged too, so the logger will not run. This card is about power only.)
Predict: the voltage between pin 2 and pin 9 idle and while capturing, and the answer from `vcgencmd get_throttled`.
Look: measure both. Run the capture loop from Build Session A, Step 2. Then `vcgencmd get_throttled` and `dmesg | grep -i volt`.
If your "weak" supply holds up, write the numbers down anyway: now you know your margin. Restore: unplug USB-C **first**, then refit P-PI. Never both at once.

**H4. Camera ribbon not seated.**
Battery disconnected. At the camera end of W4, open the flap, slide the ribbon out completely, close the flap, and lay the ribbon so it looks plugged in. (A ribbon pushed in halfway or crooked can bridge neighboring contacts, so plant it fully out.)
Predict: what will `systemctl status payload-logger` show, and what will the last log line say?
Look: power up, wait a minute, then `systemctl status payload-logger`, `journalctl -u payload-logger -n 20`, `rpicam-hello --list-cameras`.

If someone else is at home, an optional harder version: hand them the cards and this page, leave the room, and let them plant one.

### Part 2: two blind software faults (17 min)

Now the script is your second person. It picks two faults at random from six, applies them, and seals the answer.

```
cd ~/survey-drone-course/module-2-sensing-payloads/code/payload_logger
sudo ~/payload-venv/bin/python tools/plant_fault.py plant --count 2
sudo systemctl restart payload-logger
```

Find both. A method that works:

1. Is the service alive? `systemctl status payload-logger`. Read the last lines: `journalctl -u payload-logger -n 30`.
2. If it is alive, do not trust it yet. Carry the aircraft 30 m outdoors and back.
3. Run `tools/check_log.py` on the newest `run_NNN` folder. Read every FAIL line.
4. Compare `/etc/payload-logger/payload-logger.env` with the copy in `deploy/` and with your `config.py`.
5. Check the card: `df -h ~/survey-data`.

Three of the six faults stop the logger and say so in the log. The other three leave it running happily and producing a log that fails a requirement. Write both findings in the table **before** you reveal.

```
sudo ~/payload-venv/bin/python tools/plant_fault.py reveal
sudo ~/payload-venv/bin/python tools/plant_fault.py restore
sudo systemctl restart payload-logger
```

Always run `restore`, even if you found and fixed both by hand.

### Part 3: the walk test (25 min)

![Walk test](diagrams/bsb-walk-test.svg)

1. Choose a straight 100 m line whose two ends, A and B, are features you can find on a published map or aerial photo viewer that shows coordinates: a painted corner, a drain cover, the corner of a paved pad. Your town or state map viewer or OpenStreetMap will do. Write down the latitude and longitude of A and B to six decimal places. The map itself may be a meter or two off. That is still an independent reference, which your own GPS is not.
2. Measure A to B with the tape or wheel. Write the length down.
3. **Predict:** how many photos the log will hold, and the largest `dist_from_prev_m`.
4. At A: battery on, props off, wait 3 minutes. Confirm over SSH that the service has taken photo 1, then close the laptop.
5. Carry the aircraft level, camera down, at a steady walk along the line to B. Stand still at B for 10 seconds.
6. Shut the Pi down cleanly, then disconnect the battery.
7. Copy the newest `run_NNN` folder to the laptop and run:

```
python tools/check_log.py RUN/photos.csv --photos RUN --line LAT_A,LON_A,LAT_B,LON_B
```

The overlap check judges the spacing as if you had flown at 60 m. Your walking height does not matter. The trigger distance is what is under test.

8. Save the run folder and the script's output in `build-record/test-cards/walk-test-1/`.

### Definition of done

- The fault table has **six rows**: four hardware, two software, each with the exact first evidence and the measurement that pinned it.
- After `restore`, `link_check.py` prints both PASS lines and `vcgencmd get_throttled` returns `0x0`.
- `check_log.py` on the walk test prints `RESULT: PASS` with **no NOT CHECKED lines**: MR-5 forward overlap 75% or more, MR-6 stamp complete, and every logged position within **5 m** of your measured line.
- The number of photos is within one of your prediction.

## 3. Predict and explain (10 min)

Compare your six predicted symptoms with what happened. For any you got wrong, write one sentence on what your picture of the system was missing.

Then explain aloud, to the tutor, how you would find a seventh fault you have never seen: where you would look first and why. Use [tutor/lesson-4.md](tutor/lesson-4.md), and tell the tutor you are reporting Build Session B.

## 4. Industry note (5 min)

Planting faults on purpose is standard practice. It goes by **fault insertion** or **fault injection** testing, and it checks that the built-in checks and messages really fire. Faults found in service go into a closed-loop record, often called FRACAS (failure reporting, analysis and corrective action system): what was seen, what the cause was, what was changed, and proof the change worked. NASA's Systems Engineering Handbook describes the same loop under verification and problem reporting.

One way it could be better: fault reports usually record the cause and the fix, but not the **first thing the technician saw**. That first symptom is what the next person will have in front of them. Your table has a column for it. A troubleshooting guide built from first symptoms, with the exact log line, is worth more than one sorted by cause.

## 5. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): the fault that took longest and why, and the walk test result. One photo: you at point A with the aircraft, the line behind you.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [ArduPilot: Requesting data from the autopilot](https://ardupilot.org/dev/docs/mavlink-requesting-data.html) (on Copter nothing but the heartbeat is streamed until a rate is set or requested, which is why an open Pi TX wire shows as "heartbeat but no positions")
- [ArduPilot: Communicating with Raspberry Pi via MAVLink](https://ardupilot.org/dev/docs/raspberry-pi-via-mavlink.html)
- [Raspberry Pi: power supply warnings](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html) (low-voltage detection, kernel log entry, back-powering)
- [Raspberry Pi: Camera Module software and installation](https://www.raspberrypi.com/documentation/accessories/camera-software.html) (shut down and disconnect power before touching the ribbon)
- [Raspberry Pi: Configuration, serial port and UARTs](https://www.raspberrypi.com/documentation/computers/configuration.html)
- [NASA Systems Engineering Handbook](https://www.nasa.gov/reference/systems-engineering-handbook/)

The facts in this session were checked at their sources on 2026-12-06. What was confirmed and the few items still open are in [TO-VERIFY.md](TO-VERIFY.md).
