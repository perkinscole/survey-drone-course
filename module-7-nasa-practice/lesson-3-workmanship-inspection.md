# Module 7, Lesson 3: Inspecting your harness against a workmanship standard

**Goal:** inspect a cable you built the way a trained inspector would, against written accept and reject criteria, and record findings someone else could act on.

**Mission requirements served:** MR-6 (the position stamp depends on W3), MR-9 (the pilot's link depends on W8), MR-7 (payload power on W2 comes off the flight battery).

**You need**

- The aircraft, **battery removed from the airframe**
- Your Module 1 harness drawing and wire list, current revision
- A 10x loupe or a USB microscope, a bright lamp, a white card
- Spare terminals, wire and the crimp tool you used in Module 1, for sample crimps
- The thrust stand load cell, HX711 and Pico from Module 3, a bench clamp, locking pliers
- Safety glasses
- `templates/harness-inspection-findings.md`
- The standard, downloaded and open (see Sources). It is a free PDF of 113 pages

No battery is connected in this lesson. The Pico is powered from the laptop's USB port only.

## 1. On the job (3 min)

A survey aircraft comes back from a season with an intermittent telemetry dropout nobody can reproduce on the bench. A technician with a loupe and a checklist finds it in ten minutes: one crimp where the insulation was caught under the conductor crimp, holding by three strands. It had passed a continuity check every time. Meters find open circuits. Inspection against criteria finds the joints that are about to become one.

## 2. Concept (12 min)

A **workmanship standard** says what a correctly made joint or cable looks like, feature by feature, so that two inspectors reach the same verdict. NASA's is **NASA-STD-8739.4**, the Workmanship Standard for Crimping, Interconnecting Cables, Harnesses, and Wiring. The current issue is Revision A with Change 4, approved 2016-06-30, changed 2022-04-13, listed as active. NASA also accepts an industry standard in its place: NASA-STD-8739.6B says a supplier uses either NASA-STD-8739.4 or IPC/WHMA-A-620C-S, the Space Applications addendum to IPC/WHMA-A-620C. The NASA document is free. The IPC one is sold. [TO-VERIFY.md](TO-VERIFY.md) records the check.

**Reading a criterion.** Each requirement in the standard is a "shall" statement about one feature, and a good one has three parts:

- the **feature** (for example, the conductor inside a crimp barrel),
- the **condition** you can see or measure (strands visible at the inspection point, or a gap between two limits),
- the **verdict**: meeting it is accept, anything else is reject.

There is no "looks fine". If the feature is outside the stated condition it is a finding, even when the cable works. The accept and reject lists are in section 20.5. Section 6.4.2 sets the magnification: between 4X and 10X.

**Scope, stated honestly.** The standard was written for spaceflight hardware built with qualified contacts, tools and wire. JST-GH connectors, XT60 connectors, Pi header sockets and a blade fuse holder are hobby and commercial parts. They are **outside what the standard covers**. Its crimp rules are written for contacts with a closed barrel and an inspection hole, and NASA-STD-8739.6B lists stamped, open-barrel crimps as a nonstandard type for NASA harnesses. The solder joints on W2 fall under a different standard, IPC J-STD-001GS. You cannot certify this harness to NASA-STD-8739.4 and you should never say you did.

What transfers is the method and the criteria that are about physics, not about a part number:

![An open-barrel crimp and the features an inspector checks](diagrams/crimp-anatomy.svg)

- crimp deformation, conductor visibility, insulation position and insulation support (C1 to C4 on the diagram),
- strain relief, bend radius, tie spacing, chafe protection and labeling along the cable (C5 to C9 on the findings sheet).

The discipline is to write which criterion you used, where in the standard you read it, and whether it transfers.

**Picture it.** Think of a tire check at a vehicle inspection station. The feature is the tread, the condition is a groove depth read off a gauge against a printed limit, and the verdict is pass or fail, so two inspectors with the same gauge agree. A tire below the limit fails even if the car still stops well today, just as a crimp outside the stated condition is a finding even when the cable works. Now use the same gauge on a bicycle tire: the method still works (name the feature, measure it, compare it with a written limit, record it), but the limit was set for car tires and you cannot put a car inspection sticker on the bicycle, which is where your JST-GH and XT60 crimps stand under NASA-STD-8739.4. Where the picture breaks: tread depth is one number, while most crimp criteria are judged by eye at 4X to 10X magnification, so the wording of the criterion has to do the work that the gauge does for the tire.

## 3. Bench demo (20 min)

Make one good crimp and one deliberately bad one, inspect both, then pull both. Use the same terminal type, wire and tool you used on W3.

### Stage 1: inspect two sample crimps (10 min)

![Inspection setup with a sample crimp, angled light and magnifier](diagrams/demo-stage-1-inspection-setup.svg)

1. Cut two 150 mm lengths of the W3 wire. Strip both as you did in Module 1.
2. Sample A: crimp it as well as you can.
3. Sample B: make one known defect. Push the wire in too far so insulation sits under the conductor crimp.
4. Set up the white card, the lamp low to one side, and the loupe or microscope. Write the magnification on the findings sheet.
5. Predict in writing, before looking: which of C1 to C4 will Sample B fail, and will Sample A pass all four?
6. Inspect each sample from four sides in the order on the diagram: contact end, conductor crimp, gap, insulation grip.
7. For each of C1 to C4 write accept or reject for each sample. Photograph both through the magnifier.

Most people find a second defect on Sample B they did not intend, and one on Sample A they did not expect. Record both.

### Stage 2: pull both samples (10 min)

![Pull test of a sample crimp on the load cell](diagrams/demo-stage-2-pull-test.svg)

1. Safety glasses on.
2. Clamp the thrust stand load cell to the bench so its loading end is free. Connect the HX711 and Pico as in Module 3 and start your Module 3 reading script. Zero it.
3. Grip Sample A's terminal in the locking pliers, hooked to the load cell. Hold the wire 100 mm back from the terminal.
4. Predict in writing: which sample fails at lower force, and how will each fail (wire pulls out of the crimp, wire breaks, terminal deforms)?
5. Pull slowly and steadily along the wire's axis, over about 5 seconds, until it fails or the reading reaches 45 N. The load cell's limit is 5 kg, about 49 N. Record the peak. If your script reads grams, multiply by 0.0098 to get newtons.
6. Repeat with Sample B.
7. Enter both in the pull test table of the findings sheet, with how each failed.

The acceptance number comes from Table 12-1 of the standard, "Crimp Tensile Strength", the minimum for copper wire by size. Read the gauge printed on your wire's insulation or on its reel label, then take the row:

| Wire size (AWG) | Minimum pull (N) |
| --- | --- |
| 28 | 22 |
| 26 | 36 |
| 24 | 36 |
| 22 | 57 |
| 20 | 92 |
| 18 | 142 |

Write the number and "Table 12-1, NASA-STD-8739.4A Change 4" on the sheet. For a size the table does not list, such as 30 AWG, clause 12.3.5.c(4) asks for 60 percent of the wire's own tensile strength from the wire maker's data sheet. If you have no data sheet, use the terminal maker's published figure, and say which you used. The 22 AWG number and above are beyond the 45 N you can pull here. Write "not verifiable on this load cell" for those.

Your hand pull is not the standard's test. Clause 12.3.5.c calls for a tensile tester moving at 25.4 mm per minute. A faster hand pull can read differently, so say on the sheet that the pull was by hand.

## 4. Build task (35 min)

A formal inspection of **W3**, the MAVLink cable from Pixhawk TELEM2 to the Pi header. W2 and W8 follow in Build Session 3A.

1. Copy `templates/harness-inspection-findings.md` to `build-record/inspections/harness-inspection-YYYY-MM-DD.md`. Fill the inspection record table.
2. **Write the scope statement** (5 min) in your own words: what is outside the standard's coverage, which criteria you are borrowing, which you are not.
3. **Fill the criteria table** (10 min). The template gives the clause or table number for each of C1 to C9, read from Revision A Change 4. Open each clause in your copy, check that it says what the template says, and paraphrase it in one line. Quote no more than a short phrase. Then fill the last column: does it transfer to your connectors? C4 has no clause, because the standard's contacts have no insulation grip. For C4 use the crimp guide from your terminal's maker and write its title in the table. If your copy has a later change number than 4 and a clause has moved, write the new number.
4. **Remove W3 from the aircraft** (2 min). Battery is already out. Unplug both ends by the housings. Note the routing first with a photo, so it goes back the same way.
5. **Inspect** (15 min), in this order, each termination from four sides:
   - JST-GH end: every crimp you can see without taking the housing apart. Do not extract terminals to inspect them. Extraction damages the latch. Record "not visible" where that is the case.
   - Along the cable: bends, ties, any place it crossed a frame edge (look for a flattened or shiny spot on the insulation), sleeving.
   - Pi end: each socket terminal, C1 to C4.
   - Labels at both ends against the drawing.
   - Pin order at both ends against the drawing. TX, RX and ground only. There must be no wire in the 5 V position.
6. **Write findings** (3 min). One row per defect or doubt, with location, criterion, what you saw, and a photo. Give each a disposition: accept, rework or replace. Do not rework anything today.

Leave W3 out of the aircraft, tagged "inspected, awaiting rework decision", until Build Session 3B.

**Definition of done**

- The scope statement is written and names JST-GH and the Pi header sockets as outside the standard's coverage.
- **All nine criteria** have a clause reference you opened and checked in your copy, or for C4 the maker's guide, and your own one-line paraphrase.
- Every termination on W3 has a verdict for C1 to C4, or "not visible".
- The number of findings is stated on the sheet. Zero is allowed only if you inspected under magnification from four sides and say so.
- Every finding has a photo and a disposition.

## 5. Predict and explain (10 min)

Your two predictions are in the bench demo: which criteria Sample B fails, and which sample pulls out at lower force. Write predicted and observed side by side on the findings sheet.

Then paste [tutor/lesson-3.md](tutor/lesson-3.md) into an AI assistant and explain aloud: one finding from W3 as feature, condition and verdict, and why you may not write "built to NASA-STD-8739.4" on your build record.

## 6. Industry note (5 min)

On NASA flight hardware, crimping and harness work is done by operators trained and certified to the workmanship standards, with calibrated tools, and inspected by separately certified inspectors. NASA-STD-8739.6 sets out how the workmanship standards are applied, including training (its chapter 5). Each crimp tool and contact combination is pull-tested on three samples at the start and end of every shift or production run (clause 12.3.5.b of NASA-STD-8739.4A), and work does not proceed until all three pass.

A small aircraft builder crimps with a hand tool bought online, checks continuity, and ships. Certified training in the IPC standard is available commercially, but it is a multi-day course per person and the standard itself must be bought.

**One improvement.** The cheapest high-value piece of the NASA method is the one you just did in Stage 2: a few pull-tested sample crimps at the start of every build session, same tool, same terminals, same wire, recorded. It takes five minutes, needs a spring scale or a load cell, and catches a worn tool or a wrong terminal before it is in an aircraft. A second low-cost step is photographing every crimp through a USB microscope before it goes into a housing, since after that it can never be inspected again. Neither needs certification to be worth doing.

## 7. Log entry (5 min)

- **BUILD_LOG.md:** one line. The worst finding on W3 and its disposition. Photo: that finding through the magnifier.
- **PROGRESS.md:** number of findings, and the two pull forces in newtons.

### Sources

Opened and read on 2026-12-06. Details in [TO-VERIFY.md](TO-VERIFY.md).

- NASA-STD-8739.4A with Change 4, NASA Technical Standards System page: <https://standards.nasa.gov/standard/nasa/nasa-std-87394>. The PDF to download: <https://standards.nasa.gov/sites/default/files/standards/NASA/A/4/nasa-std-87394a_w_change_4_0.pdf>. Check that the cover of your copy says Change 4. Older copies are still online.
- NASA-STD-8739.6B, Implementation Requirements for NASA Workmanship Standards, approved 2021-02-04, active: <https://standards.nasa.gov/standard/nasa/nasa-std-87396>. Section 10.1 names the two accepted cable standards, Table 4 lists the nonstandard interconnect types, section 6.8 covers rework and repair.
- NASA Workmanship Standards Program page, which calls the IPC/WHMA-A-620 space addendum "an equivalent alternative standard": <https://nepp.nasa.gov/pages/workmanship.cfm>
- Analysis of Pull Force Test Results for Crimped Connections, NASA Technical Reports Server record 20210025663: <https://ntrs.nasa.gov/citations/20210025663>

Not opened, the host could not be reached:

- NASA Workmanship Standards pictorial reference, photos of accept and reject conditions: <https://workmanship.nasa.gov/>. It is a useful second reference if it opens for you, but no clause number or limit in this module comes from it. Search results show its crimp pages date from 2001, before Revision A, so where it and your copy of the standard differ, the standard wins.

Used directly:

- [AIRCRAFT.md](../AIRCRAFT.md) wire list for W2, W3 and W8.
