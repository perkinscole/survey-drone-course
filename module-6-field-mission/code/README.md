# Module 6 code: from logs and photos to counts and a map

Python 3. Standard library, plus Pillow and piexif for photo metadata and matplotlib for the optional PNG map.

```
pip install pillow piexif matplotlib pytest
python3 -m pytest -q tests
```

All tests run without the aircraft, on a **synthetic** dataset the tests generate themselves. Nothing synthetic is a real flight, site or animal sign, and every generated file says so.

| File | What it does |
| --- | --- |
| `surveylib.py` | Shared helpers: read the logger CSV, convert to local meters, split a flight into transects, camera footprint |
| `make_synthetic.py` | Writes a synthetic dataset: `flight.csv`, tiny labeled JPEGs, `annotations.csv` from two made-up observers |
| `check_coverage.py` | Quality report on `flight.csv` against MR-3 to MR-7 |
| `geotag.py` | Writes logged positions into copies of the photos (EXIF) and writes `geo.txt` for OpenDroneMap |
| `count_table.py` | Annotation CSV to the MR-12 table, GeoJSON map layer, PNG and observer comparison |
| `plant_faults.py` | Plants five faults in a copy of a dataset for Build Session B |
| `tests/` | pytest tests for all of the above |

## Input: the payload logger CSV

The scripts depend on the five columns that Module 2's logger marks as required in `module-2-sensing-payloads/code/payload_logger/payload_logger/csvlog.py`:

| Column | Meaning |
| --- | --- |
| `time_utc` | ISO 8601 UTC time of the photo |
| `lat`, `lon` | Decimal degrees, WGS84 |
| `alt_m` | Height above the takeoff point, meters |
| `filename` | Photo file name |

The logger writes more columns. Four are used when present: `alt_msl_m` (height above sea level, used by `geotag.py`), and `fix_type`, `hdop` and `pos_age_s` (checked by `check_coverage.py` against limits you set). All other columns pass through untouched. If Module 2's column names change, change `REQUIRED_COLUMNS` in `surveylib.py` and run the tests.

## Typical run

```
python3 make_synthetic.py synthetic-data                 # or use your own read-only dataset
python3 check_coverage.py synthetic-data/flight.csv --bbox 42.49 42.51 -72.51 -72.49 --expected-lines 8 --photos synthetic-data/photos
python3 geotag.py synthetic-data/flight.csv synthetic-data/photos out/tagged
python3 count_table.py synthetic-data/annotations.csv out
python3 count_table.py synthetic-data/annotations.csv out --public
python3 plant_faults.py synthetic-data fault-hunt
```

`check_coverage.py` exits with 0 when every check passes and 1 when any fails. A check that cannot run without an option you left out prints `[SKIP]` and tells you which option.

## What the coverage check means by its numbers

- **Transect:** a run of photos that keeps moving the same way along the survey lines. Found from the positions, not from the mission file.
- **Along-track overlap** of a photo pair = 1 - distance between them / footprint length at their height. The check passes when every line's **mean** is 75% or more (MR-5). GPS noise of a meter moves a single pair by a few points, so single pairs are judged against a lower **gap** threshold (default 60%). A missed photo gives about 50%.
- **Cross-track overlap** = 1 - distance between neighboring lines / footprint width. Every pair of neighboring lines must reach 65%.
- **Camera clock check** (with `--photos`): compares each photo's EXIF time with the CSV time. It treats the EXIF time as UTC. If your Pi's clock is set to local time, the offset will be a whole number of hours and you will see it at once.

These definitions are choices. Write the ones you use into your survey protocol.

## Annotation CSV

One row per mark. `count_table.py` needs:

| Column | Values |
| --- | --- |
| `feature_type` | `lodge` or `dam` |
| `lat`, `lon` | Decimal degrees. Latitude first. In Massachusetts latitude is near 42 and longitude is negative |
| `in_use` | `yes`, `no` or `unknown` |
| `sign` | `food_cache`, `fresh_mud`, `fresh_cut`, `maintained_dam` or `none`. Separate several with a semicolon |
| `observer` | Initials. Use two different values for two observers or two passes |
| `source`, `notes` | Optional. Photo file name or `orthomosaic`, and free text |

## Yours to finish: `TODO(learner)`

| Where | What to do | Done looks like |
| --- | --- | --- |
| `check_coverage.py`, constants block | Set the gap threshold, height tolerance, hdop and position age limits and camera orientation from your protocol, your pod drawing and Module 2's notes | The values match the signed protocol, and your SITL run of the real site passes |
| `count_table.py`, `classify_use` | Replace the default with the biologist's rule for "in use" | The function reads like the protocol's definition, and you added a test for it |

## Known limits

- Distances use a flat-earth approximation that is good to a few centimeters over a site of a few hundred meters. Do not use it across kilometers.
- Footprints assume flat ground and a camera pointing straight down. A tilted aircraft in wind shifts the real footprint.
- The transect splitter needs lines that are straight and longer than their spacing. A site flown as a spiral or as one line will not split usefully.
- `geotag.py` with piexif inserts metadata without re-compressing the photo. Without piexif it falls back to Pillow, which re-saves the JPEG at quality 95.
- The coverage check cannot tell whether a photo is sharp, correctly exposed or actually shows the ground. Look at the photos.

## Burst photos

If the Module 4 detector ran during the flight, the log has a `burst_event` column, and burst photos have a value in it. `check_coverage.py` sets those rows aside, because they were taken while stopped and are not part of the transect pattern. It reports how many it set aside. `geotag.py` still stamps them like any other photo.
