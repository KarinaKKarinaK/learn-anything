# learn-anything

A Claude skill that builds a personal study system for any subject or exam, from your own materials.

It asks you a few questions first (what you are learning, your deadline, what has worked for you before, what gets in your way) and then tailors everything to the answers.

## What it does

- **Big picture first.** It finds the one question your subject keeps asking, one plain question per topic, and a short checklist for reading any problem. Most people find the details only start to stick after this.
- **Topic breakdown.** Each topic gets a plain-words idea, the formal statement, how to spot it, a fill-in answer template, worked examples and common traps.
- **Tutoring with a skill map.** Socratic questioning, a 0 to 5 level per topic, strict checks before a level goes up, and surprise review of old topics.
- **Study hub.** A small local website: an overview page with your targets and plan, and one page per subject with interactive widgets, linked papers and a self-test. It opens from disk and works offline.
- **Cheat sheet.** Sized to exactly what your exam allows, with a find-it-fast index and templates. Fitted to the page automatically.
- **Practice papers.** Mock papers modelled on your real past papers, with full solutions, marking notes and numbers recomputed by script. Also questions-only copies of papers that have the answers printed in.
- **Plan.** The score you need on what is left for each grade target, and a day-by-day plan around your real commitments.

You choose which of these you want. For "teach me X" with no exam, it just teaches.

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

Put your course materials in a folder, open Claude there and say what you want:

- "Help me learn linear algebra from these notes."
- "I have an exam in nine days. Here are the slides and three past papers."
- "Make me a cheat sheet for this course. One double-sided A4 is allowed."
- "Write two mock exams in the style of these past papers."
- "Quiz me on chapter 4."

During a session you can say `show progress`, `harder`, `easier`, `just tell me`, `quiz me`, `save state` or `resume from:` followed by a saved state.

## What is in the folder

```
skills/learn-anything/
  SKILL.md            the workflow and the rules
  references/         one file per step: intake, materials, method, tutoring,
                      study hub, cheat sheet, practice papers, plan
  assets/hub/         stylesheet, script and page templates for the study hub
  assets/sheet/       cheat sheet template
  assets/paper/       practice paper template
  scripts/            grade targets, page fitting, link checking
```

## Requirements

- The teaching, breakdown and tutoring need nothing but Claude.
- Building PDFs (cheat sheet, papers) uses Python 3 and a Chromium-based browser (Chrome, Chromium or Edge) in headless mode.
- The study hub is plain HTML, CSS and JavaScript with no dependencies.

## Honesty rules the skill follows

- Your materials are the ground truth. Anything added from general knowledge is labelled.
- Numbers in solutions are recomputed by script. Proofs are checked by hand, and the report says so.
- No invented links or sources. A video is linked only if it was actually found by search.
- Every build ends with what was checked, what was not, and what you still need to confirm (for example whether a cheat sheet is allowed).

## Credits

The tutoring loop (diagnostic first, a levelled skill map, strict evaluation, spaced review, save and resume) is adapted from the ideas in Jane Street's [socratic-tutor](https://github.com/janestreet/agent_skills/tree/master/socratic-tutor) skill.

## License

MIT. See [LICENSE](LICENSE).
