# Harness inspection findings

Copy this file to `build-record/inspections/harness-inspection-YYYY-MM-DD.md` and fill it in at the bench.

## Inspection record

| Item | Entry |
| --- | --- |
| Date |  |
| Inspector |  |
| Cables inspected | W2, W3, W8 |
| Drawing and revision inspected against |  |
| Standard used | NASA-STD-8739.4A with Change 4 (current on 2026-12-06). Revision and change number printed on the cover of the copy you opened: |
| Second reference, if used | For example the terminal maker's crimp guide, or the NASA Workmanship Standards pictorial reference. Title and section numbers: |
| Magnification | (for example 10x loupe, or USB microscope and its setting. Clause 6.4.2 of the standard asks for 4X to 10X) |
| Light |  |
| Battery state | Disconnected and out of the aircraft |

## Scope statement

Write this in your own words before you start. It must say:

- which connectors on these cables are outside what the standard covers (JST-GH, XT60, the Pi header sockets, the fuse holder),
- which criteria you are borrowing anyway and why they transfer,
- which criteria you are not applying and why.

## Criteria used

The clause and table numbers below were read from NASA-STD-8739.4A with Change 4 on 2026-12-06. Open each one in your copy, confirm it, and rewrite the second column as your own paraphrase. Quote no more than a short phrase. Section 20.5.1 is the standard's list of acceptance criteria and 20.5.2 its list of rejection criteria. The numeric limits were written for spaceflight contacts and harnesses. In the last column say whether you apply the limit as written, apply the idea only, or do not apply it.

| Criterion ID | What I look for (my paraphrase) | Clause or table in the standard | Transfers to hobby connectors? |
| --- | --- | --- | --- |
| C1 | Crimp deformation: the crimp is formed by the tool, even, and the terminal is not cracked or bent | 20.5.1.c(1) and (2). Rejects: 20.5.2.c(2), (6), (7) |  |
| C2 | Conductor visibility: strands are visible where the terminal design lets you see them, and none are outside the crimp | 20.5.1.c(3), written for a barrel with an inspection hole. Rejects: 20.5.2.c(3) birdcaging, (4) |  |
| C3 | Insulation: none inside the conductor crimp, and the insulation gap is within the limit | 12.1.2 and 10.1.4.b: gap at least 0.25 mm, at most 0.75 mm for 20 AWG and smaller, at most 1.25 mm for 18 AWG and larger. Also 20.5.1.c(5). Rejects: 20.5.2.c(9), (10) |  |
| C4 | Insulation support: the insulation grip holds the insulation without cutting it | No clause. The standard's contacts have no insulation grip. Use the terminal maker's crimp guide and name it here: |  |
| C5 | Strain relief: no load is carried by the crimp or solder joint when the cable is moved | 7.2.20 and 7.2.28 |  |
| C6 | Bend radius: no bend tighter than the limit for the cable diameter | 7.2.19 and Table 7-1: for a harness of 10 AWG or smaller wires with no coaxial cable, minimum 3 times the outside diameter, best 10 times. Polyimide (Kapton) insulated wire: minimum 10 times |  |
| C7 | Tie spacing: ties or lacing at the spacing the standard's table gives for this bundle diameter | 9.6.2 and Table 9-1: for a bundle 6.4 mm or less across, at most 19.1 mm between ties. For 12.7 mm, at most 38.1 mm. Table 9-2: first tie 25.4 to 50.8 mm from the connector for bundles under 12.7 mm. Straps snug but not denting the wires: 9.6.4 |  |
| C8 | Chafe protection: nothing rubs on a carbon edge, a screw or a prop arc | 7.2.30 and 7.2.31. Also 20.5.1.e(20) |  |
| C9 | Labeling: each end is labeled and matches the drawing | 14.1.1: each cable and each connector identified. Also 20.5.1.e(10) |  |

## Findings

One row per defect or question. An accepted feature needs no row. Number findings H-01, H-02 and so on.

| Finding | Cable | Location (connector and pin, or distance from an end) | Criterion | What I saw | Disposition (accept, rework, replace) | Photo file |
| --- | --- | --- | --- | --- | --- | --- |
| H-01 |  |  |  |  |  |  |

## Pull test evidence

Sample crimps only. Never pull-test a cable that will fly. Acceptance numbers from Table 12-1 of the standard, minimum newtons by wire size: 28 AWG 22, 26 AWG 36, 24 AWG 36, 22 AWG 57, 20 AWG 92, 18 AWG 142. For a size not in the table, clause 12.3.5.c(4): 60 percent of the wire's tensile strength from its data sheet.

| Sample | Terminal and wire gauge | Tool and setting | Peak force (N) | How it failed (wire broke, wire pulled out, terminal broke) | Acceptance number and where it came from | Pass? |
| --- | --- | --- | --- | --- | --- | --- |
| P-01 |  |  |  |  |  |  |

## Rework and reinspection

| Finding | What was done | Reinspected on | Result | Photo file | Electrical check after rework (continuity, no shorts) |
| --- | --- | --- | --- | --- | --- |
| H-01 |  |  |  |  |  |

## Close-out

- [ ] Every finding has a disposition.
- [ ] Every rework and replace finding has a reinspection result.
- [ ] The drawing matches the cables as they are now.
- [ ] Continuity and short checks repeated on every cable that was touched.
- [ ] First power-up after rework done with the smoke stopper in line.
