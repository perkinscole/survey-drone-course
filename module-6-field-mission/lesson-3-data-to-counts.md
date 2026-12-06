# Lesson 3: Turning raw data into counts and maps

**Goal:** take the photo log and photos from the survey flight through quality checks, stitching and marking, to a table and map of lodges and dams with an honest error estimate.

**Serves:** MR-1, MR-2, MR-5, MR-6, MR-12.

**You need:**

- Laptop with this module's `code/` folder, Python 3 with Pillow and piexif (`pip install pillow piexif`), and matplotlib if you want the PNG map
- OpenDroneMap (ODM) ready **before** this session: install Docker (https://docs.docker.com), then run `docker pull opendronemap/odm` once. It is a large download. The ODM documentation gives 16 GB of memory (RAM plus swap) for 250 photos, 4 GB for 40, and at least 20 GB of free disk. Check your laptop against that table: https://docs.opendronemap.org/installation/
- QGIS installed: https://qgis.org
- The survey dataset from Build Session A: `flight.csv` and the photos, in a read-only folder. If the survey was scrubbed for weather, use the rehearsal dataset from Lesson 2. The method is the same and the tarp is your lodge
- The signed survey protocol, for its definitions
- A second person for 15 minutes this week, as second observer

Laptop only. No battery is connected, so there is no safety check block.

## 1. On the job (3 min)

A team reports eleven lodges from a stitched map. A reviewer asks how many were counted twice where two flight blocks met, and whether a second person would get eleven. Nobody knows, and the number is no longer usable. The teams whose counts get used decide the double-count rule first and report the disagreement between observers as part of the result.

## 2. Concept (12 min)

Raw data becomes a count through a chain of steps. Each step writes new files into a new folder, and a check sits between each pair of steps. The raw folder is never edited.

![Pipeline](diagrams/l3-pipeline.svg)

**Coverage check.** `check_coverage.py` reads `flight.csv` and answers: did the photos overlap as MR-5 requires, is any line missing, did the height stay inside MR-3, and are the rows themselves sane (no repeats, time moving forward, positions inside the site). If the logger wrote GPS quality columns, it checks those against MR-6.

**Geotagging.** Stitching software needs to know where each photo was taken. `geotag.py` copies each photo and writes the logged latitude, longitude and height into the copy's **EXIF** block (the metadata stored inside a photo file). It also writes `geo.txt`, a plain list of photo names and positions that OpenDroneMap reads from the project folder.

**Stitching.** ODM matches points that appear in overlapping photos and builds one **orthomosaic**: a single image corrected so that every pixel is seen from straight above and sits at its map position.

**Position check.** MR-6 allows 5 m of error. You test it by finding something in your orthomosaic whose position you know another way, and measuring the difference.

**Marking.** You mark each lodge and dam as a point, using the protocol's definitions, and record the sign of use you can actually see.

**Double-count rule.** The same lodge appears in several photos and can get several marks. The rule: marks of the same type within 10 m of each other are one feature. Ten meters is twice the MR-6 error, because two marks can each be 5 m off in opposite directions. The rule has a cost: two real lodges closer than 10 m count as one. That goes in the report.

**Error estimate.** One person's count has no error bar. A second observer marks the same map without seeing your marks, or you repeat the count a few days later. Where the two counts differ, you report both numbers as a range and list the features only one of you marked. That range is the honest result.

## 3. Bench demo (20 min)

Synthetic data first, so you know what a clean run and a merge look like before your own data surprises you.

```
cd module-6-field-mission/code
python3 make_synthetic.py synthetic-data
```

**Stage 1: overlap by hand, then by script (10 min)**

![Stage 1](diagrams/l3-demo-1-overlap.svg)

1. Open `synthetic-data/flight.csv`. Take rows 1 and 2. The latitude barely changes, so the distance between them is the longitude difference in degrees x 111,320 x 0.737 (the cosine of latitude 42.5 degrees). Work it out in meters.
2. Overlap = 1 - distance / 46. Write your number down.
3. Run the script and compare with "line 1":

   ```
   python3 check_coverage.py synthetic-data/flight.csv --bbox 42.49 42.51 -72.51 -72.49 --expected-lines 8 --photos synthetic-data/photos
   ```

4. Read every line of the report. Find the lowest cross-track overlap and say what line spacing it implies.

**Stage 2: the double-count rule (10 min)**

![Stage 2](diagrams/l3-demo-2-double-count.svg)

1. Open `synthetic-data/annotations.csv`. Count the lodge rows for `observer_a` by eye. Predict how many lodges the script will report after merging.
2. Run:

   ```
   python3 count_table.py synthetic-data/annotations.csv out
   ```

3. Compare. Then read the observer comparison: which feature did only one observer mark, and how is the dam count reported?
4. Run it again with `--merge-m 1` and with `--merge-m 200`. Say what each setting does to the count and which real-world mistake each one stands for.

## 4. Build task (35 min)

Your own data. Work in a new folder next to the read-only raw folder.

1. **Start the coverage check (3 min).**

   ```
   python3 check_coverage.py RAW/flight.csv --bbox ... --expected-lines N --photos RAW/photos > work/coverage-report.txt
   ```

   Read it. A FAIL does not stop the lesson, but it changes what you may claim. A missing line means a strip of the site was not surveyed, and the report must say so.
2. **Geotag (3 min).**

   ```
   python3 geotag.py RAW/flight.csv RAW/photos work/tagged
   ```

   Open one tagged photo's properties and confirm it shows a position at your site.
3. **Start the stitch (4 min).** ODM wants a project folder with the photos in a subfolder named `images`, and `geo.txt` in the base of the project folder. From the folder that holds `work`:

   ```
   mkdir -p work/odm/survey/images
   cp work/tagged/*.jpg work/odm/survey/images/
   cp work/tagged/geo.txt work/odm/survey/
   docker run -ti --rm -v "$(pwd)/work/odm":/datasets opendronemap/odm --project-path /datasets survey
   ```

   Match the `*.jpg` pattern to your file names. On Windows give the full path in place of `$(pwd)`, for example `c:/Users/you/course/work/odm`. It runs for a long time on a laptop. Carry on with step 5 on single photos if it has not finished, and come back. The orthomosaic is written to `work/odm/survey/odm_orthophoto/odm_orthophoto.tif`.

   If you would rather click than type, WebODM is a browser front end started with `./webodm.sh start` from its repository and opened at http://localhost:8000. Its documentation could not be opened for this course, and its repository says it is now a separate project that no longer runs ODM, so this lesson does not know whether it reads `geo.txt`. The tagged photos carry the same positions in EXIF. Whichever tool you use, step 4 is the check that the map landed in the right place.
4. **Position check against MR-6 (5 min).** When the orthomosaic is done, open the GeoTIFF (`odm_orthophoto.tif`) in QGIS over a public aerial basemap. Pick a hard-edged landmark visible in both (a road corner, a building corner; for the rehearsal, the tarp against your pad position). Measure the offset with the measure tool. Write it down. 5 m or less passes.
5. **Mark features (10 min).** In QGIS, pan over the whole orthomosaic in a fixed pattern, one screen at a time, so no part is skipped. For each lodge or dam that meets the protocol's definition, add a row to `work/annotations.csv` with the columns listed in [code/README.md](code/README.md): type, latitude, longitude, `in_use`, the sign you see, your initials as observer, and the source. Right-clicking the map in QGIS offers a copy of the coordinate under the pointer. Check which order it gives: the file wants latitude in `lat` and longitude in `lon`.
6. **Encode the use rule (3 min).** In `code/count_table.py`, the function `classify_use` is marked `TODO(learner)`. Replace the default with the rule in your signed protocol and add one test for it.
7. **Second count (hand off, 2 min).** Give the second observer the orthomosaic, the protocol's definitions page and a blank annotations file. Do not show them your marks or your count. If nobody is available, schedule your own repeat count at least two days from now and hide today's file from yourself until then.
8. **Build the table and map (5 min).** With both observers' rows in one file:

   ```
   python3 count_table.py work/annotations.csv work/out
   ```

   Open `count_summary.md`. Go to every "close pair" on the map and decide, by the protocol, whether it is one feature or two. Fix the annotation rows, never the output, and run it again.

**Definition of done**

- `work/coverage-report.txt` exists and every FAIL in it has a written cause.
- A landmark offset is measured and recorded in meters against the **5 m** limit of MR-6.
- `features.csv`, `features.geojson` and `count_summary.md` exist, and the summary shows **two** observers (or two passes) with the count of lodges and of dams as a single number where they agree and as a range where they do not.
- Every close pair in the summary has a decision written next to it.

## 5. Predict and explain (10 min)

Before step 8, write down: your count of lodges, your count of dams, and the number of features you expect the second observer to have missed or added. After the script runs, compare.

Then explain aloud to the tutor how a 3 second error in the logger's clock would show up in the orthomosaic, and which check would catch it before stitching.

Tutor prompt: [tutor/lesson-3.md](tutor/lesson-3.md).

## 6. Industry note (5 min)

Mapping and remote sensing teams keep **data provenance**: raw data is write-protected, every processing step is scripted, and each product records which inputs and which software version made it, so any number can be rebuilt from the raw files. Wildlife survey teams use double-observer counts for the same reason you did.

One improvement: provenance records are usually kept by convention and go stale. A stronger habit is to make the pipeline produce them. A short script that writes a checksum of every raw file and the commit of the code beside each output costs ten lines and removes the need to trust anyone's memory, including yours.

## 7. Log entry (5 min)

- BUILD_LOG.md: one line on the check that failed or the feature you and the second observer disagreed on, and what settled it. One screenshot of the map with marks. If the site is sensitive, use the PNG from `count_table.py --public` instead of a screenshot.
- PROGRESS.md: the row for this session with the landmark offset in meters and the counts.

### Sources

The OpenDroneMap pages and the two repositories' files were read on 2026-12-06. The QGIS and WebODM documentation sites could not be opened. See [TO-VERIFY.md](TO-VERIFY.md).

- OpenDroneMap documentation, installation and hardware recommendations: https://docs.opendronemap.org/installation/
- ODM repository README, Docker quickstart and output folders: https://github.com/OpenDroneMap/ODM
- OpenDroneMap documentation, image geolocation files (`geo.txt` format): https://docs.opendronemap.org/geo/
- WebODM source and start script (`webodm.sh`, default port 8000 in `.env`). The old address github.com/OpenDroneMap/WebODM now serves the files of: https://github.com/WebODM/WebODM
- QGIS documentation: https://docs.qgis.org/
- piexif documentation: https://piexif.readthedocs.io/
- Module 2 payload logger column list: [../module-2-sensing-payloads/code/payload_logger/payload_logger/csvlog.py](../module-2-sensing-payloads/code/payload_logger/payload_logger/csvlog.py)
