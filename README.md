<p align="center"><img src="docs/icon.svg" width="72" alt="learn-anything icon"></p>

# learn-anything

A Claude skill that turns a pile of course material into a study system built for you.

[Install](#run-it-locally) | [Example pages](skills/learn-anything/assets/hub/) | [SKILL.md](skills/learn-anything/SKILL.md) | [Details](docs/DETAILS.md)

<p align="center"><img src="docs/overview.png" alt="The study hub overview page: one card per subject with progress, targets and a skill map" width="860"></p>

## What it does

- **Asks how you learn.** A short intake: at most eight questions, in two rounds.
- **Reads your materials and finds the big picture.** Slides, notes and past papers become one plain question per topic.
- **Builds only what you pick.** Topic blocks, tutoring, a cheat sheet, practice papers, a study hub and a day plan.
- **Checks its own work.** Numbers are recomputed by script, and every build ends with a report of what was and was not verified.

## How it works

1. **Big picture first.** It finds the one question your whole subject keeps asking, and one plain question per topic.
2. **How to read a question.** A table of "the question says this, so it is this type, so write this first line", built from your own past papers.
3. **Answer templates.** Fill-in-the-blank model answers in the wording a marker expects.
4. **Practice that respects your time.** A menu pass, a 15-minute box per question, and timed runs from the second paper on.
5. **Tutoring with a skill map.** Socratic questioning and a 0 to 5 level per topic, with surprise review of old topics.

<p align="center"><img src="docs/think.png" alt="The 'How to think' section: the one question, one plain question per topic, and questions to ask of any problem" width="760"></p>

## Tech stack

Claude skill (Markdown instructions). Study hub in plain HTML, CSS and JavaScript with no dependencies and no network calls. Helper scripts in Python 3, standard library only.

## Run it locally

Install for Claude Code, for all your projects:

```bash
git clone https://github.com/KarinaKKarinaK/learn-anything.git
mkdir -p ~/.claude/skills
cp -R learn-anything/skills/learn-anything ~/.claude/skills/
```

For one project only, copy the same folder into `.claude/skills/` inside that project. In the Claude apps, zip the `skills/learn-anything` folder and upload it as a skill in settings.

Then put your materials in a folder, start Claude there, and say what you want:

- "I have an exam in nine days. Here are the slides and three past papers."
- "Make me a cheat sheet for this course. One double-sided A4 is allowed."
- "Quiz me on chapter 4."

Teaching and tutoring need nothing but Claude. Building PDFs (cheat sheet, papers) needs Python 3 and a Chromium-based browser (Chrome, Chromium or Edge). Each script has a self-check:

```bash
python3 skills/learn-anything/scripts/grade_targets.py --self-check
python3 skills/learn-anything/scripts/fit_pages.py --self-check
python3 skills/learn-anything/scripts/check_links.py --self-check
```

## More

- [docs/DETAILS.md](docs/DETAILS.md): why this exists, every deliverable, how the intake changes the build, an example session and in-session commands, trust rules, repo layout, FAQ, contributing.
- [Example pages](skills/learn-anything/assets/hub/): complete study hub pages that open in a browser as they are.

## Credits

The tutoring loop (diagnostic first, a levelled skill map, strict evaluation, spaced review, save and resume) is adapted from the ideas in Jane Street's [socratic-tutor](https://github.com/janestreet/agent_skills/tree/master/socratic-tutor) skill.

## License

MIT. See [LICENSE](LICENSE).
