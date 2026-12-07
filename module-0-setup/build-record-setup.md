# Build record setup

**Time: 7 minutes in the setup session.**

An aircraft shop can show, for any wire or fastener, who fitted it, to which drawing, and who checked it. That set of papers is the build record. Yours lives in [`build-record/`](../build-record/README.md) at the top of the course folder. Later modules write to it by path, so the names below must not change.

The skeleton is already in the repository. In this session you check it, learn what each part is for, and make the first three entries.

## The structure

```
build-record/
  README.md          what the record is and the naming rule
  drawings/          schematics, wire list, harness and pod drawings
  parts/             what is on the aircraft, with serial numbers. Battery records
  inspections/       sign-offs: what was checked, the limit, the reading, pass or fail
  test-cards/        one card per test, written before the test
  photos/            photos named in each module's PHOTOS-NEEDED.md
  mission/           requirements worksheet, site choice, contacts, site permission, airspace checks
  flight-log.csv     one row per powered motor run or flight
```

Each empty folder holds a file called `.gitkeep`. It is there only so that version control keeps the empty folder. Leave it.

Later modules add three more folders when they first need them: `parameters/` (Modules 2 and 4), and `verification/` and `reviews/` (Module 7).

`mission/` is in addition to the folders the course README names. MR-11 requires "written site permission in the build record", and this is where it goes.

## What each folder is for

**`drawings/`** Design rule 8: draw and record what you build. Module 1 has you draw the harness (W2, W3 and W8) before you cut wire. A drawing has a title, a date and a revision letter. When the build changes, the drawing changes first, and the old revision stays in the folder.

**`parts/`** A list of what is physically on the aircraft: part name as written in [AIRCRAFT.md](../AIRCRAFT.md), supplier, serial number if the part has one, date received, condition on arrival. Three serial numbers matter for the law and get their own lines: the Remote ID module's serial number (it goes into your FAA registration), the FAA registration number once issued, and the autopilot's. Each battery pack (A and B) has a record here with its purchase date and arrival voltage.

**`inspections/`** An inspection record says what was looked at, against what limit, what the reading was, pass or fail, the date and who looked. Today's bench checklist is the first one. Module 5 builds the full inspection set. Until then, every "Definition of done" you meet in a build task gets a short record here.

**`test-cards/`** A test card is written **before** the test. It says the purpose, the setup, the expected result and the pass limit. After the test you add the measured result and what you did about it. Writing the limit first is the point: it stops you deciding afterwards that whatever happened was fine. This is the same habit as the course's "predict, then measure" step.

**`photos/`** Each module has a PHOTOS-NEEDED.md shot list. Name photos `YYYY-MM-DD-module-N-what.jpg`. Close-ups of crimps and solder joints must be sharp enough to judge. The tutor is told never to approve a photo it cannot see clearly.

**`mission/`** The requirements worksheet, site choice table, contact notes and site permission checklist from [mission-brief.md](mission-brief.md), the written permission itself, and a note of each airspace check.

## The flight log

`flight-log.csv` gets one row every time a battery drives the motors: thrust stand runs, tied-down motor tests, hover tests and flights. Bench runs count because they use battery cycles and put wear on motors.

**What the law asks for.** Part 107 does not require a remote pilot to keep a flight logbook for the kind of flying in this course. What it does require is that you carry your certificate and identification when you fly and show them on request, and make the aircraft and any required documents available to the FAA ([14 CFR 107.7](https://www.ecfr.gov/current/title-14/section-107.7)), that you check the aircraft and the conditions before each flight ([14 CFR 107.49](https://www.ecfr.gov/current/title-14/section-107.49)), and that you report certain safety events (serious injury, loss of consciousness, or damage to other people's property above the $500 thresholds in the rule) within 10 calendar days ([14 CFR 107.9](https://www.ecfr.gov/current/title-14/section-107.9)). The log is how you show that you did the first two and how you would reconstruct the third. This paragraph was checked against the three sections on 2026-12-06. You read them yourself in Week 1 of the [FAA study plan](../faa-study/study-plan.md).

**Columns**

| Column | What to write |
| --- | --- |
| `log_id` | A running number: 001, 002 |
| `date_local` | YYYY-MM-DD |
| `session_type` | `bench_run`, `thrust_stand`, `tethered`, `hover_test`, `test_flight` or `survey_flight` |
| `module_session` | For example `M4-BuildB` |
| `test_card_ref` | File name of the test card in `test-cards/` |
| `site_name`, `site_lat`, `site_lon` | Where. For bench rows write `bench` and leave the coordinates empty |
| `site_permission_ref` | File name of the written permission in `mission/` (MR-11) |
| `airspace_class` | G, E, D, C or B at the site |
| `airspace_check_source` | The FAA-approved app used today (SAFETY.md flight check item 4) |
| `airspace_authorization_ref` | LAANC or DroneZone reference number, or `none needed` |
| `remote_pilot_in_command` | Initials of the certificated pilot responsible for the flight |
| `visual_observer` | Initials, or `none` |
| `aircraft_registration_number` | The FAA number marked on the aircraft |
| `remote_id_serial` | Serial number of the Remote ID module |
| `remote_id_broadcast_confirmed` | `yes` and how you confirmed it (the module is stand-alone with its own battery, so note that it was charged, switched on and showing its ready indication), or `no` (then no flight) |
| `takeoff_time_local`, `landing_time_local`, `flight_minutes` | Motor start to motor stop |
| `max_height_agl_m` | Highest point above ground level, from the autopilot log. Never above 120 m (MR-3) |
| `flight_modes` | For example `Stabilize, Loiter, Auto` |
| `wind_m_s`, `visibility_sm`, `cloud_base_ft_agl`, `weather_source` | Measured or from the nearest airport report. Visibility in statute miles and cloud base in feet, because that is how the rule and the reports state them |
| `takeoff_weight_kg` | Weighed with battery and payload (MR-8) |
| `battery_id` | A or B |
| `battery_cycle_number` | This pack's count of discharges, including this one |
| `pack_v_before`, `min_cell_v_before` | From the cell checker, before connecting |
| `pack_v_after`, `min_cell_v_after` | From the cell checker, within a minute of disconnecting |
| `mah_used` | From the autopilot's power module, or the mAh the charger puts back |
| `percent_remaining` | 100 x (5000 minus mah_used) / 5000 for a pack that started full. MR-7 needs 30 or more |
| `failsafes_ground_tested` | `yes` with the date last tested, or `n/a` for bench rows |
| `preflight_inspection_done` | `yes`, or `n/a` for bench rows |
| `autopilot_log_file` | Name of the autopilot's log file for this flight |
| `wildlife_observations` | What you saw and how it behaved. `none seen` is a valid entry |
| `anomalies` | Anything that did not go as predicted |
| `maintenance_actions` | What you changed or repaired afterwards |
| `reportable_event_107_9` | `no`, or `yes` with the date the report was filed |

Rules for the log:

- Fill the row on the day. A row written from memory a week later is not a record.
- Put text that contains a comma inside double quotes, or use a spreadsheet to edit the file.
- A pack whose lowest cell is more than 0.1 V below its highest after a flight gets a note in `anomalies` and a closer look before its next use. Module 1 explains cell balance. That 0.1 V figure is a working number for this course, not a standard.
- When a pack is retired, write its last row and a line in its record in `parts/`.

## First entries (do these now)

1. Open `build-record/flight-log.csv` in a spreadsheet. Check that the header row has 42 columns and nothing else. Close it without adding a row.
2. Copy the checklist from [bench-setup.md](bench-setup.md#checklist) into `build-record/inspections/bench-inspection.md`, with today's date and your measured values.
3. Copy the worksheet from [mission-brief.md](mission-brief.md#4-requirements-worksheet) into `build-record/mission/requirements-worksheet.md` and fill the draft column. Copy the site choice table from part 2 into `build-record/mission/site-choice.md`. Create `build-record/mission/contacts.md` with a table: organization, type, public contact route, date written, date answered, what they said.
4. Put today's bench photo in `build-record/photos/`.

**Done** when those four files exist and the flight log still has only its header row.

### Sources

- 14 CFR 107.7, Inspection, testing, and demonstration of compliance: https://www.ecfr.gov/current/title-14/section-107.7
- 14 CFR 107.9, Safety event reporting: https://www.ecfr.gov/current/title-14/section-107.9
- 14 CFR 107.49, Preflight familiarization, inspection, and actions for aircraft operation: https://www.ecfr.gov/current/title-14/section-107.49
- The summary of these three sections was checked against the rule text (eCFR, Title 14 as amended through 2026-11-23) on 2026-12-06. See [TO-VERIFY.md](TO-VERIFY.md).
