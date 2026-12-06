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
- The standard, downloaded and open (see Sources)

No battery is connected in this lesson. The Pico is powered from the laptop's USB port only.

## 1. On the job (3 min)

A survey aircraft comes back from a season with an intermittent telemetry dropout nobody can reproduce on the bench. A technician with a loupe and a checklist finds it in ten minutes: one crimp where the insulation was caught under the conductor crimp, holding by three strands. It had passed a continuity check every time. Meters find open circuits. Inspection against criteria finds the joints that are about to become one.

## 2. Concept (12 min)

A **workmanship standard** says what a correctly made joint or cable looks like, feature by feature, so that two inspectors reach the same verdict. NASA's is **NASA-STD-8739.4**, the Workmanship Standard for Crimping, Interconnecting Cables, Harnesses, and Wiring. The revision to look for is A, first issued in 2016, with later numbered changes. NASA also accepts an industry standard as its equivalent: IPC/WHMA-A-620 with its Space Applications addendum. The NASA document is free. The IPC one is sold. Check the current status of both yourself. The author could not open either, and [TO-VERIFY.md](TO-VERIFY.md) says exactly what was and was not confirmed.

**Reading a criterion.** Each requirement in the standard is a "shall" statement about one feature, and a good one has three parts:

- the **feature** (for example, the conductor inside a crimp barrel),
- the **condition** you can see or measure (strands visible at the inspection point, or a gap between two limits),
- the **verdict**: meeting it is accept, anything else is reject.

There is no "looks fine". If the feature is outside the stated condition it is a finding, even when the cable works. NASA's Workmanship Standards **pictorial reference** shows photos of each condition beside the rule, which is the fastest way to learn what the words mean.

**Scope, stated honestly.** The standard was written for spaceflight hardware built with qualified contacts, tools and wire. JST-GH connectors, XT60 connectors, Pi header sockets and a blade fuse holder are hobby and commercial parts. They are **outside what the standard covers**, and the solder joints on W2 fall under a different standard. You cannot certify this harness to NASA-STD-8739.4 and you should never say you did.

What transfers is the method and the criteria that are about physics, not about a part number:

![An open-barrel crimp and the features an inspector checks](diagrams/crimp-anatomy.svg)

- crimp deformation, conductor visibility, insulation position and insulation support (C1 to C4 on the diagram),
- strain relief, bend radius, tie spacing, chafe protection and labeling along the cable (C5 to C9 on the findings sheet).

The discipline is to write which criterion you used, where in the standard you read it, and whether it transfers.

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

The acceptance number is not in this lesson. The standard has a table of minimum crimp pull forces by wire size. Find it, see whether it lists your wire gauge, and write the number and the table reference on the sheet. If your gauge or terminal is not covered, use the terminal maker's published figure, and say which you used.

## 4. Build task (35 min)

A formal inspection of **W3**, the MAVLink cable from Pixhawk TELEM2 to the Pi header. W2 and W8 follow in Build Session 3A.

1. Copy `templates/harness-inspection-findings.md` to `build-record/inspections/harness-inspection-YYYY-MM-DD.md`. Fill the inspection record table.
2. **Write the scope statement** (5 min) in your own words: what is outside the standard's coverage, which criteria you are borrowing, which you are not.
3. **Fill the criteria table** (10 min). For each of C1 to C9, find the matching requirement in the standard, write its clause or table number, and paraphrase it in one line. Quote no more than a short phrase. Places to start looking: the chapter on crimping for C1 to C4, the chapter on forming wires into cables and harnesses for C6 and C7 (it has a table of tie spacing), and the pictorial reference's crimp and cable sections for photos. If you cannot find a clause for a criterion, write "not found" and do not use that criterion.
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
- **All nine criteria** have either a clause reference you read yourself or "not found".
- Every termination on W3 has a verdict for C1 to C4, or "not visible".
- The number of findings is stated on the sheet. Zero is allowed only if you inspected under magnification from four sides and say so.
- Every finding has a photo and a disposition.

## 5. Predict and explain (10 min)

Your two predictions are in the bench demo: which criteria Sample B fails, and which sample pulls out at lower force. Write predicted and observed side by side on the findings sheet.

Then paste [tutor/lesson-3.md](tutor/lesson-3.md) into an AI assistant and explain aloud: one finding from W3 as feature, condition and verdict, and why you may not write "built to NASA-STD-8739.4" on your build record.

## 6. Industry note (5 min)

On NASA flight hardware, crimping and harness work is done by operators trained and certified to the workmanship standards, with calibrated tools, and inspected by separately certified inspectors. NASA-STD-8739.6 sets out how the workmanship standards are applied, including training. Each crimp tool and contact combination is proven on pull-tested samples before it touches flight hardware.

A small aircraft builder crimps with a hand tool bought online, checks continuity, and ships. Certified training in the IPC standard is available commercially, but it is a multi-day course per person and the standard itself must be bought.

**One improvement.** The cheapest high-value piece of the NASA method is the one you just did in Stage 2: a few pull-tested sample crimps at the start of every build session, same tool, same terminals, same wire, recorded. It takes five minutes, needs a spring scale or a load cell, and catches a worn tool or a wrong terminal before it is in an aircraft. A second low-cost step is photographing every crimp through a USB microscope before it goes into a housing, since after that it can never be inspected again. Neither needs certification to be worth doing.

## 7. Log entry (5 min)

- **BUILD_LOG.md:** one line. The worst finding on W3 and its disposition. Photo: that finding through the magnifier.
- **PROGRESS.md:** number of findings, and the two pull forces in newtons.

### Sources

None of these could be opened by the author. Details in [TO-VERIFY.md](TO-VERIFY.md).

- NASA-STD-8739.4, NASA Technical Standards System page: <https://standards.nasa.gov/standard/nasa/nasa-std-87394>. A copy of Revision A hosted by NASA's parts program: <https://nepp.nasa.gov/files/27631/nstd87394a.pdf>
- NASA Workmanship Standards site and pictorial reference: <https://workmanship.nasa.gov/>. Crimp general requirements page: <https://workmanship.nasa.gov/lib/insp/2%20books/links/sections/files/201.pdf>
- NASA-STD-8739.6, Implementation Requirements for NASA Workmanship Standards: <https://standards.nasa.gov/node/285>
- NASA Safety and Mission Assurance news item on IPC/WHMA-A-620 Space training (2023), the source for "equivalent": <https://sma.nasa.gov/news/articles/newsitem/2023/06/22/ipc-whma-a-620-space-alternate-training-credentials-for-inspectors-only>
- IPC/WHMA-A-620 space addendum, table of contents of revision D-S: <https://www.ipc.org/TOC/IPC-WHMA-A-620D-S-toc.pdf>
- Analysis of pull force test results for crimped connections, NASA Technical Reports Server: <https://ntrs.nasa.gov/api/citations/20210025663/downloads/2022-03-10%20Analysis%20of%20Pull%20Force%20test%20results%20for%20crimped%20connections-all%20changes%20accepted.docx>

Used directly:

- [AIRCRAFT.md](../AIRCRAFT.md) wire list for W2, W3 and W8.
