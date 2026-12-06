# Build record

Everything that proves what this aircraft is, how it was built and what it has done. Module 0 creates these folders. Every later module writes to them.

The rule from the course: no wire or fastener goes in without appearing on a drawing and in this record.

| Path | What goes in it | First written in |
| --- | --- | --- |
| `drawings/` | Your schematics, wire list, harness drawings and pod drawings. One file per drawing, with a revision letter in the name | Module 1 |
| `parts/` | What is on the aircraft: part, supplier, serial number where one exists, date received, condition on arrival. Battery pack records | Module 0 homework (parts arrive) |
| `inspections/` | Inspection sign-offs: what was checked, against what limit, the reading, pass or fail, date | Module 0 (bench inspection) |
| `test-cards/` | One card per test, written before the test: purpose, setup, expected result, pass limit. The result is added after | Module 1 |
| `photos/` | Photos named in each module's PHOTOS-NEEDED.md | Module 0 |
| `mission/` | Requirements worksheet, contact notes, written site permission, airspace checks | Module 0 |
| `parameters/` | Saved autopilot parameter files and notes on what was set. The module creates the folder | Module 2 |
| `verification/`, `reviews/` | Stretch module only: requirements, verification matrix, failure analysis, review records. The module creates the folders | Module 7 |
| `flight-log.csv` | One row every time a battery powers the motors or the aircraft leaves the ground | Module 3 or 4 |

File names: `YYYY-MM-DD-short-name`, for example `2027-01-14-w2-continuity.md`. Drawings add a revision letter: `harness-schematic-revA.svg`.

Never delete a record that turned out wrong. Add a new one that says what changed and why.

Keep personal data out: no home address, no phone numbers, no scans of your certificate or ID. In the flight log, initials are enough for the pilot and observer columns.

The columns of `flight-log.csv` are explained in [module-0-setup/build-record-setup.md](../module-0-setup/build-record-setup.md).
