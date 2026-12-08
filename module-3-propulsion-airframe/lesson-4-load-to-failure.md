# Lesson 4: Loading a part to failure and comparing two ways of making it

**Goal:** break test coupons made three ways, compare strength per gram and how each one fails, and decide which payload pod flies the survey.

**Serves:** MR-8 (the lighter pod leaves more margin), MR-2 and MR-5 (the pod must hold the camera pointing down for every flight), MR-12 (a pod failure loses the data).

**You need:**

- The cured fiberglass plate, the printed tray and caps, the eight printed coupons, the drill template
- Fine-tooth hacksaw or rotary tool, sandpaper, a drill with 2.5 mm, 3 mm and 3.5 mm bits, a bowl of water
- Dust mask (N95 or FFP2), safety glasses, gloves, long sleeves
- Calipers, the 1 g scale, a marker
- Bend rig: two sturdy supports of equal height (two chairs, or two stacks of books on a bench edge), two round bars or thick dowels about 10 mm across, tape, a third bar or a big S-hook, a bucket of about 12 litres with a handle, string or a strap, a measuring jug, a tray or towel on the floor
- M3 screws and locknuts, M2.5 and M2 screws for the Pi and camera, spacers

> **Safety.** No battery is connected in this lesson. Cured fiberglass dust irritates skin, eyes and lungs: cut and sand it wet or outdoors, with mask, glasses, gloves and sleeves, and wipe up with a damp towel, not a brush. Coupons can snap suddenly and throw pieces: glasses on for every load test. The bucket drops when the coupon breaks: it hangs no more than 30 mm above the floor, and feet and hands stay out from under it.

## 1. On the job (3 min)

A team switches a bracket from machined aluminum to a printed part to save 40 g. The supplier's data sheet says the plastic is strong enough. But the data sheet number came from a molded test bar, not a print, and nobody tested a printed sample in the orientation used. The bracket was at a third of the data sheet strength. Breaking five small samples would have shown it in an afternoon.

## 2. Concept (12 min)

![Three-point bend and layer direction](diagrams/l4-three-point-bend.svg)

You cannot test the real pod to destruction and then fly it. So you test **coupons**: small, simple samples made from the same material, by the same process, at the same time as the part. What the coupons do, the part's material will do.

The test here is a **three-point bend**. The coupon rests on two supports a fixed distance apart, the **span**. A load pushes down in the middle. The top face is squeezed, the bottom face is stretched, and the stretch is greatest right under the load. You raise the load in small steps until the coupon fails, and record the load.

Three results matter, not one:

- **Failure load**: the weight on the coupon when it failed, in grams.
- **Strength per gram**: failure load divided by the coupon's own weight. An aircraft part has to earn its weight. A coupon that carries 6000 g and weighs 6 g scores 1000. One that carries 7000 g and weighs 10 g scores 700, and is the worse choice in the air.
- **Failure mode**: how it failed. A clean snap with no warning. A bend that stays bent. Layers peeling apart, called **delamination**. A part that sags and creaks before it lets go gives you an inspection chance. A part that snaps does not.

If coupons differ in size, compare **stress**, the load spread over the material. For a three-point bend the stress at the stretched face is:

> stress = 3 x load x span / (2 x width x thickness x thickness)

Use newtons and millimetres (1 kg of load is 9.8 newtons) and the answer is in megapascals (MPa). Thickness counts twice, so measure it carefully.

**Scatter.** Two coupons that look the same will not break at the same load. Industry breaks many and designs to a low value that nearly all samples beat, called an **allowable**. You will break two or three of each kind. That is enough to see large differences and not enough to trust small ones. If two kinds are within about 20% of each other, call it a tie and decide on other grounds.

A fair comparison changes one thing at a time: same span, same width, same loading steps, same person pouring.

**Picture it.** Lay a wooden board across two bricks and stand on the middle. The bricks are the supports, the gap between them is the span, your weight is the load, and the underside of the board is the stretched face where the break starts. Move the bricks further apart and the same board breaks under less weight, which is the span term on top of stress = 3 x load x span / (2 x width x thickness x thickness). A board twice as thick carries about four times the load at the same stress, which is thickness counting twice underneath. Where the picture breaks: the formula assumes one even material that fails at the stretched face, while a layered coupon can delaminate first, so the stress number is for comparing coupons and is not a full account of how they fail.

## 3. Bench demo (20 min)

Cut the coupons, then break one printed-flat coupon from start to finish.

![Bend rig stages](diagrams/l4-rig-stages.svg)

**Before stage 1: cut the plate (8 min).** Mask, glasses, gloves, sleeves. Check the kept mixing cup: the leftover is hard and not tacky. Peel the plate off. Measure thickness at four places and weigh the plate: check your Lesson 3 prediction. Mark the pod plate using the drill template, and three coupons of 120 x 20 mm, with their long side along the square weave. Cut wet, or outdoors. Sand the cut edges smooth: a nick in an edge starts a crack early. Wipe down. Label the coupons G1 to G3, the flat prints F1 to F4, the on-end prints U1 to U4.

**Stage 1: set up.**

1. Tape the two round bars across the gap between the supports, parallel, 100 mm apart center to center. Measure the span and write it.
2. Hang the empty bucket from the middle of a coupon with the third bar or hook across the coupon's full width, so the load is a line and not a point. Adjust the string so the bucket hangs 30 mm above the tray on the floor.
3. Weigh bucket, string and hook together. That is the starting load. Fill the jug to 250 mL and weigh it once to confirm the water is 250 g.
4. Measure and write coupon F1's width, thickness and weight.

**Stage 2: load in steps.**

1. Write your prediction for F1 (part 5).
2. Glasses on. Pour 250 mL into the bucket, steadily, without bumping it. Wait 10 seconds. Look at the coupon from the side and listen.
3. Repeat, keeping a tally of jugs. Note the load at which the coupon first visibly sags, and any noise.

**Stage 3: record.**

1. When it fails, stop. Failure load = starting load + jugs x 250 g. The true value lies between the last load it held and this one: write both.
2. Photograph the break before touching it. Write where it broke (under the load, or elsewhere) and how (snap, bend, layers apart).
3. Work out strength per gram. Enter the row in `../build-record/test-cards/coupon_tests.csv` with columns `id,kind,width_mm,thickness_mm,weight_g,span_mm,held_g,failed_g,failure_mode`.

## 4. Build task (35 min)

Compare the two ways of making the pod, decide, and fit the winner.

1. **Break the rest (20 min).** Test F2, then U1 and U2, then G1 and G2, by the same steps. To save time, start each one at half the load its kind is expected to hold, then go on in 250 mL steps. Predict each kind before its first coupon. Keep F3, F4, U3, U4 and G3 as spares for a bad test, or break them if time allows. Last, squeeze the spare fifth cap in a vise or pliers until a crack opens along a layer line, and stop there. Mark it with a dot of marker underneath and keep it: Build Session B uses it.
2. **Work out the table (5 min).** For each kind: average failure load, average weight, strength per gram, and the usual failure mode. Work out stress for one coupon of each kind with the formula, to compare materials on equal terms.

   | Kind | Avg failure load (g) | Avg weight (g) | Strength per gram | Stress (MPa) | Failure mode |
   | --- | --- | --- | --- | --- | --- |
   | Printed flat | | | | | |
   | Printed on end | | | | | |
   | Fiberglass | | | | | |

3. **Decide (5 min).** The pod carries the Pi, camera and BEC: about 130 g on four clamps. Your coupons almost certainly held twenty times that or more. So strength alone will not decide it. Write the decision in the build record against these, in this order:
   - Does either version put a load across printed layers anywhere? (Your on-end coupons show what that costs.)
   - Weight of the finished pod with fasteners, against the 60 g budget line and the MR-8 margin.
   - Failure mode: which gives warning?
   - Protection: the tray shields the Pi in a hard landing in a marsh. The plate does not.
   - Repeatability: could you make a second one the same?

   Printed version: the tray and four caps. Fiberglass version: the cut plate with the Pi, camera and BEC on spacers, hung from the rails on four printed `hanger` blocks and caps with long M3 screws. State which flies, and one sentence on what would change your mind.
4. **Fit the chosen pod (5 min).** Battery removed. Mount the Pi, camera and BEC. Route W2, W3 and W4 with no cable pulled tight and nothing rubbing on carbon. Clamp the pod to the rails so the gaps between caps and beams are even. Locknuts, witness marks. Check the lens is centered in its window and the window is clean. Weigh the complete pod and update the weight budget line.

**Definition of done**

- At least two coupons of each of the three kinds tested, each with a row in `coupon_tests.csv` holding dimensions, weight, span, the load held, the load at failure and the failure mode, plus a photo of each break.
- The comparison table is filled in, with strength per gram for all three kinds.
- The pod decision is written in the build record with its reasons, and the chosen pod is on the rails.
- The fitted pod's weight is measured and is in the weight budget. The new total is 2000 g or less.
- With the aircraft level on its landing gear, a small level or a phone's level app laid on the pod floor reads within 2 degrees of level in both directions, so the camera points straight down.

## 5. Predict and explain (10 min)

Before the first coupon of each kind, write the load in grams at which you expect it to fail, and the failure mode. Before any test, also rank the three kinds by strength per gram.

After the tests, mark each prediction. The printed-on-end result is the one most people get wrong: explain it. Then explain your pod decision to the tutor with [tutor/lesson-4.md](tutor/lesson-4.md), including what your few coupons cannot tell you.

## 6. Industry note (5 min)

Aerospace material strengths come from coupon programs: many samples, from several batches, tested to published methods, and reduced by statistics to **allowables** that almost every sample exceeds. CMH-17 describes how this is done for composites. Three-point bend tests have standard methods too: ASTM D790 for plastics and ASTM D7264 for composite laminates. Larger pieces are then tested in steps, from coupons to joints to whole assemblies, each step checking the one below.

One way to do it better: an allowable only covers the process that made the coupons, and printed parts vary with orientation, machine and settings more than most materials. Coupon data for printed parts is rarely shared with the settings that produced it. A small open table of coupon results with full print settings, orientation and failure photos, like the one you just made, is the kind of record that would let the next builder start from evidence.

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): the three strength-per-gram numbers, which pod flies, and why. One photo: all broken coupons laid out in order with their labels.
- Fill in the row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [MISSION.md](../MISSION.md) and [AIRCRAFT.md](../AIRCRAFT.md): the pod is made two ways and compared.
- ASTM D790 (flexural properties of plastics), ASTM D7264 (flexural properties of polymer matrix composites) and CMH-17: cited from memory as the public methods. This lesson's rig does not meet them. See [TO-VERIFY.md](TO-VERIFY.md).
- The bend stress formula is the standard result for a rectangular bar on two supports with a center load.
