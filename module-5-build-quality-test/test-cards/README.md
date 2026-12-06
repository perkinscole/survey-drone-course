# Test cards TC-01 to TC-11

The build-up sequence for this aircraft. Expected results and limits are written in. Actual results are blank. Some expected values are blanks marked "your prediction": fill those in ink before the test, from your own Module 3 and Module 4 data.

**Copy the cards to `build-record/test-cards/` before writing on them.** Blank cards for new tests come from [../templates/test-card.md](../templates/test-card.md).

| Card | Type | What it adds | Needs the legal gate |
| --- | --- | --- | --- |
| [TC-01](TC-01-ground-power.md) | Ground | Power-up, parameter baseline, voltage reading | No |
| [TC-02](TC-02-motor-run-props-off.md) | Ground | Motors: position, direction, heat. Props off | No |
| [TC-03](TC-03-failsafes-ground.md) | Ground | Radio loss, RTL switch, battery and fence settings. Props off | No |
| [TC-04](TC-04-sitl-rehearsal.md) | SITL | Every flight card flown in the simulator first | No |
| [TC-05](TC-05-first-low-hover.md) | Flight | First hover: 2 m, 60 seconds | Yes |
| [TC-06](TC-06-hover-endurance.md) | Flight | Duration: 4 minutes, then 12 minutes. Verifies MR-7 | Yes |
| [TC-07](TC-07-slow-translation.md) | Flight | Movement at about 2 m/s | Yes |
| [TC-08](TC-08-altitude-steps.md) | Flight | Height: 10, 20, 40, 60 m | Yes |
| [TC-09](TC-09-rtl-on-switch.md) | Flight | Return to launch on the pilot's switch | Yes |
| [TC-10](TC-10-geofence.md) | Flight | Geofence breach at 40 m radius | Yes |
| [TC-11](TC-11-small-survey.md) | Flight | Auto survey pattern over the tarp at 60 m, payload logging | Yes |

## Rules

1. Cards are flown in order. A card is go only if the one before it passed.
2. Each flight card is flown in SITL first (TC-04).
3. Expected results are written before the test. Do not change them afterward. If the expectation was wrong, say so under "Actual result" and explain.
4. After every card: log pulled, `log_summary.py` run, plots looked at, go or no-go written.
5. A no-go raises a nonconformance report. After the fix, the failed card is repeated in full.
6. Any change to the aircraft (a wire, a fastener, a parameter, the weight) after TC-01 means repeating TC-01 and any later card the change could affect. Write which and why.
7. A parameter changed for one card is restored at the end of that card, and the compare against the baseline is run again.
8. All outdoor cards: open ground away from wildlife, the tarp as target, never the survey site. Limits in MISSION.md and SAFETY.md apply to every card and are not repeated in full on each one.

## About tethers

This sequence uses a low hover (TC-05) and not a tethered hover. A tether can be pulled into a propeller, and it changes how the aircraft flies. If your site or permission requires a tether, write a separate card for it and rehearse the tether's failure cases first.

## Where the limits come from

| Limit | Source |
| --- | --- |
| Vibration below 30 m/s/s, 60 nearly always a problem, clipping 0 | ArduPilot, Measuring Vibration |
| HDop below 1.5 very good, above 2.0 suspect, 12 or more satellites | ArduPilot, Diagnosing problems using Logs |
| Board voltage swing of 0.10 to 0.15 V is normal | ArduPilot, Diagnosing problems using Logs |
| Hover throttle usually 0.2 to 0.6. 0.50 or less for this aircraft | ArduPilot, Setting Hover Throttle. AIRCRAFT.md |
| 14.0 V pack land-now, 3.30 V per cell never below | AIRCRAFT.md |
| 12 minutes with 30% left: 3500 mAh used, 17.5 A mean | MR-7, arithmetic on a 5000 mAh pack |
| Fence radius 40 m (lowest allowed is 30 m) | ArduPilot fence parameter range |
| 2 m height hold, 3 m position hold, 5 m landing accuracy, 0.2 V voltage agreement | Course limits chosen for this aircraft, not published values. Tighten them with your own data |

Links to each ArduPilot page are in [Lesson 3](../lesson-3-test-cards.md). Items the author could not confirm at the source are in [../TO-VERIFY.md](../TO-VERIFY.md).
