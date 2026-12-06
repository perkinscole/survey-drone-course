# Improvement study

Copy to `build-record/inspections/YYYY-MM-DD-improvement-study.md`. Sections 1 to 4 are written **before** the first sample is tested.

## 1. Question

One sentence that names the current technique, the alternative and the measurement.

> Does ________ give a higher / lower ________ than ________ on ________?

Why it matters to this aircraft (wire or part ID, mission requirement):

## 2. Method

| | |
| --- | --- |
| The one variable | |
| Group A (current technique) | |
| Group B (alternative) | |
| Group C, if any | |
| Samples per group | |
| Held the same | Wire or material and lot, contact or fastener lot, operator, fixture, day, room |
| Measurement | What is read, with what, in what unit |
| Failure is defined as | |
| Fixture | Lever ratio or arm length: ______ . Check with known mass: error ______ % . Upper limit: ______ |
| Loading rate | About ______ seconds to failure, same for all |
| Test order | From a random draw. Paste the order: |

## 3. What could spoil it

List at least two things other than the variable that could cause a difference, and what you did about each.

## 4. Expected result (written before testing)

| | |
| --- | --- |
| Group with the higher mean, and by what ratio | |
| Group with the wider range | |
| Expected failure mode per group | |

## 5. Data

One row per sample, every sample, in test order. Keep the CSV beside this file: ________

| Test order | Sample ID | Group | Raw reading | Value (unit) | Failure mode | Note |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | | | | | | |

Samples spoiled or past the fixture limit, and how they are treated:

## 6. Summary and plot

Paste the output of `study_summary.py`:

| Group | n | Mean | Lowest | Highest | Range |
| --- | --- | --- | --- | --- | --- |
| | | | | | |

Plot file: ________

Do the ranges overlap? Yes / No

## 7. Result

Two or three sentences. State what you measured, not what you hoped. If the ranges overlap, the result is "no clear difference at this sample size" unless you repeat the study.

Compared with the expectation in section 4:

## 8. Limits

At least three. For example: one operator, one tool, one lot, one day, room temperature only, no vibration or aging, small sample, fixture error, measurement resolution.

## 9. What an aerospace shop would need before adopting it

Think about: a larger sample with a stated acceptance number, a second operator and a second tool, samples after heat, cold and vibration, a written work instruction and inspection criterion for the new technique, a first article inspection, and who approves the change.

## 10. Action on this aircraft

- [ ] No change
- [ ] NCR-___ raised against ________
- [ ] Work instruction WI-___ revised to Rev ___
- [ ] Repeat the study with: ________

Signed: ________ Date: ________
