# Space 2, Capstone 3: Design the ten motor rocket

**Capstone, design for gates 4 and 5.** You design two rockets on paper. First the **pathfinder**: your own two-stage rocket with a clustered booster, three or four motors in all. Then the **ten motor rocket**, chosen from several simulated configurations with a **written trade study**. Nothing is built today.

**Goal:** know exactly where a model rocket ends and a high power rocket begins, and what ten motors can be on the legal side of that line. Produce a pathfinder design with zero failed checks, three or more simulated ten motor candidates, and a one page trade study that a mentor has read.

**Serves:** CR-1 to CR-9 in [README.md](README.md). This session is where each gets its number.

**Gate check.** Gates 2 and 3 must be closed. You design the ten motor rocket now, and you may not build it until gate 4 closes in [Capstone 4](capstone-4-build-and-fly.md).

**You need:**

- Your `my-two-stage.json` and `my-cluster.json`, with their flight cards, fitted drag coefficients and your ignition record
- The motor packages or the maker's chart: **propellant mass and maximum liftoff weight for every motor type you might use**
- Laptop with this module's [code/](code/README.md) folder. OpenRocket from Lesson 3
- [templates/capstone-trade-study.md](templates/capstone-trade-study.md) and [templates/capstone-design-sheet.md](templates/capstone-design-sheet.md)

> **Safety check.** No motor is handled in this session. The limits in "Capstone rules" in [README.md](README.md) bind every design on your screen: certified commercial 18 mm motors of class A, B or C only, a model rocket by every limit, and a staging method that is in a maker's instructions. A design outside them is not a harder version of this project. It is a different project that this course does not teach.

## 1. On the job (3 min)

A launch vehicle team has to pick a configuration: two stages or three, how many engines on each. Everyone has a favorite. The chief engineer does not ask which is best. She asks for the criteria, in writing, with weights, **before** anyone runs a simulation, and then for each candidate's numbers against them, with the failed requirements listed first. The configuration that wins is often not the one with the highest performance. It is the one whose worst day is survivable. That document is a trade study, and you write one today.

## 2. Concept (12 min)

![Model rocket or high power](diagrams/c3-concept-limits.svg)

**The line.** Three numbers decide whether your rocket is a model rocket. From 14 CFR 101.22: **125 g of propellant or less** and **1,500 g or less at liftoff**. From the NAR Model Rocket Safety Code, rule 7: the same two, and **320 N s of total impulse or less**, every motor installed counted. Cross any one and it is a high power rocket: FAA Class 2, a certified flyer, a launch with FAA authorization. [README.md](README.md) has the full account.

**Ten motors.** Propellant is the limit that binds. Published figures for one C6 run from 10.8 g to 12.48 g. **Ten C6 motors are 108 g to 124.8 g: legal by 0.2 g on the larger figure.** Ten D12 motors are 211 g: high power, although their 168 N s is under 320. So the capstone uses 18 mm motors, mixes B with C to leave headroom, and **sums the propellant mass printed by the maker, not the course's**.

**Geometry is a requirement.** Direct staging lights a motor only from a **-0 motor directly beneath it**. So every stage's motor pattern must contain the pattern of the stage above. The textbook "6 + 3 + 1" fails this: one motor cannot sit over three.

**Loads.** A joint carries everything above it, accelerating. Read it aloud:

**F = m_above × (a + g) + D**

- **F** is the compression in the joint, in newtons.
- **m_above** is the mass of everything ahead of the joint, in kg.
- **a** is the rocket's acceleration and **g** is 9.81 m/s². On the pad a = 0 and the joint carries plain weight.
- **D** is drag, in newtons, counted in full to stay on the safe side.

Double the acceleration and the load nearly doubles. **Sanity check**, candidate A: 0.234 kg × (19.9 + 1) × 9.81 = 48 N, the weight of 4.9 kg, on a paper tube joint. Each motor's thrust ring carries that motor's peak thrust: 14.1 N for a C6.

**Picture it.** Stand in a lift holding a stack of boxes. When the lift starts upward the bottom box is squeezed harder: it carries every box above it, times **(a + g) / g**. The boxes above are **m_above**, the lift's surge is **a**, and the squeeze on the bottom box is **F**. A rocket at 20 g is a lift that makes each box weigh twenty-one times as much. Where the picture breaks: boxes in a lift are only squeezed straight down, while a rocket flying at an angle to the air also bends at its joints, and this equation has no bending in it.

## 3. Bench demo (20 min)

### Four candidates, one table

![Four candidates](diagrams/c3-bench-candidates.svg)

Four made-up ten motor candidates are in `code/data/stacks/`. **None is a design to build.** They show what the tools print and how configurations differ.

1. **Predict** (part 5, Prediction 1).
2. Run:

```
cd space-2-model-rockets/code
python3 tools/trade_study.py data/stacks/ten-a-7-3.json data/stacks/ten-b-8-1-1.json data/stacks/ten-c-5-3-1.json data/stacks/ten-d-6-3-1.json
```

3. Read the table. Part of it:

| | A: 7 + 3 | B: 8 + 1 + 1 | C: 5 + 3 + 1 | D: 6 + 3 + 1 |
| --- | --- | --- | --- | --- |
| Stages | 2 | 3 | 3 | 3 |
| Liftoff mass, g | 489 | 518 | 450 | 490 |
| Propellant by the files, g | 92.4 | 108.0 | 81.6 | 92.4 |
| Ideal gain, staged, m/s | 195 | 243 | 224 | 225 |
| Same motors in one burn, m/s | 170 | 191 | 161 | 169 |
| Peak altitude, m | 315 | 568 | 446 | 470 |
| Lowest thrust to weight | 6.6 | 2.2 | 3.4 | 3.1 |
| One booster motor out, tilt, degrees | 8 | 7 | 13 | 10 |
| All motors light, % (assumed 0.98 and 0.95) | 74.4 | 76.8 | 73.6 | 72.2 |
| Worst dead stage, J at impact | 164 | 330 | 173 | 198 |

4. **Three stages win on altitude, every time.** B reaches 568 m on the same ten motors that take A to 315 m. That is the rocket equation doing what Capstone 1 said.
5. Now read the findings under the table, and the price:
   - **B** lights correctly, but one C6 must lift two stages: thrust to weight 2.2. Its small second stage has no motor with an ejection charge, so it tumbles in above the 1.0 J limit. Its dead-stage case is 330 J.
   - **D**, the "6 + 3 + 1", fails `staging-plan`: the top motor has nothing beneath it. It can fly only by a staging method that is in a maker's instructions and has a named mentor's approval.
   - **C** stages correctly with **nine** motors, and fails only `drift`: too high for a 600 m field in a 4 m/s wind.
   - **A** fails nothing but the blanks.
6. Read the "all motors light" row. With assumed odds of 0.98 on the pad and 0.95 at each staging ignition, **about one flight in four has a motor that does not light**, whichever you pick. Run `tools/progression.py` to see what your own record supports.
7. All four needed nose weight to keep the full stack stable with that much motor mass in the tail: 45 g for A, 81 g for B. Print one sheet and find the "nose weight" line in the file:

```
python3 tools/stack_sheet.py data/stacks/ten-a-7-3.json
```

## 4. Build task (35 min, and several more sittings)

![The trade study, in order](diagrams/c3-build-trade-flow.svg)

### Step 1: criteria and weights, before any run (10 min)

Copy [templates/capstone-trade-study.md](templates/capstone-trade-study.md) to `build-record/drawings/s2-capstone-trade-study.md`. Fill in **section 1 only**, and write the time on it: your criteria, a weight for each adding to 100, and one sentence on why. The template suggests six: margin to the legal limits, chance that every motor lights, worst-case failure energy, peak altitude, number of pieces to recover, and build difficulty. Add or remove. **Do not run a ten motor simulation before this is written.**

### Step 2: the pathfinder (gate 4 design)

The pathfinder is the smallest rocket that has every feature of the big one: a clustered booster, staging, a booster with its own recovery.

1. Copy `data/stacks/example-pathfinder.json` to `data/stacks/my-pathfinder.json`. Three booster motors and one upper stage motor is the suggested size.
2. Decide every booster position, and write it on the design sheet:
   - **A -0 motor** directly under each upper stage motor. It lights that motor.
   - **A motor with a short delay** in every other position. Its ejection charge pushes out the booster's own streamer or parachute after the booster has dropped away.
   - **Never a -0 motor with nothing above it.** The check `open-booster` catches it.
3. Use your fitted drag coefficients as starting values, and your measured parachute Cd.
4. Run `stack_sheet.py` and iterate to **`Checks failed: 0`**. Then enter it in OpenRocket as a two-stage design and compare CG, CP and margin for **both** configurations.

### Step 3: three or more candidates for the ten

1. Write a stack file for each: **at least one two-stage and one three-stage, between 8 and 11 motors**. Start from the candidate files, and replace the made-up masses with masses you have weighed: your own tubes, rings, fins and motors.
2. For each, sum the propellant from the package figures:

```
python3 tools/cluster_report.py --motor C6-5 --count 10 --propellant-g YOUR-PACKAGE-FIGURE
```

   **Keep 10 g of headroom under 125 g.** Sources disagree by up to 1.7 g per motor, and that is 17 g across ten.
3. Run `trade_study.py` on all of them, with `--p-pad` and `--p-staging` set to **your own planning values** from `tools/progression.py`.

### Step 4: screen, score, choose, and test the choice

1. **Screen.** A candidate with a failed check is fixed or dropped. A `staging-plan` failure is dropped unless your mentor names a method from a maker's instructions and puts their name to it.
2. **Score** each survivor against each criterion, 1 to 5, with the number from the table beside each score.
3. **Choose**, and write the paragraph: what won, what you gave up, and what would change your mind.
4. **Sensitivity.** Double your heaviest weight and halve the next. If the winner changes, say so. That is a finding, not a failure.

### Step 5: mentor review

Give your mentor the trade study and the chosen design's sheet. Write down what they question. Put the file paths and their name in `rocketlab/my_capstone.py`.

### Definition of done

- Criteria and weights are written and timed **before** the first ten motor run.
- `my-pathfinder.json` prints **`Checks failed: 0`**, with every booster position's motor type and job written down, and an OpenRocket comparison for both configurations.
- **Three or more** candidates simulated with weighed masses and package propellant figures: **every one 125 g or less by the package, the chosen one with 10 g or more of headroom**, 320 N s or less, 1,500 g or less.
- The chosen design prints **`Checks failed: 0`**: margin **1.0 caliber or more in every configuration**, one-out tilt **30 degrees or less**, every upper motor lit from a -0 motor beneath it.
- The trade study is **one page**, has the sensitivity result, and a named mentor has read it.

```
LEARNER=1 python3 -m pytest -q tests/test_learner_capstone.py -k trade
```

## 5. Predict and explain (10 min)

**Prediction 1, before the table.** Rank the four candidates by peak altitude. Then name the one you expect to have the most failed checks.

**Prediction 2, before your own candidates.** Which requirement will be hardest to meet for a three-stage design? Write it down.

After:

1. Which candidate did your weights choose, and which would a pure altitude ranking have chosen? What is the difference worth to you, in your own words?
2. Take your chosen design and replace every motor with the next class up. Which limit do you cross first, and what would flying that rocket require?
3. How much nose weight did your chosen design need, and what did it cost in altitude? Where else could the stability have come from?

Then explain aloud why ten small motors can be a model rocket while ten of the next size cannot, and which limit decides it. Use the tutor prompt in [tutor/capstone-3.md](tutor/capstone-3.md).

## 6. Industry note (5 min)

A trade study is a standard systems engineering product: alternatives, criteria, weights, scores, and a sensitivity check on the weights. NASA's systems engineering handbook describes the general practice. What makes one useful is the order: criteria fixed before results are seen, and requirements applied as a screen before anything is scored, so a candidate that breaks a rule cannot win on points.

One way it could be better: weighted scores hide how sure each number is. Your "all motors light" row rests on an assumed probability, and your altitude row on a simulator with a known error from two earlier gates. A trade table should carry a column for how well each number is known. The template has one.

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): pathfinder margins in both configurations, candidates studied, the choice, propellant by the package and headroom, the mentor's name. One photo: the motor packages with the propellant figures readable.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [14 CFR 101.22, 101.25, 101.27 and 101.29](https://www.ecfr.gov/current/title-14/chapter-I/subchapter-F/part-101/subpart-C), read through the eCFR API on 2026-12-08
- NAR Model Rocket Safety Code, revision of August 2012, rule 7 and the launch site table, read in a reprint. Details in [TO-VERIFY.md](TO-VERIFY.md)
- [openrocket/motor-database](https://github.com/openrocket/motor-database): two C6 files, one giving 10.8 g of propellant and one 12.48 g, and the D12 file giving 21.1 g. Details in [code/data/motors/SOURCE.md](code/data/motors/SOURCE.md)
- [NASA Systems Engineering Handbook](https://www.nasa.gov/reference/systems-engineering-handbook/) (named as the general reference for trade studies. Its sections were not read for this module)
- The high power thresholds, and what certification allows, were read as web search summaries of nar.org only. See [TO-VERIFY.md](TO-VERIFY.md)

The four candidates are made up. Every number quoted for them comes from [code/](code/README.md) and is pinned by a test. The joint load equation is Newton's second law for the part above the joint. The 10 g headroom, the 30 degree limit and the 1.0 J limit are this course's choices, not standards.
