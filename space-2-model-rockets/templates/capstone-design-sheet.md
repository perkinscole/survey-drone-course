# Capstone design sheet: (name of your rocket)

Copy to `build-record/drawings/s2-capstone-NAME.md`. One sheet per rocket: the two-stage kit, the cluster, the pathfinder, the ten. Paste the output of `python3 tools/stack_sheet.py data/stacks/NAME.json` at the bottom. **Every number about a motor is read from its package or the maker's chart, not from this course.**

## Requirements

| ID | Requirement | My number | How it is checked |
| --- | --- | --- | --- |
| CR-1 | A model rocket by every limit | propellant ______ g summed from the packages (125 or less), headroom ______ g. Liftoff ______ g (1,500 or less). Installed total impulse ______ N s (320 or less) | `stack_sheet.py`, and the packages |
| CR-2 | Certified 18 mm motors, class A, B or C, to their instructions | types ______ . Maker's maximum liftoff weight per motor ______ g, times ______ motors lit together = ______ g | `stack_sheet.py` |
| CR-3 | Margin 1.0 caliber or more in every configuration | see the table below | Barrowman CP, measured CG, swing test |
| CR-4 | Off the rail at 3 times my wind limit, also with one motor out | wind limit ______ m/s. All lit ______ m/s. One out ______ m/s. Rail ______ m | Simulator |
| CR-5 | Tilt limits | wind tilt at staging ______ degrees (20 or less). One-out tilt at burnout ______ degrees (30 or less) | `motor_out.py` |
| CR-6 | Staging plan | see the motor table below | `stack_sheet.py`, check `staging-plan` |
| CR-7 | Recovery for every piece | see the pieces table below | Drop tests, simulator |
| CR-8 | Club launch, range safety officer's approval | club ______ , mentor ______ . Site dimension from the code's table ______ ft. Standoff set by the officer: ______ | Review packet |
| CR-9 | Structure | peak joint load ______ N = ______ kg of dead weight. Peak thrust on one motor's ring ______ N | Ground tests H3, H4, H5 |
| CR-10 | Records, gates in order | gate ______ of 5 | `tools/progression.py` |

## Motors, position by position

Number the positions looking at the tail, and mark the same numbers on the mount.

| Stage | Position | Motor code | Its job | What is directly above it |
| --- | --- | --- | --- | --- |
| | 1 | | lights the motor above / pushes out this stage's recovery | |
| | 2 | | | |
| | 3 | | | |

Rules: a motor ending in -0 sits directly under each motor of the stage above. Every other position holds a motor with a delay. No -0 motor has nothing above it.

Staging method, and the maker's instructions it comes from: ______

## Configurations

| Configuration | Mass, g | CG from the nose tip, mm (computed / measured) | CP, mm | Widest tube, mm | Margin at ignition and at burnout, calibers |
| --- | --- | --- | --- | --- | --- |
| Full stack | | / | | | to |
| After the first separation | | / | | | to |
| After the second separation | | / | | | to |

Nose weight added: ______ g. Comparison with OpenRocket, each configuration: ______

## Pieces and their recovery

| Piece | Mass at landing, g | Recovery | Pushed out by | Landing speed, m/s | Landing energy, J |
| --- | --- | --- | --- | --- | --- |
| Booster | | tumble / streamer / parachute ______ mm | | | |
| Middle stage | | | | | |
| Last stage | | parachute ______ mm, measured Cd ______ | | (5.5 or less) | |

Drift of the last stage at my wind limit: ______ m. Half the field's shortest side: ______ m.

## What can go wrong

| Case | What the sheet says | What I did about it |
| --- | --- | --- |
| One booster motor does not light | off the rail at ______ m/s, tilt ______ degrees, peak ______ m | |
| An upper stage does not light | ______ g comes down with no recovery at ______ m/s, ______ J | |
| Every motor lights: my chance, and the ignitions it rests on | ______ %, from ______ ignitions | |

## Sheet output

```
(paste here)
```

Checks failed: ______ . Mentor who has seen this sheet, and the date: ______
