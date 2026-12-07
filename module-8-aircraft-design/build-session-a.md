# Module 8, Build Session A: build a chuck glider and measure it

**Goal:** build a small balsa glider to your own sizing numbers, measure its glide ratio and speed, and find how far back its center of gravity can go before it stops flying.

**Serves:** this session checks the method behind every wing in the module. The lift equation, the drag polar and the static margin you will rely on for MR-7, MR-8 and MR-9 are tested here against something you can throw.

**You need:**

- From [parts.md](parts.md): two balsa sheets 1.5 mm thick, one balsa or basswood stick, glue, modelling clay, sandpaper
- Hobby knife with a fresh blade, cutting mat, steel ruler, pencil, masking tape, a strip of thin card, safety glasses
- The 1 g scale, the 5 m and 30 m tape measures, a phone that records video (slow motion if it has it), something to stand the phone on
- Laptop with this module's [`code/`](code/README.md) folder
- Calm air and 15 m of clear, short grass with nobody in front of you. A hall or gym is better if you have permission

> **Safety for this session.** No battery, no motor, no radio. Safety glasses on while you cut, and on anyone who stands down range while you throw. Cut along the steel ruler, away from the hand that holds it, in several light passes. Throw only with nobody ahead of you. Not at the marsh, not toward a road, water or parked cars.

**Is this a flight under the rules?** The glider is unpowered and uncontrolled, weighs a few tens of grams, and is thrown by hand to about head height. The course treats it as a toy, like the paper dart, and not as a Part 107 flight: no certificate, registration, Remote ID or flight check is used for it. What was read on 2026-12-07: Part 107 applies to "civil small unmanned aircraft systems" (14 CFR 107.1), and its definition of an unmanned aircraft is broad (14 CFR 107.3). **No FAA page was found that says whether a hand-thrown toy glider counts.** If you would rather not rest on the course's reading, the FAA's recreational flyers page lists the other route: fly only for personal enjoyment, take the free online TRUST test and carry the proof, follow a community-based organization's safety guidelines, keep the aircraft in sight, and register only if it weighs 250 g (0.55 lb) or more. Read that page yourself before you decide. Either way the throwing rules above apply.

## 1. On the job (3 min)

Before a new aircraft type is trusted, a flight test team measures what it really does and lays that beside what the designers predicted. The gaps are the point. A drag estimate that was 20% low on paper is found in a glide test, months before it would have shown up as a survey flight that came home with too little battery. Today you are designer, builder and flight test team for an aircraft that costs a few dollars to get wrong.

## 2. Build task (70 min)

### Step 1: size it (12 min)

![Glider plan](diagrams/bsa-glider-plan.svg)

1. Weigh one whole balsa sheet. Measure its length and width. Grams per square meter = grams / (length x width in meters). Weigh the stick too.
2. Choose a wing that fits the sheet: the chord can be no wider than the sheet, and the grain must run along the span. A chord of 60 mm to 75 mm and an aspect ratio near 5 is a good start.
3. Guess the finished mass: wing, tail and stick from their sizes, 1 g of glue, and nose clay of about a third of the total. You will weigh the real thing in step 4.
4. Run the sizer with your guess. The example is for a 14 g glider:

```
cd module-8-aircraft-design/code
python3 tools/size_wing.py --mass-g 14 --stall 3.6 --cl-max 0.7 --aspect 5 --cruise 4.7 --tail-arm 0.21 \
    --vh 0.6 --vv 0.04 --cd0 0.04 --e 0.7 --tail-aspect 3
```

   Change `--stall` until the wing area is the wing you chose. Then set `--cruise` so the cruise CL is between 0.3 and 0.5. NASA's low Reynolds number survey reports that hand-launched glider models only work at lift coefficients of 0.5 or less. CL max 0.7 and CD0 0.04 are course guesses for a flat balsa wing. Today's measurements replace them.
5. **Predict** (part 3) and write the predictions down now.
6. Write letters A to G on the plan: wing span, chord, tailplane span and chord, tail arm, fin area, balance point. Copy `designs/templates/glider.json` to `designs/my_glider.json` and enter the wing, tail and speed numbers. Leave the masses and `cg_aft_of_le_m` for step 4.

### Step 2: cut (12 min)

1. Mark out on the balsa in pencil: two wing halves, the tailplane, the fin. Grain along the span on all of them.
2. Cut along the steel ruler with light passes. Balsa splits if you press.
3. Sand each leading edge round and each trailing edge thinner, with the sandpaper on a flat block. Do not sand the size away: check span and chord against the plan, within 2 mm.
4. Cut the stick to length: about one chord and a half ahead of the wing's leading edge for the nose, and long enough behind for the tail arm.
5. Cut a card tab about 10 mm x 30 mm for the trim tab.

### Step 3: glue (10 min)

1. Join the wing halves. Lay one half flat on the bench and prop the tip of the other about 50 mm up, so that when the wing sits level each tip is about 25 mm above the center. Glue the joint and hold it until it grips. This upward angle is the **dihedral**. Lesson 3 explains what it does.
2. Glue the wing flat on top of the stick, square to it, at the position on your plan.
3. Glue the tailplane on top of the stick and the fin upright on the tailplane, both square. Sight from the nose: the tailplane must be parallel to the wing's center.
4. Tape the card tab under the tailplane's trailing edge so half of it sticks out behind. Bend it up 1 mm to 2 mm.

If you use white or wood glue, this step was done yesterday and the glider is dry now.

### Step 4: weigh, balance and record (8 min)

1. Weigh the bare glider. Press the clay on the nose and move it until the glider balances, on the edge of the steel ruler, at balance point G from your plan (the position for a 10% static margin).
2. Weigh the finished glider. A 1 g scale is coarse for this: weigh it three times, turning it round each time, and note the readings. Expect about 1 g of doubt, which is about 4% on speed.
3. Enter the masses and the balance point in `designs/my_glider.json` and run:

```
python3 tools/check_sheet.py designs/my_glider.json
```

   C3 compares your stated stall speed with the one that follows from the real weight. Update the stated value if the weight moved.

### Step 5: trim, then ten throws at the design balance point (13 min)

![Glide test layout](diagrams/bsa-glide-test.svg)

1. Lay the 30 m tape on the grass in the direction you will throw. Stand the phone side on, far enough back to see the whole flight. Note its frames per second.
2. Measure your release height: hold the glider as you will throw it and have the tape read from the ground to the wing. Write it down.
3. Trim first. Throw gently and level, at about your predicted glide speed. If it dives, bend the tab up a little. If it rears up and falls (a stall), bend it down a little, or throw more gently. Stop adjusting when it settles into a straight, steady descent.
4. Now ten throws for the record, in turn in both directions along the tape if there is any air movement. For each, log a row in `code/my_throws.csv`:

```
cg_mm,release_height_m,distance_m,time_s,note
24,1.60,8.9,1.85,
```

   `distance_m` is from below the release point to the first touch. `time_s` is the frame count from release to touch, divided by the frames per second. A throw that climbed first, turned, or hit something gets a note starting with `bad`. Decide that when it lands, before you look at the number.

### Step 6: the center of gravity sweep (12 min)

1. From the checker's output take the neutral point in millimeters aft of the leading edge. Mark four stations on the wing: the neutral point less 20% of the chord, less 10% (where you are now), the neutral point itself, and the neutral point plus 10% of the chord.
2. For each station in order from nose-heavy to tail-heavy: move the clay back along the stick, or pinch some off the nose and press it on behind the wing, until the glider balances on that mark. **Use the same clay, so the weight does not change.** Retrim with the tab, at most five trim throws. Then six throws for the record, logged with that station's `cg_mm`.
3. At each station write one word for how it behaved: dives, steady, hunts (nose rising and falling in waves), or will not fly. Note how much tab it needed.
4. Stop at the first station where six throws give fewer than three steady glides.

### Step 7: reduce the data (3 min)

```
python3 tools/glide_test.py my_throws.csv --mass-g YOUR_MASS --area YOUR_AREA --span YOUR_SPAN
```

Save the output and `my_throws.csv` in `build-record/test-cards/m8-glide-test.md`. Put the measured CD0 from the design balance point into `designs/my_glider.json` in place of the 0.04 guess.

### Definition of done

- Span and chord are **within 2 mm** of your plan, and the finished weight is recorded as three scale readings.
- **Ten or more good throws** at the design balance point, with the median glide ratio, its lowest and highest value, and the median speed.
- A sweep of **four stations** (or fewer if it stopped flying), each with its `cg_mm`, its one word and its tab setting.
- **The last station with a steady glide, in millimeters aft of the leading edge and as a percent of the chord.** This is your measured aft limit. Lesson 3 compares it with the computed neutral point.
- CD0 worked back from your own glide ratio, written on the sheet.

## 3. Predict and explain (10 min)

Before step 5 you wrote down:

1. The glide ratio at the design balance point. The sizer's "L/D in cruise" is the paper answer.
2. The glide speed in m/s.
3. The station at which it will stop flying steadily.
4. As the balance point moves back, will it need more up tab or less?

Put predicted and measured side by side. Where the glide ratio missed, work out which was wrong, CD0 or the speed you actually threw at. Then explain to the tutor what moving the balance point did and why. Use [tutor/lesson-2.md](tutor/lesson-2.md) and tell the tutor you are reporting Build Session A.

## 4. Industry note (5 min)

A glider's performance curve, its polar, comes "either from theoretical calculations or by measurement of the sink rate at different speeds", in the words of the FAA's Glider Flying Handbook. Flight test teams fly the measurement to a **test card** written beforehand: the condition to hold, what to record, and what makes a run invalid. Only runs that meet the card are reduced.

One way it could be better: the rule for throwing out a bad run is often applied after the data is plotted, when a point looks wrong. That lets the tester's expectation shape the result. You marked each throw good or bad when it landed, before you saw its number. Keep that order, and keep the bad throws in the file with their notes, so that a reader can see how many there were.

## 5. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): weight, glide ratio predicted and measured, glide speed, and the last steady station. One photo: the glider balanced on the ruler edge at the design balance point.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [Carmichael, Low Reynolds Number Airfoil Survey, Volume 1, NASA CR-165803, 1981](https://ntrs.nasa.gov/citations/19820006186) (hand-launched glider models operate at lift coefficients of 0.5 or less, and trimming them higher separates the flow). Read 2026-12-07.
- [FAA Glider Flying Handbook, chapter 5](https://www.faa.gov/regulations_policies/handbooks_manuals/aviation/glider_handbook/gfh_chapter_5.pdf) (polars from calculation or from measured sink rate) and [chapter 3](https://www.faa.gov/regulations_policies/handbooks_manuals/aviation/glider_handbook/gfh_chapter_3.pdf) (glide ratio, dihedral and lateral stability). Read 2026-12-07.
- [14 CFR 107.1 and 107.3](https://www.ecfr.gov/current/title-14/part-107/subpart-A) (applicability of Part 107 and its definitions). Read through the eCFR API, Title 14 as amended through 2026-11-23.
- [FAA: Recreational Flyers and Community-Based Organizations](https://www.faa.gov/uas/recreational_flyers) (rules for recreational flying, registration at 250 g or more, TRUST). Read 2026-12-07.
- [FAA: The Recreational UAS Safety Test (TRUST)](https://www.faa.gov/uas/recreational_flyers/knowledge_test_updates). Page opened 2026-12-07.

What was confirmed on 2026-12-07 and what is still open are in [TO-VERIFY.md](TO-VERIFY.md). Still open: whether the FAA regards a hand-thrown toy glider as an unmanned aircraft at all, and the balsa prices in [parts.md](parts.md).
