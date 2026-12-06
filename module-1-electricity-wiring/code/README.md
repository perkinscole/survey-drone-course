# Module 1 code: check sheet generator

One small script. It turns your wire list into the continuity and short check sheet you fill in before the first power-up in Lesson 4 and again after the fault hunt in Build Session B.

## Files

| File | What it is |
| --- | --- |
| `wire_list.csv` | Starter wire list for W2, W3 and W8. One row per conductor. Six cells say `TODO` |
| `check_sheet.py` | Reads a wire list, prints a Markdown check sheet. Standard library only |
| `test_check_sheet.py` | Tests. No hardware needed |

## Your part

`TODO(learner)`: the starter CSV leaves six cells for you, because they depend on your own parts.

- The two pin names at `W2-P1`. They depend on the tap you find on the power distribution board in Build Session A (for example `+` and `-` of an XT30 plug, or the names printed beside the pads).
- The four pad names on your ExpressLRS receiver for W8. Read them off the board and its manufacturer page. Pixhawk TX goes to the pad marked RX. Pixhawk RX goes to the pad marked TX.

Also change any pin, color or gauge that differs from what you drew in Lesson 3. Your drawing is the authority, not this file.

Done looks like this:

```
cp wire_list.csv ../../build-record/drawings/wire-list.csv
# edit the copy
python3 check_sheet.py ../../build-record/drawings/wire-list.csv --out ../../build-record/inspections/m1-harness-check-sheet.md
echo $?
```

The script prints no `WARNING` lines, the exit code is `0`, and the sheet lists 12 continuity checks.

## Run the tests

```
cd module-1-electricity-wiring/code
python3 -m unittest -v
```

## What the script checks and what it cannot

It warns when a cell is empty or still `TODO`, and when one pin of one connector is used by two conductors. It cannot tell whether a pin number is right. Only the manufacturer page and your meter can do that.

Short checks are left out at `BEC` and `F1` by default, because a part is soldered across those pins. Change that with `--skip`.
