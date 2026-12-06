# payload_logger

The software half of the payload pod. It runs on the Raspberry Pi 4, listens to the Pixhawk 6C over wire W3, takes a photo with the Camera Module 3 every set distance, and writes one CSV row per photo.

Later modules reuse it. Module 4 runs it against the simulator (SITL), Module 6 processes its CSV, and Module 7 rebuilds it on F Prime. **The CSV columns below are the contract between those modules. Do not rename or reorder them without changing all three.**

## Run it on a laptop, no hardware

```
cd module-2-sensing-payloads/code/payload_logger
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
python -m pytest
python -m payload_logger --source synthetic --camera fake --trigger-distance 10 --out /tmp/demo
python tools/check_log.py /tmp/demo/photos.csv --photos /tmp/demo
```

`--source synthetic` makes up a straight 200 m survey line at 60 m and 5 m/s. `--source replay --replay-file data/walk_100m.jsonl` plays a recorded stream (the one in the repo is synthetic, made by `tools/make_recording.py`, and stands in for a walk until you record your own with `tools/link_check.py --record`). `--camera fake` writes a one pixel JPEG for each photo.

Expected test result: 36 passed, 4 skipped. The 4 skipped tests are your exercises.

## What you have to finish

`payload_logger/config.py` has the mission-specific parts, marked `TODO(learner)`:

| Item | Lesson | Done looks like |
| --- | --- | --- |
| `max_exposure_us()` | Lesson 2 | Longest exposure with under one pixel of motion blur at 5 m/s and 60 m |
| `EXPOSURE_US`, `ANALOGUE_GAIN`, `LENS_POSITION` | Build Session A | The values you locked on the bench, with exposure at or under the limit |
| `trigger_distance_m()` | Lesson 4 | MR-5 forward overlap (75%) at 60 m in the worst case, with your arithmetic in a comment |

Check them with:

```
LEARNER=1 python -m pytest tests/test_learner_exercises.py -v
```

Until they are done, the logger refuses to start unless you pass the values on the command line. That is deliberate.

## CSV columns

File name: `photos.csv`, in the same folder as the photos. UTF-8, comma separated, one header row, one row per photo, rows in the order the photos were taken. Each row is forced to the SD card before the next photo. Empty cell means "not known".

| # | Column | Type | Unit | Meaning |
| --- | --- | --- | --- | --- |
| 1 | `seq` | integer | none | Photo number in this run, starting at 1 |
| 2 | `time_utc` | text | UTC | ISO 8601 with milliseconds and a `Z`, for example `2027-03-06T14:00:02.300Z`. The time of the position message that triggered the photo. From GPS time unless `time_source` says `pi` |
| 3 | `lat` | decimal, 7 places | degrees | Latitude, WGS84, north positive. From MAVLink `GLOBAL_POSITION_INT.lat` |
| 4 | `lon` | decimal, 7 places | degrees | Longitude, WGS84, east positive. From `GLOBAL_POSITION_INT.lon` |
| 5 | `alt_m` | decimal, 2 places | meters | Height above the takeoff point. From `GLOBAL_POSITION_INT.relative_alt`. This is the height MR-3 and MR-6 mean |
| 6 | `alt_msl_m` | decimal, 2 places | meters | Height above mean sea level. From `GLOBAL_POSITION_INT.alt` |
| 7 | `heading_deg` | decimal, 1 place | degrees | Direction the nose points, 0 is north, clockwise. From `GLOBAL_POSITION_INT.hdg`. Empty if the autopilot does not know |
| 8 | `groundspeed_m_s` | decimal, 2 places | m/s | Speed over the ground, from `vx` and `vy` |
| 9 | `fix_type` | integer | none | GPS fix from `GPS_RAW_INT.fix_type`. 3 is a 3D fix. The logger takes no photo below 3 |
| 10 | `satellites` | integer | count | `GPS_RAW_INT.satellites_visible` |
| 11 | `hdop` | decimal, 2 places | none | Horizontal dilution of precision from `GPS_RAW_INT.eph` divided by 100. Lower is better |
| 12 | `dist_from_prev_m` | decimal, 2 places | meters | Ground distance from the previous photo. Empty on the first row |
| 13 | `pos_age_s` | decimal, 3 places | seconds | How old the position message was when the camera was told to take the photo |
| 14 | `clock_offset_s` | decimal, 3 places | seconds | GPS time minus the Pi clock at that moment. Positive means the Pi clock is behind. Empty if no GPS time |
| 15 | `time_source` | text | none | `gps` or `pi`: which clock `time_utc` came from |
| 16 | `exposure_us` | integer | microseconds | Exposure time the camera reported for this photo |
| 17 | `analogue_gain` | decimal, 2 places | none | Sensor gain the camera reported |
| 18 | `lens_position` | decimal, 2 places | dioptres | Focus setting the camera reported. 0 is infinity, 0.5 is 2 m |
| 19 | `filename` | text | none | Photo file name with no folder, for example `IMG_00012.jpg` |
| 20 | `burst_event` | text | none | Empty for a normal survey photo. For a burst photo, the event number from the request (see "Bursts" below) |

Columns 2, 3, 4, 5 and 19 (`time_utc`, `lat`, `lon`, `alt_m`, `filename`) are the ones Module 6 requires. Module 6 and Module 7 read columns by name, so a new column goes at the end of the list.

## Bursts

A burst is a few extra photos taken without moving. The Module 4 detector asks for one when it has paused the aircraft over a candidate.

To ask for a burst, write a file named `burst_request.json` into the folder that holds `photos.csv`:

```
{"count": 5, "event_id": 3}
```

The logger then takes `count` photos at the current position, 0.5 seconds apart (`--burst-interval`), and writes a row for each with `burst_event` set to the event number. It deletes the file when the last burst photo is logged. That is how the asker knows the burst is done. The distance trigger is paused while a burst runs. A burst is capped at 20 photos. A file that cannot be read is deleted and ignored.

Try it on the laptop: start the logger with `--source synthetic --camera fake`, and create the file by hand while it runs.

Two things the stamp is not:

- It is the position of the **aircraft**, not of the middle of the picture on the ground. If the aircraft is tilted 5 degrees at 60 m, the middle of the picture is about 5 m away from the point under the aircraft. The stitching software in Module 6 works that out from the pictures themselves.
- It is the position when the photo was **asked for**. The exposure happens a little later. At 5 m/s each 0.1 s of delay is 0.5 m.

## Files

| File | What it does |
| --- | --- |
| `payload_logger/sources.py` | MAVLink reader (`MavlinkSource`), recording player (`ReplaySource`), made-up line (`SyntheticSource`). Only this file imports pymavlink |
| `payload_logger/trigger.py` | Distance trigger |
| `payload_logger/camera.py` | Camera interface, `FakeCamera`, and `PiCamera` (picamera2, focus and exposure locked) |
| `payload_logger/csvlog.py` | CSV writer and the column list |
| `payload_logger/timesync.py` | GPS time from `SYSTEM_TIME`, without changing the Pi clock |
| `payload_logger/app.py` | Main loop and command line |
| `payload_logger/config.py` | Mission numbers and your TODOs |
| `tools/check_log.py` | Checks a finished log against MR-5 and MR-6 |
| `tools/link_check.py` | Bench check of W3, and recorder |
| `tools/make_recording.py` | Makes a synthetic recording |
| `tools/plant_fault.py` | Plants software faults for Build Session B |
| `deploy/` | systemd unit and settings file |

## How it decides to take a photo

1. Wait for a heartbeat from the autopilot, then ask it for `GLOBAL_POSITION_INT` at 10 Hz, `GPS_RAW_INT` at 2 Hz and `SYSTEM_TIME` at 1 Hz with `MAV_CMD_SET_MESSAGE_INTERVAL`.
2. Take no photo until there is a 3D fix and GPS time.
3. Take the first photo, then one each time the aircraft is at least the trigger distance from the last photo. `--min-height` holds photos until the aircraft is at survey height.
4. Stop if the card has less than 500 MB free, or the camera fails three times in a row.

Exit codes: 0 finished, 2 a setting is missing, 3 no position data, 4 camera failed, 5 card nearly full. The reason is always the last line in the log.

## On the Pi

One-time setup (Lesson 4 walks through it):

```
sudo apt install python3-picamera2
python3 -m venv --system-site-packages ~/payload-venv
~/payload-venv/bin/pip install pymavlink
```

`--system-site-packages` lets the virtual environment see picamera2, which Raspberry Pi recommends installing with apt and not with pip.

Bench commands:

```
~/payload-venv/bin/python tools/link_check.py                      # is W3 working in both directions?
~/payload-venv/bin/python -m payload_logger --out ~/bench-test      # run in the foreground, Ctrl-C to stop
~/payload-venv/bin/python tools/check_log.py ~/bench-test/photos.csv --photos ~/bench-test
```

Install as a service so it starts when the Pi gets power: follow the comment at the top of `deploy/payload-logger.service`. Settings live in `/etc/payload-logger/payload-logger.env`. Read the log with `journalctl -u payload-logger`.

## check_log.py

```
python tools/check_log.py RUN/photos.csv --photos RUN --line LAT1,LON1,LAT2,LON2
```

| Check | Requirement | How |
| --- | --- | --- |
| Forward overlap | MR-5, 75% along the line | Distance between neighboring photos against the along-track footprint at 60 m (or `--logged-height` for a real flight) |
| Stamp complete | MR-6 | Time, latitude, longitude, height and file name on every row, 3D fix, HDOP 2.0 or better, GPS time, times in order, photo files present |
| Stamp lag | MR-6 | `pos_age_s` times speed, 1 m or less |
| Position error | MR-6, 5 m | Only against a reference you measured: `--line` (ends of a straight line you walked) or `--point`. Otherwise reported as NOT CHECKED |
| Exposure | Lesson 2 | Longest `exposure_us` against the one pixel blur limit |

Side overlap (65% between lines) is set by the flight plan and is checked in Module 6.

## Not tested here

`PiCamera` and the serial port need the real hardware. Their checks are in Lesson 2, Lesson 4 and the build sessions, as measurements and photos you record.
