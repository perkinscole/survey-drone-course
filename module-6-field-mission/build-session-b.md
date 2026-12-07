# Build Session B: fault hunt on the data, then capstone assembly and hand-off

**Goal:** prove your quality checks catch real data faults by hunting planted ones, then assemble the seven capstone outputs and send the report and map to the people who can use them.

**Serves:** MR-5, MR-6, MR-11, MR-12.

**You need:**

- Laptop with this module's `code/` folder and your Lesson 3 work folder
- A **copy** of your survey dataset in a folder containing `flight.csv`, `annotations.csv` and `photos/`. If you would rather not risk confusion with the real data, use `make_synthetic.py` output instead
- [templates/capstone-checklist.md](templates/capstone-checklist.md) and [templates/publication-checklist.md](templates/publication-checklist.md)
- The field report draft, the email draft and the ground check result from Lesson 3
- The three beat sheets and your footage

Laptop only. No battery is connected, so there is no safety check block.

## 1. On the job (3 min)

A survey dataset arrives with the photo times six seconds off the position log. Nothing crashes. The stitch completes and the map looks fine. Every reed patch is drawn 30 m from where it is, and the error is found a year later when someone walks to one. Checks that have never been shown to fail on bad data give no assurance on good data.

## 2. Build task (about 70 min)

### Part 1: fault hunt (35 min)

1. **Plant (3 min).** Run the script on the copy. Leave out `--seed` so you cannot predict the result. If someone else is around, have them run it.

   ```
   cd module-6-field-mission/code
   python3 plant_faults.py PATH/dataset-copy fault-hunt
   ```

   It plants five faults: a time offset between the logger and the photos, a dropped transect, duplicated rows, swapped latitude and longitude on a run of rows, and a miscounted reed patch. It writes an answer key into the folder. Do not open it yet.

   If you prefer to plant by hand, have a helper edit the copy with a text editor: delete one whole line's rows, paste a few rows twice, swap two columns on ten rows, add 5 seconds to every time, and add one extra reed row 15 m from a real one.

2. **Predict (3 min).** Before running anything, write down which check you expect to catch each of the five faults, and which fault you think is most likely to slip through.

3. **Hunt the flight log (12 min).** Run the coverage check exactly as you ran it in Lesson 3, with your site box and line count:

   ```
   python3 check_coverage.py fault-hunt/flight.csv --bbox LAT_MIN LAT_MAX LON_MIN LON_MAX --expected-lines N --photos fault-hunt/photos
   ```

   For every FAIL, write three things: the fault you think caused it, the rows or files involved, and what it would have done to the map if you had not caught it. One fault can trip several checks, and one check can be tripped by several faults. Untangle them by the row numbers.

4. **Try it without the site box (3 min).** Run the same command without `--bbox`. Note which fault now passes the "in range" check and why a range check alone cannot see it.

5. **Hunt the patch table (8 min).** Run the table:

   ```
   python3 count_table.py fault-hunt/annotations.csv fault-hunt/out
   ```

   Compare the number of reed patches and the total area with your real result. Use the close pairs list and the observer comparison to find the extra patch. Write its coordinates and how many square meters it added.

6. **Open the answer key (6 min).** Compare it with your written findings, fault by fault: found, found but misdiagnosed, or missed. For anything missed or misdiagnosed, work out which measurement would have separated it, and write that as one line in the Limits section of your field report if it applies to the real data.

**Definition of done, part 1:** all **five** planted faults are identified in writing, each with the check that exposed it and the affected rows, **before** the answer key is opened. If you scored four of five, say which one and why in PROGRESS.md. Delete the `fault-hunt` folder when finished so it can never be mistaken for data.

### Part 2: capstone assembly and hand-off (35 min)

7. **Re-run the real pipeline once, clean (5 min).** From the read-only raw folder to `patch_summary.md`, in a fresh work folder, using only the commands in the code README. If any step needs something you remember but did not write down, write it down now.

8. **Finish the field report (6 min).** Read the Limits section once more against today's fault hunt and the ground check. Check that every source it cites is marked as read in `sources.md`. Export the report to PDF and put it in `build-record/mission/`.

9. **Walk the capstone checklist (8 min).** Open [templates/capstone-checklist.md](templates/capstone-checklist.md). For each of the seven outputs, write the path or the place where it is and tick it only if you can open it right now:

   1. The finished aircraft
   2. The completed survey, with data and field report
   3. The build record
   4. The improvement study
   5. The FAA remote pilot certificate
   6. The public repository
   7. Three videos

10. **Publication checklist, final pass (6 min).** Work through [templates/publication-checklist.md](templates/publication-checklist.md) line by line. Then hand the repository folder (not yet public) to another person, or to an AI assistant with no other context, with one instruction: "find where this was flown and who flew it." Fix what they find.

11. **Publish (5 min).** Only when the checklist has no open line and the owner of the launch spot has said in writing whether the site may be named and shown. Make the repository public. Then open it in a private browser window and check the three things most likely to be wrong: the patch table, any map image, and the mission files.

12. **Send it (5 min).** Work down MISSION.md "Who gets the data". Send the email from the end of [templates/field-report.md](templates/field-report.md) to the watershed association's fieldwork staff, with the report PDF and the map attached. Find the address on the association's own pages. Send the owner of the launch spot the map of their land, with your thanks. Write each date sent in the capstone checklist. Adding each patch to the association's iNaturalist project can follow this week: one observation per "sure" patch, with your ground check photo where you have one. The survey is complete when these are sent. A reply is not required.

**Definition of done, part 2:** the capstone checklist shows **seven of seven** outputs, each with a path or link that opens. Any output still open (a video not yet edited, the survey waiting on a season window) is listed with a date. The publication checklist has **zero** open lines before the repository is public. The report and map have been sent to the watershed association and to the owner of the launch spot, with **two** dates written in the checklist.

## 3. Predict and explain (10 min)

Your written predictions from step 2 are the predict step. After opening the answer key, explain aloud, using [tutor/lesson-3.md](tutor/lesson-3.md) as the prompt: which fault would have done the most damage to a river group's decision if it had gone unnoticed, and why that one.

## 4. Industry note (5 min)

Test organizations validate their checks by **fault injection**: deliberately feeding known-bad inputs to confirm that the monitoring catches them, and recording which ones it did not. Software teams call the same idea mutation testing. Survey groups sometimes seed images with known targets to measure how many an observer misses.

One improvement: fault injection is usually done once, when a check is written. Data formats and loggers change, and a check can stop working silently. Keeping the injection script in the repository and running it in the test suite, as this module's tests do, turns a one-time demonstration into a standing guarantee. The same could be done for the human step: slip a few known photos into each observer's set and track the miss rate over time.

## 5. Log entry (5 min)

- BUILD_LOG.md: one line on the fault you missed or nearly missed, and the check that would catch it. One photo: the seven capstone outputs together, as far as they can be put on one table.
- PROGRESS.md: the row for this session, with the fault hunt score and the capstone count.

### Sources

- This module's [code/README.md](code/README.md) and tests.
- Course spec list of seven capstone outputs, as given in the module brief.
