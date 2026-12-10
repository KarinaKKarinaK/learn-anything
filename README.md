<p align="center"><img src="docs/icon.svg" width="72" alt="learn-anything icon"></p>
<h1 align="center">learn-anything</h1>
<p align="center"><b>A Claude skill that turns a pile of course material into a study system built for you.</b><br>
It asks how you learn, shows you the big picture first, then builds what you need:<br>a topic breakdown, a cheat sheet, practice papers, a study site and a day plan.</p>

<p align="center"><a href="#install">Install</a> | <a href="#use">Use</a> | <a href="#what-you-get">What you get</a> | <a href="skills/learn-anything/assets/hub/">Example pages</a> | <a href="skills/learn-anything/SKILL.md">SKILL.md</a></p>

<p align="center"><img src="docs/overview.png" alt="The study hub overview page: one card per subject with progress, targets and a skill map" width="860"></p>

## What it does

1. **Asks how you learn.** A short intake: at most eight questions, in two rounds.
2. **Reads your materials and finds the big picture.** Slides, notes and past papers become one plain question per topic.
3. **Builds only what you pick.** Topic blocks, tutoring, a cheat sheet, practice papers, a study hub and a day plan.
4. **Checks its own work.** Numbers are recomputed by script, and every build ends with a report of what was and was not verified.

## Why this exists

Most study tools hand you more material. The usual problem is different: you have the slides and the past papers, and still cannot tell what the subject is about or what a question is asking. So one past paper takes a whole day, and nothing sticks.

This skill tackles that in a set order:

1. **Big picture first.** It finds the one question your whole subject keeps asking, and one plain question per topic. Details start to stick once you have this.
2. **How to read a question.** A table of "the question says this, so it is this type, so write this first line", built from your own past papers.
3. **Answer templates.** Fill-in-the-blank model answers in the wording a marker expects, so you never start from a blank page.
4. **Practice that respects your time.** A menu pass, a 15-minute box per question, and timed runs from the second paper on.

<p align="center"><img src="docs/think.png" alt="The 'How to think' section: the one question, one plain question per topic, and questions to ask of any problem" width="760"></p>

## What you get

You choose which of these to build. For "teach me X" with no exam, it just teaches.

| Deliverable | What it is |
| --- | --- |
| **Big-picture breakdown** | The one question, a plain question per topic, a concept map, and why each topic matters to you |
| **Topic blocks** | Per topic: plain-words idea, formal statement, how to spot it, answer template, worked examples, common traps |
| **Tutoring with a skill map** | Socratic questioning, a 0 to 5 level per topic, strict checks before a level rises, surprise review of old topics |
| **Study hub** | A local website: an overview with your targets and plan, a page per subject with interactive widgets, linked papers and a self-test. Opens from disk, works offline |
| **Cheat sheet** | Sized to exactly what your exam allows, with a find-it-fast index and templates, fitted to the page automatically at the largest readable font |
| **Practice papers** | Mock papers modelled on your real ones, with full solutions, marking notes, and every number recomputed by script |
| **Questions-only papers** | Clean copies of past papers that have the answers printed in, so you can sit them properly |
| **Grade targets and plan** | The score you need on what is left for each grade, and a day-by-day plan around your real commitments |

<p align="center"><img src="docs/topic.png" alt="A topic block: idea, formal statement, how to spot it, answer template, worked example, trap" width="760"></p>

Widgets make the hard ideas move. Each one shows its working the way a marker wants it written:

<p align="center"><img src="docs/widget.png" alt="A widget that computes Bayes' rule and shows each step" width="760"></p>

## It is built around you

Before it asks anything, Claude reads what it already knows about you: memory, saved notes and earlier conversations. It looks for what you work on, what you study and what you enjoy, tells you what it found, and lets you correct it. Analogies and examples then come from your world. A backend developer gets queues and caches, a chess player gets search trees, a cook gets recipes. Each analogy is mapped part by part, says where it breaks, and is followed by the formal version.

Then comes a short intake: at most eight questions, in two rounds. Questions that memory already answers are skipped.

- What are you learning, and what does success look like?
- When is the deadline, and what materials do you have?
- Think of a time something finally clicked. What made it click?
- Where do you usually lose time or give up?
- How many hours a day, and around which commitments?
- Which parts do you like, and which do you dread?

Your answers change what gets built:

| If you say | The skill does |
| --- | --- |
| "It clicks when I see the big picture" | Leads every page and session with the one question and a concept map |
| "I cannot tell what a question wants" | Builds the read-the-question table first and teaches the menu pass |
| "Past papers take me forever" | Enforces the time box from the very first paper |
| "I learn from examples" | More worked examples, and practice papers from day one |
| "I dread this topic" | Shows why it matters to something you care about, and schedules it in small daily doses |
| "My exam is in two days" | Triage: highest-yield topics, one sheet, one timed paper, and sleep |

## How a session goes

```
You     I have an exam in nine days. Slides and three past papers are in this folder.
Claude  (asks the intake questions, reads the announcement, the papers and their solutions)
Claude  Every question in this course asks one thing: "...". Here is one plain
        question per topic, and four questions to ask of any exam problem.
Claude  (asks 4 placement questions, one at a time, and shows your skill map)
Claude  I suggest: a 2-page cheat sheet (your exam allows one double-sided sheet),
        two mock papers (you only have three real ones), and a day plan.
        A study hub is optional. Which do you want?
You     All of it.
Claude  (builds, checks each piece, then reports what was verified and what was not)
```

During any session you can say:

| Command | Effect |
| --- | --- |
| `show progress` | Shows the skill map |
| `harder` / `easier` | Changes the difficulty |
| `just tell me` | Skips the questioning for the current point |
| `quiz me` | Runs a short mixed review of earlier topics |
| `save state` | Prints a compact block you can paste into a new session |
| `resume from:` | Restores a saved block and continues |

## Built to be trusted

A study aid that is confidently wrong is worse than none. The skill follows these rules:

- **Your materials are the ground truth.** It matches your course's notation and conventions. Anything added from general knowledge is labelled.
- **Numbers are recomputed by script,** then checked again by a second, independent script.
- **Constructions are tested:** algorithms against small inputs, code by running it.
- **Proofs are checked by hand, and the report says so.** It does not claim more than it did.
- **No invented sources.** A video is linked only if it was actually found by search. Otherwise you get a labelled search link.
- **Exam rules are respected.** A cheat sheet is exactly the allowed size. If the rule is unknown, it says so and tells you to confirm.
- **Every build ends with a report:** what was made, what was verified, what was not, and what you still need to check.
- **It will tell you when a target is out of reach,** and when the right move is to stop and sleep.

## Install

Claude Code, for all your projects:

```bash
git clone https://github.com/KarinaKKarinaK/learn-anything.git
mkdir -p ~/.claude/skills
cp -R learn-anything/skills/learn-anything ~/.claude/skills/
```

For one project only, copy the same folder into `.claude/skills/` inside that project.

In the Claude apps, zip the `skills/learn-anything` folder and upload it as a skill in settings.

## Use

Put your materials in a folder, start Claude there, and say what you want:

- "Help me learn linear algebra from these notes."
- "I have an exam in nine days. Here are the slides and three past papers."
- "Make me a cheat sheet for this course. One double-sided A4 is allowed."
- "Write two mock exams in the style of these past papers."
- "Build me a study hub for my four finals."
- "Quiz me on chapter 4."

It works for any subject with material to learn from: mathematics, computer science, physics, chemistry, economics, law, medicine, languages, professional certifications. Calculation-heavy and proof-heavy subjects benefit most from the templates and the verified practice papers.

## What is in the repo

```
skills/learn-anything/
  SKILL.md              the workflow and the rules (short; details load on demand)
  references/
    intake.md           the questions, and how each answer changes the build
    materials.md        what to read first, and how to say what is missing
    method.md           big picture first, topic blocks, the time box
    tutoring.md         the skill map and the questioning loop
    study-hub.md        page structure, components, widgets, design rules
    cheat-sheet.md      sizing, contents, fitting to the page
    practice-papers.md  writing and verifying mocks; questions-only copies
    plan.md             grade targets, day plan, calendar
  assets/
    hub/                stylesheet, script, icon and two example pages
    sheet/              cheat sheet template
    paper/              practice paper template
  scripts/
    grade_targets.py    score needed on what is left, per grade target
    fit_pages.py        largest font at which a sheet fits its pages
    check_links.py      finds local links that do not resolve
```

The example pages in `assets/hub/` are complete and open in a browser as they are, so you can see the design before using the skill.

## Requirements

- Teaching, the breakdown and tutoring need nothing but Claude.
- Building PDFs (cheat sheet, papers) needs Python 3 and a Chromium-based browser (Chrome, Chromium or Edge).
- The study hub is plain HTML, CSS and JavaScript with no dependencies and no network calls.

Scripts use the Python standard library only. Each has a self-check:

```bash
python3 skills/learn-anything/scripts/grade_targets.py --self-check
python3 skills/learn-anything/scripts/fit_pages.py --self-check
python3 skills/learn-anything/scripts/check_links.py --self-check
```

## Questions

**Does it work without past papers?** Yes. It infers question types from homework, tutorials and slides, and says on each mock paper that the format is inferred.

**Does it work with no materials at all?** Yes, from general knowledge, and it says so at the top of everything it makes. Giving it a syllabus or topic list helps a lot.

**Will it do my homework?** It is built to teach. In tutoring mode it asks before it tells, and only explains directly after you have tried.

**Is my data sent anywhere?** The learner profile is a file in your own folder. The skill is instructed not to send your name, grades or course details to outside services.

**Can I change the design?** Yes. The look lives in `assets/hub/hub.css` as a short set of colour and type tokens.

## Contributing

Issues and pull requests are welcome, especially: answer templates and widget ideas for more subjects, fixes for other operating systems, and translations. Please keep contributions free of course-specific material and personal details.

## Credits

The tutoring loop (diagnostic first, a levelled skill map, strict evaluation, spaced review, save and resume) is adapted from the ideas in Jane Street's [socratic-tutor](https://github.com/janestreet/agent_skills/tree/master/socratic-tutor) skill.

## License

MIT. See [LICENSE](LICENSE).
