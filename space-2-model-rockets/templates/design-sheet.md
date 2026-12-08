# Design sheet: (name of your rocket)

Copy to `build-record/drawings/s2-own-design.md`. Fill it in during Lesson 3. Update it with as-built numbers in Lesson 4.

## Requirements

| ID | Requirement | My number | How it is checked |
| --- | --- | --- | --- |
| SR-1 | Class 1 model rocket | liftoff ______ g (1,500 or less), propellant ______ g (125 or less), materials: ______ | `design_sheet.py`, and by looking |
| SR-2 | One certified motor, A to C. Under the maker's maximum liftoff weight | motor ______ , maximum ______ g, read from ______ | `design_sheet.py` |
| SR-3 | Margin 1.0 to 2.5 calibers, heaviest motor loaded | ______ calibers | Barrowman CP and measured CG. Swing test |
| SR-4 | Speed off the rod at least 3 times my wind limit | wind limit ______ m/s, so ______ m/s | Simulator |
| SR-5 | Speed at ejection 10 m/s or less | delay ______ s | Simulator |
| SR-6 | Descent 5.5 m/s or less. Drift no more than half the field's shortest side | field ______ m, so drift ______ m or less | Drop test Cd, `recovery_report.py` |
| SR-7 | Payload: one altimeter | model ______ , ______ g, ______ mm wide, ______ mm long | Weighed and measured |
| SR-8 | Target peak altitude | ______ m, because ______ | Simulator, within 10% |

## Parts chosen

| Part | Choice | Key dimensions, mm |
| --- | --- | --- |
| Body tube | | outside diameter ______ , inside ______ , length ______ |
| Nose cone | | shape ______ , visible length ______ |
| Fins | 3, balsa ______ mm | root ______ , tip ______ , span ______ , sweep ______ , front of root at ______ from the nose tip |
| Motor mount | 18 mm | back of the motor at ______ from the nose tip |
| Launch lug | | at ______ |
| Recovery | parachute ______ mm, measured Cd ______ | |

## Mass budget

| Part | Mass, g (design) | Position of its middle from the nose tip, mm | Mass, g (as built) |
| --- | --- | --- | --- |
| Nose cone | | | |
| Body tube | | | |
| Fins | | | |
| Motor mount and hook | | | |
| Parachute, shock cord, wadding | | | |
| Launch lug | | | |
| Altimeter and its mounting | | | |
| Glue and paint (10% allowance) | | | |
| **Total without motor** | | **CG:** | |
| Motor | | | |
| **Liftoff** | | **CG:** | |

## Iterations

| # | What I changed | Why | Checks failed after | Margin | Altitude, m | Descent, m/s |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | first version | | | | | |

## Prediction (output of `design_sheet.py`, final version)

```
paste here
```

## Second opinion: OpenRocket version ______

| | My tools | OpenRocket | Difference | Reason, if over 10 mm or 15% |
| --- | --- | --- | --- | --- |
| Liftoff mass, g | | | | |
| CG, mm | | | | |
| CP, mm | | | | |
| Margin, calibers | | | | |
| Peak altitude, m | | | | |
