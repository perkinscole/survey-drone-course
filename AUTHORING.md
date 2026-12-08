# Authoring rules

Rules for whoever writes or revises a module, person or AI agent. They come from the course spec. A lesson that breaks one gets rewritten.

## Read first

README.md, MISSION.md, AIRCRAFT.md, SAFETY.md. Use their part names, wire IDs (W1 to W9), requirement IDs (MR-1 to MR-12) and numbers exactly. Do not invent a different aircraft.

## Files in a module folder

```
module-N-name/
  README.md               outcome, what gets built, session order, tools and parts needed, definition of done for the module
  lesson-1-short-name.md  four lessons
  lesson-2-short-name.md
  lesson-3-short-name.md
  lesson-4-short-name.md
  build-session-a.md      two build sessions
  build-session-b.md
  tutor/lesson-1.md       one tutor prompt per lesson (lesson-1.md to lesson-4.md)
  diagrams/*.svg          hand-written SVG, referenced from lessons with relative links
  code/                   starter code, if the module has any, with its own README.md
  PHOTOS-NEEDED.md        shot list of photos the learner takes for the build record and videos
```

Session order in a two-week module: Lesson 1, Lesson 2, Build Session A, Lesson 3, Lesson 4, Build Session B.

## Lesson format

Every lesson has these seven parts, as `##` headings with these exact names, in this order. Put the minutes in the heading, for example `## 3. Bench demo (20 min)`.

1. **On the job** (3 min). Two or three sentences on a real situation at an aircraft builder or field team where this skill decides the outcome.
2. **Concept** (12 min). At most 400 words and exactly one diagram.
3. **Bench demo** (20 min). A small circuit, part or simulated flight built step by step, with a diagram for each stage.
4. **Build task** (35 min). The next layer of the aircraft. Ends with a **Definition of done** that is a measurement or a behavior, with a number where one exists.
5. **Predict and explain** (10 min). The learner writes the expected reading or flight result before taking it, measures it, then explains the system aloud. Point to the tutor prompt.
6. **Industry note** (5 min). How an aerospace shop does this step, and one way it could be done better.
7. **Log entry** (5 min). One line and one photo into BUILD_LOG.md, and the row in PROGRESS.md.

Above part 1, each lesson has: a one-line goal, the mission requirements it serves, a "You need" list, and the safety check line (see below).

At least 60 of the 90 minutes is with tools or parts in hand. Parts 3, 4 and the measuring in part 5 are the bench time.

**Build sessions** drop parts 2 and 3 and spend the full 90 minutes on the aircraft: On the job, Build task (about 70 min, as a numbered work plan with a definition of done), Predict and explain, Industry note, Log entry. One build session per module is a **fault hunt**: the session file tells the learner how to plant or find real faults in their own build (for example a swapped pin, a loose crimp, a wrong parameter), then find them by measurement. From Module 4 on, one build session is a simulator or flight session.

## Design rules that bind every lesson

1. Bench first: 60 of 90 minutes with tools or parts in hand. Module 11 is the one exception: it is analysis from sources, and its hands-on time is reading, data and writing.
2. Nothing above 24 V DC. Lithium batteries follow SAFETY.md.
3. Simulate before you fly. Every flight behavior runs in SITL before it runs on the aircraft.
4. Legal before airborne. No outdoor flight without certificate, registration, Remote ID and site permission.
5. Wildlife comes first. The wildlife limits in MR-10 are written in MISSION.md, and the learner applies them on site before every flight. Stricter limits from anyone who knows the site replace them. They are never traded for better data.
6. One aircraft. No throwaway exercises. Bench demos use parts that end up on the aircraft, or on its test equipment, wherever possible.
7. Predict, then measure.
8. Draw and record what you build. No wire or fastener goes in without appearing on the drawing and the build record.
9. Question the method. Every lesson has an industry note with one possible improvement.
10. Civil use only. Nothing the learner builds or practices is for weapons, targeting or surveillance of people. Module 11 may describe security and military uses from public sources, as analysis only.

Space track exceptions. The space modules (`space-1` to `space-4`) do not point back to MISSION.md or AIRCRAFT.md. Each one states its own goal in its README. Rules 3 to 10 still bind them. Their records go in `build-record/`, in the folder each module's README names.

Every lesson, in both tracks, has a "Picture it" paragraph in its Concept part: one physical picture, each part of it matched to a term of the equation or a part of the hardware, ending with a sentence that starts "Where the picture breaks:". The tutor prompt gives the same picture and asks the learner for one of his own.

Also out of scope: crewed aircraft, mains wiring, circuit board design, welding, machining, math beyond arithmetic and simple ratios.

## Safety line

Every lesson or build session that involves power or flight starts with this exact block, under the "You need" list:

```
> **Safety check.** Do the power check in [SAFETY.md](../SAFETY.md) before connecting a battery. Props off.
```

Space 2 sessions use their own safety line, which says whether a motor is handled in that session. The rocket limits are in [SAFETY.md](SAFETY.md) under "Model rocket motors" and in the Space 2 README. No lesson, tutor prompt or code in this course covers making or changing a motor, propellant, igniter or ejection charge.

For sessions that fly, use: `Do the power check and the flight check in [SAFETY.md](../SAFETY.md).` and say whether props are on.

## Writing rules

- Second person, plain words, short sentences. Define each term the first time it appears in a lesson.
- A diagram for every wiring step. No wiring step relies on text alone.
- No quizzes, badges or motivational copy.
- **No em-dashes and no en-dashes anywhere.** Use commas, "to" for ranges, or restructure the sentence.
- Tailor every build task to the mission in MISSION.md (a map of invasive reed stands on a river marsh, with a downward visual camera). No generic exercises.
- Where hardware cannot be checked by code, the check is a measurement, photo or flight log the learner records.
- State only what you know or have looked up. Do not invent facts about named companies. Industry notes describe general, publicly documented practice and cite a public standard or document where one applies.
- The learner is a strong software engineer and CS teacher who runs a VEX IQ robotics program. Do not explain programming basics. Do explain every electrical, mechanical and aviation term.

## Sources

- Look up current FAA rules, ArduPilot parameter names and procedures, product pinouts and any cited NASA or industry document on the web before writing the lesson that uses them. Link each source in the lesson under a `### Sources` heading at the end.
- If a fact could not be checked (site blocked, page not found), keep the lesson usable and add a line to the module's `TO-VERIFY.md` naming the claim and where to check it. Never present an unchecked rule, pinout, torque value or parameter name as checked.
- Pin assignments and connector pinouts must come from the manufacturer's page. A wrong pinout destroys parts.

## Diagrams

- SVG files written by hand, about 800 px wide, white background, dark strokes, sans-serif labels of 14 px or larger, a `<title>` element.
- Wiring diagrams show every wire with its ID, color, gauge and the pin name at each end.
- Check that each SVG is well-formed XML before finishing (for example `python3 -c "import xml.dom.minidom,sys; xml.dom.minidom.parse(sys.argv[1])" file.svg`).
- Photos do not exist yet. Do not link to image files that are not in the repo. List photos the learner should take in PHOTOS-NEEDED.md.

## Tutor prompts

`tutor/lesson-N.md` is a prompt the learner pastes into an AI assistant. It contains:

- What the lesson built and its definition of done.
- The predict step: what the learner must commit to in writing before measuring, and the range a correct prediction falls in, with the reasoning.
- **Exactly three probing questions**, asked one at a time, each with notes for the tutor on what a sound answer contains and the common wrong model.
- A photo review checklist for the learner's wiring or build, with specific things to look for and reject.
- Rules for the tutor: ask, do not lecture. No praise filler, no scores, no quizzes. If the learner's explanation is wrong, ask a question that exposes the gap, then have them re-measure. Never approve a photo it cannot see clearly.

## Code

- Python 3. Small files, standard library plus the libraries named in AIRCRAFT.md.
- Starter code leaves the mission-specific part for the learner, marked `TODO(learner)`, and says what done looks like.
- Anything that can run without hardware must run without hardware: provide a simulated or recorded input and a test. Run the tests before finishing.
- No secrets, no personal data.
