# Build Session A: Fault hunt, an inspection escape exercise

**Goal:** find out how many planted build defects your preflight inspection catches and how many escape, then improve the checklist.

**Mission requirements served:** all of them. The preflight inspection is the last gate before every survey flight in Module 6. MR-11 in particular: the checklist confirms the Remote ID module is charged and broadcasting.

**You need**

- The aircraft with Lesson 2 complete: every fastener torqued and striped, CG set
- Props fitted for the inspection (the checklist inspects them). **No battery connected at any time in this session**
- Laptop, USB cable, the saved parameter baseline from Module 4
- [templates/inspection-checklist.md](templates/inspection-checklist.md) Part A, copied to `build-record/inspections/YYYY-MM-DD-preflight-fault-hunt.md`
- Two red tags, an envelope, a die or `python3`, hex drivers, torque arm, stripe paint, phone camera

> **Safety check.** Do the power check in [SAFETY.md](../SAFETY.md) before connecting a battery. Props off.

In this session the battery is never connected, so line 1 of the power check is met a different way: props are on for inspection only, and the autopilot is powered from USB alone, which does not power the motors. If you need battery power for any reason, take the props off first.

## 1. On the job (3 min)

An "escape" is a defect that got past an inspection meant to catch it. Shops count escapes because the count measures the inspection, not the worker. A field team that has done the same preflight forty times is at the highest risk: the eye slides over what it expects to see. The only way to know what your checklist catches is to test it against defects you know are there.

## 2. Build task (70 min)

### The day before: plant the defects (15 min, not counted in the session)

Best: ask someone else to plant them from the list, following these rules, and seal the list in the envelope. Second best: plant them yourself by random draw and wait at least a day.

**Rules for planting**

- Battery disconnected and out of the room. Hang a red tag on the aircraft and one on the battery box: **DEFECTS PLANTED, DO NOT POWER, DO NOT FLY**.
- Plant 4 defects, drawn at random from the 8 below. Draw: `python3 -c "import random; print(sorted(random.sample(range(1,9),4)))"` or roll a die and re-roll repeats (use two dice for 7 and 8, or drop them).
- Then draw the location for each (which motor, which screw, which connector) the same way.
- Nothing is cut, bent or damaged. Every defect must be fully reversible.
- Never touch W1, the battery leads, the power distribution board or any soldered joint.
- Write each defect and its exact location on the list. Photograph each one. Seal the list and photos.

| # | Defect | How to plant it | How it is restored |
| --- | --- | --- | --- |
| 1 | Missing torque stripe | Wipe the stripe off one correctly torqued fastener with alcohol | Verify torque with the arm, re-stripe |
| 2 | Untorqued screw | Back one arm clamp or landing gear screw off half a turn. Leave its stripe broken or remove it | Re-torque to reference, re-stripe |
| 3 | Propeller not secure | Leave one propeller not fully locked, or its nut finger loose | Lock or tighten, check all four |
| 4 | Connector not latched | Pull one signal connector (W3, W6, W7 or W8) back until the latch is clear but the contacts still touch | Seat until the latch clicks, tug test |
| 5 | Wire rubbing an edge | Move one harness wire out of its tie so it rests on a carbon plate edge or near a prop arc | Re-route to the drawing, re-tie |
| 6 | Parameter changed from baseline | Over USB, change one parameter that does not affect arming, for example the fence radius or the RTL altitude, and write down old and new values | Reload the baseline file, compare |
| 7 | Battery strap or battery position | Leave the strap loose, or the battery 15 mm off its painted mark | Return to the mark, tighten strap |
| 8 | Remote ID module not ready | Leave it switched off, or loosen its mount | Switch on, confirm broadcast, secure |

### Session work plan

1. **Record your prediction (5 min).** See Predict and explain below. Do it first.
2. **Run the preflight inspection, Part A of the checklist, exactly as written (25 min).** Work at field pace with the checklist in hand. Do not hunt. Do what the checklist says and nothing more. For the parameter line, connect USB only and run the ground station's compare against the baseline file. Each time you find something, write it on the findings sheet with the checklist line that led you to it, photograph it, and **do not fix it yet**.
3. **Second pass, free search (10 min).** Now hunt for anything else, without the checklist. Record findings separately, marked "free search".
4. **Open the envelope and reconcile (10 min).** Make a table: each planted defect, caught by checklist (which line), caught by free search only, or escaped. Also list anything you found that was **not** planted. Those are real defects. Each gets an NCR.
5. **Restore and verify (10 min).** Restore every planted defect by the method in the table. Check each off against the sealed list, one by one, with a photo. Reload the parameter baseline and run the compare again: zero differences. Only when every line is checked off do the red tags come off. Write "all planted defects restored and verified" with the time and your initials.
6. **Improve the checklist (10 min).** For each escape and each catch made only by free search, ask why the checklist missed it: no line for it, a vague line ("check wiring"), a line that cannot be done in the field, or a line you skimmed. Rewrite or add lines. Each line should name the item, the action and what acceptable looks like ("each motor screw: stripe intact and aligned, 16 of 16"). Save the checklist as Rev B with a change note.

**Definition of done**

- A reconciliation table with three counts: caught by checklist, caught by free search only, escaped. The counts add up to the number planted.
- Every planted defect restored, verified against the sealed list and photographed. Parameter compare shows zero differences from baseline. Red tags removed and the removal recorded.
- Preflight checklist Rev B saved, with at least one changed line for every escape, or a written reason why no change is needed.
- An NCR raised for every real defect found.

## 3. Predict and explain (10 min)

Before step 2, write down:

1. How many of the 4 planted defects your checklist will catch.
2. Which of the 8 defect types you think is most likely to escape, and why.

After reconciliation, compare. Explain aloud why the escapes escaped: was it the checklist, the method or attention? There is no separate tutor prompt for this session. Use [tutor/lesson-2.md](tutor/lesson-2.md) and tell the tutor you are reviewing fault hunt results. Paste in the reconciliation table.

A catch rate from 4 defects is a very small sample. Lesson 4 covers what you can and cannot say from it. Run the hunt again before Module 6 with a new draw if you want a second data point.

## 4. Industry note (5 min)

Aviation maintenance treats inspection as a human task with a known miss rate. The FAA publishes human factors guidance for maintenance and inspection, and practices that follow from it include independent inspection of critical tasks (a second person who did not do the work), checklists written as specific observable items, and tracking escapes back to their cause. Tool control and foreign object checks exist because a visual inspection alone misses things.

**One way it could be better:** test the inspection itself on a schedule, by seeding known, harmless defects and measuring the catch rate, the way this session did. Some industries do this routinely for screening tasks. It is less common on the hangar floor, where inspection quality is mostly inferred from escapes found later.

## 5. Log entry (5 min)

- BUILD_LOG.md: one line (which defect escaped and what checklist change fixes it) and one photo.
- PROGRESS.md: the row for Module 5 Build Session A with planted, caught and escaped counts.

### Sources

- [FAA: Human Factors in Aviation Maintenance](https://www.faa.gov/about/initiatives/maintenance_hf). FAA landing page for its maintenance human factors material. Not opened directly by the author, see [TO-VERIFY.md](TO-VERIFY.md) item 18.
- [SAFETY.md](../SAFETY.md).
