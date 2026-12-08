# Lesson 3: Structures: composite layup, 3D-printed parts, fasteners and adhesives

**Goal:** understand how load travels through the frame, lay up a fiberglass plate, and design and start printing the payload pod that carries the camera for the survey.

**Serves:** MR-2 and MR-5 (the camera must point straight down and stay there), MR-6 (the Pi must survive the flight to log positions), MR-8 (the pod spends weight margin).

**You need:**

- The assembled airframe from Build Session A, battery removed
- Raspberry Pi 4, Camera Module 3 with its cable (W4), the BEC, calipers or a steel ruler
- Laptop with OpenSCAD and a slicer, access to the 3D printer, filament
- Fiberglass and epoxy kit: woven glass cloth, resin, hardener
- A sheet of glass or a smooth flat board about 300 x 250 mm, car wax or plastic film (a cut-open freezer bag) and tape, a second flat board, 2 kg of weight
- Scissors, two mixing cups, stirring sticks, a plastic card as a squeegee, paper towels, the 1 g scale
- Nitrile gloves (several pairs), safety glasses, old long sleeves, a window open or a fan moving air out
- Two M3 screws with locknuts, thread locker, hex drivers

> **Resin safety.** No battery is connected in this lesson. Epoxy resin and hardener irritate skin, and repeated skin contact can cause an allergy that does not go away. Gloves and glasses on before the bottles are opened. Moving air. Change gloves if resin gets on them. Never clean skin with solvent: soap and water. Read the safety data sheet for your kit before you open it. Mixed resin left deep in a cup can heat up enough to smoke: mix small batches and set the used cup outdoors on something that does not burn.

## 1. On the job (3 min)

A camera bracket on a survey aircraft cracks on the third flight and the camera tilts five degrees. Nobody notices until the photos will not stitch. The bracket was printed standing up, so the flight loads pulled its layers apart. Printed flat it would have lasted the life of the aircraft. The person who chose the orientation needed to know which way the load ran.

## 2. Concept (12 min)

![Load paths in the frame](diagrams/l3-load-paths.svg)

A **load path** is the route a force takes through the structure. In hover, thrust pushes up at four motor mounts and weight pulls down near the center. Each arm carries its motor's thrust inward, bending like a diving board. Bending is largest where the arm meets the plates, so that joint matters most.

**Why tubes.** When a beam bends, one face is stretched (tension) and the other squeezed (compression). The middle does little. A tube puts all its material far from the middle, so it is stiff for its weight. **Carbon fiber** is stiff, strong fibers set in hardened resin. It is very strong along the fibers and weak when crushed across them, which is why you do not overtighten a clamp on a carbon tube. It also conducts electricity: a chafed wire against carbon is a short circuit.

**Composites** in general are fibers plus a resin that holds them in place. Fiberglass is glass cloth in epoxy. The fibers carry load, the resin shares it between them. Strength depends on fiber direction and on the ratio of resin to cloth. Too much resin adds weight and no strength. A **wet layup** means you wet the cloth with mixed resin by hand, layer by layer.

**Printed parts** are built in layers. Plastic within a layer is continuous. Between layers it is only fused. A printed part is clearly weaker when the load pulls layers apart. Choose the print orientation so the main load runs along the layers.

**Fasteners.**

- An M3 screw is 3 mm across the thread. **Thread engagement** is how much thread is inside the nut or tapped hole. A common rule of thumb is at least one screw diameter in steel and one and a half or more in aluminum or plastic.
- A screw holds by stretching slightly and clamping the parts together. Vibration can back it out. A **locknut** has a nylon ring that grips the thread. **Thread locker** is a liquid that hardens in a metal-to-metal thread. Use one or the other. Keep thread locker off plastic parts: it can crack some plastics.
- A screw into a hole it cuts in a printed part holds for a few assemblies, then strips.
- Too long is a fault too: a screw that bottoms out or pokes through can clamp nothing, or damage what is behind it.

**Picture it.** Hold a plastic ruler flat over the edge of a table with one hand and press down on the free end. The ruler is an arm, your hand on the table is the center plates, your finger is the motor's thrust, and the bend is sharpest at the table edge, where the arm meets the plates. Now turn the ruler on its edge and press again: the same plastic barely moves, because its material now sits far above and below the middle of the bend. A tube does that in every direction at once, with its wall as the far material and the hollow as the middle that does little. Where the picture breaks: the ruler's plastic is equally strong in every direction, while carbon fiber is strong along the fibers and weak when crushed across them, so a tube that shrugs off bending can still crack under a clamp.

## 3. Bench demo (20 min)

Lay up one fiberglass plate, 220 x 160 mm, six layers. It becomes the fiberglass version of the pod and the test coupons for Lesson 4.

![Layup stages and the stack](diagrams/l3-layup-stages.svg)

**Stage 1: prepare (6 min).**

1. Gloves, glasses, moving air.
2. Wax the glass sheet, or tape plastic film flat over it. Epoxy sticks to nearly everything else. This is the **release** surface.
3. Cut six pieces of cloth 220 x 160 mm. Cut three with the weave square to the edges and three with the weave at 45 degrees. Handle them gently: the weave pulls out of shape.
4. Weigh the six pieces together. Write the weight. Plan a resin batch of about 1.2 times that weight, and not less than 50 g in total, so that a 1 g scale error stays a small share of the mix.

**Stage 2: wet out (10 min).**

1. Read the mixing ratio on your kit's label. It is given by weight or by volume: use the one stated, and do not round it. Weigh resin, then hardener, into one cup. Write both weights.
2. Stir for two full minutes, scraping the sides and bottom. Pour into the second cup and stir again. Unmixed resin never hardens.
3. Spread a thin coat on the release surface. Lay the first square-weave piece. Pour a little resin on it and work it through with the card until the cloth turns from white to clear, with no dry white patches and no puddles.
4. Add the layers one at a time, alternating square and 45 degree weave. Squeegee each one. The plate should look evenly wet, not glossy with spare resin.

**Stage 3: press and cure (4 min).**

1. Lay plastic film on top, then the flat board, then the 2 kg weight. Resin will squeeze out at the edges: paper towel under the glass.
2. Write the time, the room temperature and the cure time from the label. Leave the plate for the full cure time. Cold rooms slow the cure.
3. Keep the mixing cup with its leftover resin next to the plate. It is your cure check: when the leftover is hard and not tacky, the plate is too. Put the cup outdoors for its first hour.
4. Gloves off inside out. Wash hands.

## 4. Build task (35 min)

Design the payload pod for the reed survey and start it printing. The pod hangs under the frame on the two 10 mm rails, holds the Pi, the BEC and the camera, and keeps the lens looking straight down through a window.

![Pod cross-section and parameter names](diagrams/l3-pod-section.svg)

1. **Measure the frame (6 min).** With calipers measure the outside diameter of a rail, and the center-to-center spacing of the two rails (measure outside to outside, then subtract one diameter). Measure the free length of rail where the pod can sit, and the height from the rails down to the bench with the aircraft on its landing gear. Holybro's page gives the rails as 10 mm across and 250 mm long but not their spacing, so the file's spacing value is a placeholder until you measure.
2. **Measure the payload (6 min).** Pi board length, width and hole spacing. Camera board hole spacing, and where the lens center sits relative to the nearer row of holes. BEC length, width and height. Raspberry Pi publishes mechanical drawings for both boards: check your measurements against them. The Pi hole pattern in the file (58 x 49 mm, M2.5, 3.5 mm from the edge) matches Raspberry Pi's HAT mechanical drawing. The camera holes (21 x 12.5 mm) were not checked against a drawing, so the drill template in step 4 is the check.
3. **Edit the design (6 min).** Open [`cad/payload_pod.scad`](cad/payload_pod.scad) in OpenSCAD. Change every value marked MEASURE. Press F5 to preview. Read the console: it prints the outside size and the clamp screw length. Check the pod fits the free rail length and leaves at least 40 mm between its floor and the bench.
4. **Print the drill template (5 min to start).** Set `part = "drill_template"`, render (F6), export the STL, slice and print. It is 1.2 mm thick and takes minutes. Lay the Pi, camera and BEC on it. Every hole lines up, or you fix the numbers and print it again. Keep the template: it is also the cutting and drilling pattern for the fiberglass plate.
5. **Decide the print orientation (3 min).** The tray prints open side up, floor on the bed, with no supports: the clamp beams are sloped underneath for this. The four caps print flat side down. For each, say which way the layers run and which way the load pulls. The clamp screws squeeze the caps across their layers, which is the strong way.
6. **Start the print (4 min).** Export `tray`, five of `cap` (four to use and one spare that Lesson 4 cracks on purpose), and the test coupons for Lesson 4: four of `coupon` lying flat and four standing on end, with a brim so they do not fall over. Use the same filament and settings for everything, and print the coupons solid (100% infill). Write the material, layer height, wall count, infill and nozzle temperature in the build record.
7. **Fastener practice on a real joint (5 min).** While the printer runs: take two M3 screws and locknuts. Measure a screw's length under the head. Add up what it must pass through at a pod clamp: cap, gap, beam. Confirm that at least two full threads show past the nylon ring when tight. Fit one on a scrap, tighten until snug, and mark it with a paint stripe. Now find one metal-to-metal joint on the airframe with no locknut (the landing gear screws are a likely place), remove one screw, add a small drop of thread locker and refit it. Mark it. Add both to the build record.

**Definition of done**

- The fiberglass plate is under its weight with resin weights, mix time and cure time written down, and no dry white patches visible at the edges.
- Rail spacing, rail diameter and all payload dimensions are measured, written in the build record, and typed into `payload_pod.scad`.
- The printed drill template matches the Pi, camera and BEC: all mounting holes line up within 0.5 mm.
- The tray, five caps and eight printed coupons are printing or queued, with print settings recorded.
- Target weight for the printed pod with its screws: 60 g or less, the line in your weight budget. Write the slicer's weight estimate next to it.

## 5. Predict and explain (10 min)

Write down before you measure:

1. The cured plate's thickness in mm and its weight in grams (you know the cloth weight and the resin weight).
2. The printed tray's weight, before you look at the slicer's estimate.
3. Where the tray would crack first if you pulled the pod straight down off the rails, and why there.

Check 2 against the slicer today. Check 1 at the start of Lesson 4, when the plate has cured. Explain the load path from the camera to the motors with [tutor/lesson-3.md](tutor/lesson-3.md).

## 6. Industry note (5 min)

A composite part's strength is made during cure, and it cannot be measured afterwards without breaking the part. So shops that build composite aircraft structure control the **process** and record it: resin batch and expiry date, mix ratio by weight, room temperature and humidity, cure time and temperature. Many also cure a small test panel beside each part and break it, as proof that this batch cured properly. FAA Advisory Circular 21-26A, Quality System for the Manufacture of Composite Structures, and the Composite Materials Handbook (CMH-17) describe this publicly.

One way to do it better: much of that record is still written by hand after the step. A scale that logs the two weights and a cheap temperature logger left beside the part would record the cure as it happened. Your kept mixing cup is the low-cost version of the test panel. A stronger version: cut one coupon from this plate's edge and break it in Lesson 4 before trusting the plate.

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): the measured rail spacing, the resin weights, and what did not fit on the first drill template. One photo: the wet plate before the top film goes on.
- Fill in the row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [Raspberry Pi 4 Model B mechanical drawing](https://datasheets.raspberrypi.com/rpi4/raspberry-pi-4-mechanical-drawing.pdf) and [Camera Module 3 mechanical drawing](https://datasheets.raspberrypi.com/camera/camera-module-3-standard-mechanical-drawing.pdf): the drawings to check your measurements against. Neither file could be opened when this lesson was written, see [TO-VERIFY.md](TO-VERIFY.md).
- [Raspberry Pi camera documentation](https://www.raspberrypi.com/documentation/accessories/camera.html): its source file says Camera Module 3 keeps the board dimensions and mounting hole positions of Camera Module 2, and gives the size as about 25 x 24 x 11.5 mm. Read 2026-12-06 at https://github.com/raspberrypi/documentation/tree/develop/documentation/asciidoc/accessories/camera. The Pi hole pattern is from https://github.com/raspberrypi/hats/blob/master/hat-board-mechanical.pdf.
- [Holybro X500 V2 documentation](https://docs.holybro.com/drone-development-kit/px4-development-kit-x500v2): two 10 mm rails 250 mm long, a platform board with mounting holes for a Raspberry Pi 4, 215 mm landing gear height. Read 2026-12-06. Rail spacing is not given, see TO-VERIFY.md.
- [PX4 guide: Holybro X500 V2 with Pixhawk 6C](https://docs.px4.io/main/en/frames_multicopter/holybro_x500v2_pixhawk6c.html): rails, hangers and platform board assembly. Checked against the page source.
- [OpenSCAD](https://openscad.org/): the program for the pod file. The file compiles in OpenSCAD 2021.01 with its placeholder dimensions. It has not been printed.
- FAA AC 21-26A, Quality Control for the Manufacture of Composite Structures: title confirmed on faa.gov 2026-12-06. CMH-17: cited from memory, see TO-VERIFY.md.
