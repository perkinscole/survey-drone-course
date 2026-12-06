# Module 3 code

Python 3, standard library only on the laptop. MicroPython on the Raspberry Pi Pico. Everything that can run without hardware has a test.

```
code/
  weight_budget.py              Lesson 1: adds up the budget, checks MR-8, MR-7 and thrust to weight
  weight_budget_template.csv    Lesson 1: one line per part. Estimates only until you weigh things
  fault_picker.py               Build Session B: picks faults to plant and seals the answer
  test_weight_budget.py         tests for the two files above
  thrust_stand/
    pico/hx711.py               small HX711 driver (runs on the Pico, tested on the laptop with fake pins)
    pico/scale_math.py          tare and calibration arithmetic, command parsing
    pico/main.py                Pico firmware: prints time_ms,raw,grams,mark as CSV over USB
    analyze.py                  laptop: records the Pico's output, builds the thrust table and text plots
    sample_stream_SYNTHETIC.csv made-up Pico output, for the tests and for trying the analyzer
    sample_meter_SYNTHETIC.csv  made-up watt meter readings to go with it
    test_analyze.py             tests for the driver, the arithmetic and the analyzer
```

**The two sample files are synthetic.** A script generated them from a made-up thrust curve. They are not measurements of the kit motor or of any motor. Do not put their numbers in the weight budget.

## Run the tests

```
cd code && python3 -m unittest -v
cd code/thrust_stand && python3 -m unittest -v
```

## Weight budget (Lesson 1)

```
cp code/weight_budget_template.csv ../build-record/parts/weight_budget.csv
python3 code/weight_budget.py ../build-record/parts/weight_budget.csv
python3 code/weight_budget.py ../build-record/parts/weight_budget.csv --g-per-w 7.4 --max-thrust-g 1080
```

`--g-per-w` and `--other-w` default to guesses (7.0 g/W and 10 W). Replace them with your thrust stand value and a watt meter reading of the aircraft powered but idle.

## Thrust stand (Lesson 2)

Pico pins used:

| HX711 pin | Pico pin |
| --- | --- |
| VCC (and VDD if the board has one) | 3V3(OUT), physical pin 36 |
| GND | GND, physical pin 38 |
| DT (data) | GP16, physical pin 21 |
| SCK (clock) | GP17, physical pin 22 |

The physical pin numbers were written from memory. Check them against the official Pico pinout before wiring, see [../TO-VERIFY.md](../TO-VERIFY.md). To use other pins, change `DATA_GPIO` and `CLOCK_GPIO` in `pico/main.py`.

1. Install MicroPython on the Pico. Copy the three files in `pico/` to it with Thonny or `mpremote cp`.
2. Record: `python3 analyze.py record --port /dev/ttyACM0 --out stream.csv` (on Windows the port looks like `COM5`). This needs `pyserial`, which is installed along with `pymavlink`.
3. Type commands into the recorder: `tare`, `cal 500` with a known weight hanging, `mark 30` before the 30% throttle step.
4. Type the watt meter readings into a second CSV: `throttle_pct,volts,amps`, with a row for throttle 0 (the idle draw, which is subtracted).
5. `python3 analyze.py table --stream stream.csv --meter meter.csv --takeoff-g 1850`

The driver follows the same clocking method as the well-known [robert-hh/hx711](https://github.com/robert-hh/hx711) MicroPython driver: wait for the data line to go low, send 24 clock pulses reading one bit each, then one more pulse to select channel A at gain 128. Interrupts are off while the pulses are sent, because a clock held high for more than about 60 microseconds puts the HX711 to sleep.

### TODO(learner)

`mission_verdict()` in `analyze.py` is yours to write. It returns pass or fail for thrust to weight (2 to 1 or more) and hover throttle (50% or less) from your table. Done looks like: `test_mission_verdict` passes with your function in place, and the verdict for your own recording is in the build record. The test passes on the starter code too, by design, so check that your function is really being exercised.

## Fault picker (Build Session B)

```
python3 code/fault_picker.py plant     # shows the cards one at a time, writes fault_answer.sealed
python3 code/fault_picker.py reveal    # after the hunt
```

Every fault in the list is reversible, is planted with the battery disconnected, and damages nothing. Delete `fault_answer.sealed` only after every card is restored and initialed.
