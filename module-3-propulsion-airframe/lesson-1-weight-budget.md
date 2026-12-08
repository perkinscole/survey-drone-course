# Lesson 1: Lift, thrust and the weight budget

**Goal:** weigh every part, add it up, and work out with arithmetic whether this aircraft can hover with thrust to spare and fly the survey with 30% of the battery left.

**Serves:** MR-8 (takeoff weight 2.0 kg or less), MR-7 (12 minute flight, 30% battery left), MR-9 (wind).

**You need:**

- Digital scale, 1 g steps
- Every part of the aircraft, built or not: ARF kit parts, autopilot set, radios, Remote ID module, Pi, camera, BEC, harness, one battery
- A full 500 mL water bottle (a check weight)
- Laptop with this module's [`code/`](code/README.md) folder
- Paper and pen for the prediction

> **Battery handling.** No battery is connected in this lesson. You only weigh one. Carry it in its box, connector capped, and check it for swelling or damage as in [SAFETY.md](../SAFETY.md).

## 1. On the job (3 min)

A field team adds a bigger camera the week before a survey and the aircraft still lifts off, so nobody worries. On site it lands with 12% battery instead of 30% because every added gram costs power for the whole flight. At an aircraft builder the weight budget is kept from the first sketch for this reason: weight decides thrust, thrust decides power, and power decides whether the mission fits in the battery.

## 2. Concept (12 min)

![Thrust, weight and energy](diagrams/l1-thrust-weight-energy.svg)

**Thrust** is the upward push of a propeller, measured here in grams so it compares directly with weight. In a steady hover total thrust equals takeoff weight. With four motors each one lifts a quarter:

> hover thrust per motor = takeoff weight / 4

Hovering at full power would leave nothing to climb, hold position in wind (MR-9) or correct a tilt. The design target in AIRCRAFT.md is a **thrust to weight ratio** of 2 to 1: all four motors at full throttle make at least twice the takeoff weight.

> full thrust needed per motor = 2 x takeoff weight / 4

At exactly 2 to 1, hover thrust is 50% of full thrust. That is where the "hover throttle 50% or less" target comes from.

**Energy.** A battery's label gives volts (V) and amp-hours (Ah). Multiply them for **watt-hours** (Wh), the energy stored:

> 14.8 V x 5.0 Ah = 74 Wh

MR-7 says land with 30% left, so 70% is usable: 51.8 Wh.

**Power** is how fast energy is used, in watts (W). A propeller and motor are rated by **grams per watt** (g/W): grams of thrust for each watt of electrical power. Then:

> hover power = takeoff weight / grams per watt + power for the electronics
>
> minutes to the reserve = 60 x usable Wh / hover power

Worked example with made-up round numbers: 2000 g at 8 g/W is 250 W. Add 9 W for electronics: 259 W. 51.8 Wh / 259 W = 0.2 hours = 12 minutes.

Two things make real numbers worse than the label. Grams per watt falls as a propeller works harder, so a heavier aircraft pays twice: more thrust, each gram costing more. And battery voltage sags under load.

**The weight budget** is a table with one line per part: an estimate first, then the measured weight. The total is the takeoff weight. The gap to the 2000 g limit is the **margin**. You spend margin on purpose, on the pod in Lesson 3, not by accident.

You do not yet know your motor's grams per watt or full thrust. Today you use an estimate. Lesson 2 measures both.

**Picture it.** Think of treading water. To keep your head up you must keep pushing water down, and you tire even though you go nowhere, just as a hover uses power without climbing. Your kick is the thrust, your stamina is the 74 Wh in the battery, the strength you save to swim back to the bank is the 30% reserve in MR-7, and how much push you get for your effort is the grams per watt. A swimmer who can kick twice as hard as floating needs has a thrust to weight ratio of 2 to 1, with the spare for climbing out or fighting a current. Where the picture breaks: water holds up nearly all of a swimmer, so the kick carries only a small part of the weight, while air holds up none of the aircraft and thrust must equal the whole takeoff weight.

## 3. Bench demo (20 min)

![Three stages: check the scale, weigh a part, run the budget](diagrams/l1-demo-weighing.svg)

**Stage 1: check the scale.**

1. Put the scale on a hard, level surface. Switch on and zero it.
2. Weigh the full water bottle. Write the reading. Take it off, wait for zero, weigh it again.
3. The two readings agree within 1 g. If they do not, move away from drafts, change the scale's batteries, and repeat. A scale you have not checked is an estimate.
4. Keep the bottle. Its weight is now known, and Lesson 2 uses it to calibrate the thrust stand.

**Stage 2: weigh one motor arm.**

1. Take one arm from the ARF kit with its motor and ESC. If the arms are already bolted in, weigh a loose spare part instead and do the arms in step 3 of the build task.
2. Weigh it. The budget has separate lines for motor and ESC, but they come as one assembly. Do not take it apart to weigh it. Write the assembly weight on the motor line and put 0 on the ESC line with a note. A budget records what you measured, grouped the way the aircraft is really built.
3. Compare with the estimate: 64 g + 20 g plus a share of the frame. Write the difference.

**Stage 3: run the arithmetic.**

1. Copy `code/weight_budget_template.csv` to `../build-record/parts/weight_budget.csv`.
2. Type your one measured weight into the `measured_g` column.
3. Run `python3 code/weight_budget.py ../build-record/parts/weight_budget.csv`.
4. Read the output. With nothing measured the template gives 1847 g, a margin of 153 g, 462 g of hover thrust per motor and 924 g of full thrust needed per motor. Check one line by hand: 1847 / 4 = 462.

## 4. Build task (35 min)

Build the weight budget for the survey aircraft.

1. Do the prediction in part 5 first. It takes two minutes and it is worthless after you have seen the numbers.
2. Weigh every loose part and type each weight into `measured_g`. Weigh small parts in a cup and subtract the cup. Weigh four props together and divide by four.
3. For parts already assembled, weigh the assembly and put the whole weight on one line, with 0 and a note on the lines it includes. Add lines if you need them. Nothing on the aircraft is left off: cable ties, the battery strap, labels, the Remote ID module with its own battery.
4. Weigh **both** battery packs. Use the heavier one in the budget.
5. Lines that do not exist yet keep their estimate: the payload pod (60 g target) and any harness not yet built. Mark them "not built" in the note column.
6. Run `weight_budget.py`. Then check its three key numbers by hand on paper: total, hover thrust per motor, and minutes to the reserve.
7. Look for published thrust data. Holybro does not appear to publish a thrust table for the kit's 2216 920 KV motor with the 1045 propeller. The nearest public data a search found is T-Motor's table for its own AIR2216 II KV920 with its 10 x 4.5 propeller at 16 V. That is a different maker's motor of the same size, so treat it as a rough guide only:

   | Throttle | Thrust | Power | Grams per watt |
   | --- | --- | --- | --- |
   | 30% | 210 g | 23 W | 9.1 |
   | 35% | 259 g | 30 W | 8.7 |
   | 40% | 309 g | 37 W | 8.5 |

   The table stops below your hover thrust, and grams per watt is falling as thrust rises. So the script's default of 7.0 g/W at hover is a guess on the careful side, and your thrust stand provides the real number in Lesson 2.
8. Read the MR-7 line of the output. With the template weights and 7.0 g/W the hover time to the reserve is about **11.3 minutes, under the 12 minutes MR-7 allows a flight to last**. Your measured weights will move this. Write down which of these you will do if Lesson 2 confirms it, and why:
   - cut weight (where?),
   - plan survey flights shorter than the hover time, with a number,
   - change MR-4 or MR-7 in MISSION.md, with the reason.

   Flying into the 30% reserve is not on the list.
9. Put the script's output and your hand check in `../build-record/parts/` next to the CSV.

**Definition of done**

- Every line in the budget is measured, or marked "not built" with its estimate. Measured lines make up 80% or more of the total (the script prints this).
- Total takeoff weight is 2000 g or less, and the margin in grams is written down.
- Hover thrust per motor, full thrust needed per motor, and hover minutes to the 30% reserve are each written down as a number, and your hand arithmetic matches the script within 1%.
- If the hover minutes are under 12, your chosen response is written in the build record.

## 5. Predict and explain (10 min)

Before step 2 of the build task, write down:

1. The total takeoff weight you expect, in grams.
2. Which single line is heaviest, and what share of the total it is.
3. How many minutes of hover the usable 51.8 Wh gives. Work it out from your predicted weight and 7.0 g/W.

Then weigh, run the script and compare. For each prediction that missed by more than 10%, say what you assumed that was wrong.

Paste [tutor/lesson-1.md](tutor/lesson-1.md) into an AI assistant, give it your predictions and results, and explain the chain from grams to minutes aloud or in writing.

## 6. Industry note (5 min)

Aircraft and spacecraft programs run **mass properties control**: a budget from the first day, a named owner, and a growth allowance on each line that shrinks as the part moves from estimate to drawing to weighed hardware. AIAA standard S-120A, Mass Properties Control for Space Systems, describes the practice publicly. The allowance exists because estimates are nearly always low.

One way to do it better: most budgets record a single number per line. Recording the scale, its check weight reading and a photo of the display with each line would make the budget auditable months later, when someone asks why the aircraft is 80 g heavier than the table. You have the photos. Link them.

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): total weight, margin, hover minutes, and the surprise of the day. One photo: all parts laid out beside the scale.
- Fill in the row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [MISSION.md](../MISSION.md) for MR-7, MR-8 and MR-9, and [AIRCRAFT.md](../AIRCRAFT.md) for the battery and the design targets.
- [T-Motor store, AIR2216 II page](https://store.tmotor.com/goods.php?id=1220): thrust rows quoted above. Read from search results only, the page itself was not opened. Listed in [TO-VERIFY.md](TO-VERIFY.md).
- [Holybro X500 V2 documentation](https://docs.holybro.com/drone-development-kit/px4-development-kit-x500v2): kit contents, 610 g frame weight, 2216 KV920 motors, 1045 propellers. Read 2026-12-06. It has no thrust table.
- AIAA S-120A, Mass Properties Control for Space Systems. Cited from memory, see TO-VERIFY.md.
