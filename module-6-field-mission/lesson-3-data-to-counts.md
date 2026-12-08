# Lesson 3: Turning raw data into a patch table and a map

**Goal:** take the photo log and photos from the survey flight through quality checks, stitching and marking, to a map and a table of reed patches with areas in square meters, an honest error estimate, and a ground check.

**Serves:** MR-1, MR-2, MR-5, MR-6, MR-12.

**You need:**

- Laptop with this module's `code/` folder, Python 3 with Pillow and piexif (`pip install pillow piexif`), and matplotlib if you want the PNG map
- OpenDroneMap (ODM) ready **before** this session: install Docker (https://docs.docker.com), then run `docker pull opendronemap/odm` once. It is a large download. The ODM documentation gives 16 GB of memory (RAM plus swap) for 250 photos, 4 GB for 40, and at least 20 GB of free disk. Check your laptop against that table: https://docs.opendronemap.org/installation/
- QGIS installed: https://qgis.org
- The survey dataset from Build Session A: `flight.csv` and the photos, in a read-only folder. If the survey was scrubbed for weather, use the rehearsal dataset from Lesson 2. The method is the same and the tarp is your reed stand
- Your dated survey protocol, for its definitions, and the map of your ground check points from Lesson 1
- A second person for 15 minutes this week, as second observer
- For the ground check: a phone with location and a compass, binoculars, a printed list of patches, and about 45 minutes at the site

Laptop, then a walk on the bank. No battery is connected and nothing flies, so there is no safety check block.

## 1. On the job (3 min)

A team reports eleven reed stands covering 2,400 square meters from a stitched map. A reviewer asks how many were marked twice where two flight blocks met, whether a second person would get the same area, and whether anyone went and looked at one. Nobody knows, and the numbers are no longer usable. The teams whose maps get used decide the double-count rule first, report the disagreement between observers, and check a sample on the ground.

## 2. Concept (12 min)

Raw data becomes a patch table through a chain of steps. Each step writes new files into a new folder, and a check sits between each pair of steps. The raw folder is never edited.

![Pipeline](diagrams/l3-pipeline.svg)

**Coverage check.** `check_coverage.py` reads `flight.csv` and answers: did the photos overlap as MR-5 requires, is any line missing, did the height stay inside MR-3, and are the rows themselves sane (no repeats, time moving forward, positions inside the site). If the logger wrote GPS quality columns, it checks those against MR-6.

**Geotagging.** Stitching software needs to know where each photo was taken. `geotag.py` copies each photo and writes the logged latitude, longitude and height into the copy's **EXIF** block (the metadata stored inside a photo file). It also writes `geo.txt`, a plain list of photo names and positions that OpenDroneMap reads.

**Stitching.** ODM matches points that appear in overlapping photos and builds one **orthomosaic**: a single image corrected so that every pixel is seen from straight above and sits at its map position.

**Position check.** MR-6 allows 5 m of error. You test it by finding something in your orthomosaic whose position you know another way, and measuring the difference.

**Marking.** A **patch** is one stand of reed. You mark each as a point at its middle, with its length and width measured on the map, and a call of "sure" or "unsure" by the protocol's definitions. Area is length x width, in square meters. That is the box around the stand, so it overstates a ragged one.

**Double-count rule.** The same stand appears in several photos, or in two flights, and can get several marks. The rule: marks of the same plant with centers within 10 m are one patch, and their sizes are averaged, never added. Ten meters is twice the MR-6 error. The cost: two real stands closer than 10 m become one.

**Error estimate.** A second observer marks the same map without seeing your marks. Where the two differ, you report count and area as ranges.

**Ground check.** A map made from the air can be wrong about what a tan shape is. You visit a sample of patches from the bank or a trail and report how many were really reed.

**Picture it.** Think of a paper map on a corkboard, a box of pins and a coin. Every time a reed stand shows up in a photo you push in a pin, so one stand seen in three photos gets three pins close together, and the rule is that any pins of the same plant that fit under the coin are one stand. The pin is a mark, the coin's width is the 10 m merge distance (twice the 5 m error MR-6 allows), and the pins under one coin become one patch whose sizes are averaged, never added. Two real stands that both fit under the coin also become one, and that is the stated cost of the rule. Where the picture breaks: a pin is a sharp point, while a stand is a ragged shape several meters across and each mark may be up to 5 m off, so the coin cannot settle a close pair and the ground check has to.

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

**Stage 2: the double-count rule and the area (10 min)**

![Stage 2](diagrams/l3-demo-2-double-count.svg)

1. Open `synthetic-data/annotations.csv`. Count the `phragmites` rows for `observer_a` by eye and add up length x width for them. Predict how many reed patches the script will report after merging, and their total area.
2. Run:

   ```
   python3 count_table.py synthetic-data/annotations.csv out
   ```

3. Compare. Your hand total is too large. Find the two stands that were marked twice and say what the script did with their areas. Patch P3 is 2 m x 2 m, the size of your tarp.
4. Read the observer comparison: which patch did only one observer mark, and how are the count and the area reported? Read the ground check line: how many visited patches were not the mapped plant?
5. Run it again with `--merge-m 1` and with `--merge-m 200`. Say what each setting does to the count and the area, and which real-world mistake each one stands for.

## 4. Build task (35 min)

Your own data. Work in a new folder next to the read-only raw folder. Steps 1 to 8 are the 35 minutes at the laptop. Step 9 is a walk at the site on another day this week, and step 10 takes five minutes after it.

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
4. **Position and size check against MR-6 (5 min).** When the orthomosaic is done, open the GeoTIFF (`odm_orthophoto.tif`) in QGIS over a public aerial basemap. Pick a hard-edged landmark visible in both (a road corner, a building corner; for the rehearsal, the tarp against your pad position). Measure the offset with the measure tool. Write it down. 5 m or less passes. On rehearsal data, also measure the tarp's length and width. It is 2 m x 2 m, so the area should come out near 4 square meters. Write down what you got.
5. **Mark patches (10 min).** In QGIS, pan over the whole orthomosaic in a fixed pattern, one screen at a time, so no part is skipped. Common reed in late winter shows as a stand of tall, tan, upright stems against the flattened marsh around it. For each stand that meets the protocol's definition and is 2 m across or larger (MR-1), add a row to `work/annotations.csv` with the columns listed in [code/README.md](code/README.md): `plant` (`phragmites`), latitude and longitude of the middle, `length_m` (the longest distance across, from the measure tool), `width_m` (the distance across at right angles to that), `confidence`, your initials as observer, and the source. Put the point where your length line and your width line cross. Right-clicking the map in QGIS offers a copy of the coordinate under the pointer. Check which order it gives: the file wants latitude in `lat` and longitude in `lon`. Mark a stand "unsure" when you cannot tell it from its surroundings. Short young stands are the ones most likely to be missed.
6. **Encode the confidence rule (3 min).** In `code/count_table.py`, the function `classify_confidence` is marked `TODO(learner)`. Replace the default with the rule in your protocol and add one test for it.
7. **Second marking (hand off, 2 min).** Give the second observer the orthomosaic, the protocol's definitions page and a blank annotations file. Do not show them your marks or your totals. If nobody is available, schedule your own repeat marking at least two days from now and hide today's file from yourself until then.
8. **Build the table and map (5 min).** With both observers' rows in one file:

   ```
   python3 count_table.py work/annotations.csv work/out
   ```

   Open `patch_summary.md`. Go to every "close pair" on the map and decide, by the protocol, whether it is one stand or two. Fix the annotation rows, never the output, and run it again.
9. **Ground check (a walk, about 45 min, no aircraft).** Print your rows of `patches.csv`. Pick the sample before you go: every patch you can see from the bank or a trail without stepping into the marsh, up to ten, and at least five if the site has that many. Include the "unsure" ones. For each patch in the sample:
   - Stand at the nearest point on the bank or trail. Do not walk into the marsh (MR-10).
   - Record the phone's position and take one photo toward the stand. A phone position can be several meters off, so also write the compass direction and your estimate of the distance to the stand.
   - Decide what it is. Common reed is a tall reed with tan standing stems and feathery seed plumes. Write `confirmed`, or `not_confirmed` with what you saw.
   - Use the phone photos from survey day (Build Session A, step 5) for any patch they show clearly.

   Also note any reed stand you can see from the bank that is **not** in your table, with a phone position and a photo. Those are what the map missed.
10. **Enter the ground check (5 min).** Fill the `ground_check` column on your own rows in `work/annotations.csv`, add the missed stands to your notes for the report, and run `count_table.py` again. The summary now says how many patches you visited and how many were really reed.

**Definition of done**

- `work/coverage-report.txt` exists and every FAIL in it has a written cause.
- A landmark offset is measured and recorded in meters against the **5 m** limit of MR-6.
- `patches.csv`, `patches.geojson` and `patch_summary.md` exist. Every patch has a center, an area in square meters and a confidence. The summary shows **two** observers (or two passes), with the number of patches and the total area as a single number where they agree and as a range where they do not.
- Every close pair in the summary has a decision written next to it.
- The ground check line in the summary reads "N of M patches visited", with N of **five** or more (or every patch you could see from the bank, if fewer), and says how many of the N were really reed. Until the walk is done, this line is open and carries a date in PROGRESS.md.

## 5. Predict and explain (10 min)

Before step 8, write down: your number of reed patches, their total area in square meters, and the number of patches you expect the second observer to have missed or added. Before step 9, write down how many of the sampled patches you expect to be confirmed. After each step, compare.

Then explain aloud to the tutor how a 3 second error in the logger's clock would show up in the orthomosaic, and which check would catch it before stitching.

Tutor prompt: [tutor/lesson-3.md](tutor/lesson-3.md).

## 6. Industry note (5 min)

Mapping and remote sensing teams keep **data provenance**: raw data is write-protected, every processing step is scripted, and each product records which inputs and which software version made it, so any number can be rebuilt from the raw files. Vegetation mapping teams check a sample of mapped patches on the ground, as you did, and report how many were right.

One improvement: provenance records are usually kept by convention and go stale. A stronger habit is to make the pipeline produce them. A short script that writes a checksum of every raw file and the commit of the code beside each output costs ten lines and removes the need to trust anyone's memory, including yours. A second improvement is in the measuring: length x width is the box around a stand. Tracing each stand's outline as a polygon in QGIS and computing the polygon's area would remove that overstatement, at the cost of more time per patch.

## 7. Log entry (5 min)

- BUILD_LOG.md: one line on the check that failed or the patch you and the second observer disagreed on, and what settled it. One screenshot of the map with marks. If the owner of the launch spot asked for the site not to be shown, use the PNG from `count_table.py --public` instead of a screenshot.
- PROGRESS.md: the row for this session with the landmark offset in meters, the number of patches, the total area and the ground check result.

### Sources

The OpenDroneMap pages and the two repositories' files were read on 2026-12-06. The QGIS and WebODM documentation sites could not be opened. See [TO-VERIFY.md](TO-VERIFY.md).

- OpenDroneMap documentation, installation and hardware recommendations: https://docs.opendronemap.org/installation/
- ODM repository README, Docker quickstart and output folders: https://github.com/OpenDroneMap/ODM
- OpenDroneMap documentation, image geolocation files (`geo.txt` format): https://docs.opendronemap.org/geo/
- WebODM source and start script (`webodm.sh`, default port 8000 in `.env`). The old address github.com/OpenDroneMap/WebODM now serves the files of: https://github.com/WebODM/WebODM
- QGIS documentation: https://docs.qgis.org/
- piexif documentation: https://piexif.readthedocs.io/
- Module 2 payload logger column list: [../module-2-sensing-payloads/code/payload_logger/payload_logger/csvlog.py](../module-2-sensing-payloads/code/payload_logger/payload_logger/csvlog.py)
