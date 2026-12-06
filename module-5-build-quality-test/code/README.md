# Module 5 code

Python 3. Standard library, plus matplotlib (optional) and pymavlink (named in AIRCRAFT.md).

| File | What it does |
| --- | --- |
| `study_summary.py` | Reads an improvement study CSV. Prints count, mean, lowest, highest and range per group, says whether ranges overlap, and saves a dot plot PNG if matplotlib is installed. Without matplotlib it prints a text plot |
| `example_study_synthetic.csv` | **Synthetic example data.** Invented numbers that show the file format. Not a measurement of any tool, wire or contact |
| `test_study_summary.py` | Tests for the above |
| `log_summary.py` | Reads an ArduPilot Copter dataflash log (`.BIN`) with pymavlink and prints vibration, clipping, battery, hover throttle, GPS and board voltage summaries against the limits in Lesson 3 |
| `test_log_summary.py` | Tests for the above, using plain dicts and a synthetic `.bin` file written by the test |

## Run

```
python3 study_summary.py example_study_synthetic.csv --png example.png
python3 log_summary.py path/to/00000012.BIN
python3 -m unittest -v
```

## Status

- `study_summary.py`: tested. 7 tests pass.
- `log_summary.py`: **untested against real flight logs.** No real log existed when it was written. Its tests build a synthetic log from the message format strings in the ArduPilot source (VIBE, BAT, CTUN, GPS, POWR as of the master branch on 2026-12-06. The field names the script reads were also checked against the Copter log message list on ardupilot.org on 2026-12-06) and read it back through pymavlink. Before you rely on it, compare its output with a log viewer on your first SITL log (Lesson 3) and your first real log (TC-05). Write what you find here:

| Date | Log | Script matched the viewer? | Differences |
| --- | --- | --- | --- |
| | SITL, Lesson 3 | | |
| | TC-05, first real log | | |

Known assumptions to check on a real log:

1. `BAT.CurrTot` is read as milliamp hours. ArduPilot's log message list gives mAh as its unit (checked 2026-12-06). Still compare with the charger's put-back after TC-06.
2. "Airborne" means `CTUN.Alt` above 0.5 m with throttle out above 0.10. A ground run reports no airborne segment.
3. Only the first instance of VIBE, BAT and GPS is summarized.
4. Field names can change between ArduPilot releases. If the script reports "no VIBE data", open the log in a viewer and check the names.

## What is left for you

Both are marked `TODO(learner)` in the code.

1. `study_summary.py`, `derive()`: the arithmetic that turns your raw reading into the value you compare (lever ratio, torque from force and arm length, or load per gram). Done looks like: the printed table is in the unit you report, and one hand-worked sample matches.
2. `log_summary.py`, `check_mr7()`: the MR-7 reserve check from consumed capacity. Done looks like: `test_mr7_check` runs and passes (it is skipped until you write the function), and the result for your TC-06 log matches the percent you worked out by hand on the card.

## CSV format for the study

```
sample_id,group,value,unit,note
A01,ratchet crimp tool,61.2,N pull force,
```

- One row per sample. Keep every sample, with a note for any that were spoiled.
- Lines that start with `#` are comments. If the first line contains the word SYNTHETIC, the script labels its output and plot as synthetic.
- A reading past the fixture limit cannot be stored as "greater than" in a number column. Enter the limit value and write `censored: greater than` in the note, and say so in the write-up. The mean for that group is then a lower bound.
