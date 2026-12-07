# Module 11 code

| File | Use |
| --- | --- |
| `jungle_reqs/detect.py` | Lesson 1: pixels across a clearing for a given pixel size, and the area of one pixel. Run it from the command line |
| `jungle_reqs/rates.py` | Lesson 2: turn counts over different periods into events per month, and percent increases into factors |
| `jungle_reqs/coverage.py` | Build Session A: ground sample distance, footprint, line and photo spacing (the AIRCRAFT.md camera and the MR-5 overlaps), lines for a corridor, reach per flight, flights needed, still air range. Holds one `TODO(learner)` function, `launch_points_vlos()` |
| `jungle_reqs/reveal.py` | Build Session B: says how many faults are planted in `../fault-hunt/briefing.md`, and prints the answer key with `--reveal` |
| `jungle_reqs/tests/` | pytest tests for all four |

Standard library only. No hardware and no network needed.

Run every test from this folder:

```
python3 -m pytest -q
```

Expected: `33 passed, 1 skipped`. The skipped test is the learner exercise. When you have written `launch_points_vlos()` in Build Session A:

```
LEARNER=1 python3 -m pytest -q
```

Expected: `34 passed`.

Examples:

```
python3 jungle_reqs/detect.py 1 coarse=250 medium=30 fine=10 aircraft=0.0177
python3 -c "from jungle_reqs.rates import per_month; print(per_month(119, 12))"
python3 -c "from jungle_reqs import coverage as c; print(c.reach_per_flight_m(12, 5, 12, 28))"
python3 jungle_reqs/reveal.py
```

What the code does not do: it ignores wind, climb, turns wider than one line spacing, and the trip from the launch spot to the first line. Its answers are upper limits on what one flight covers. It knows nothing about the law, the site or the people. Those are in the lessons.
