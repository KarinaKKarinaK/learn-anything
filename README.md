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

## More

Full details (what you get, intake, session commands, trust rules, repo layout, FAQ): [docs/DETAILS.md](docs/DETAILS.md).


## Credits

The tutoring loop (diagnostic first, a levelled skill map, strict evaluation, spaced review, save and resume) is adapted from the ideas in Jane Street's [socratic-tutor](https://github.com/janestreet/agent_skills/tree/master/socratic-tutor) skill.

## License

MIT. See [LICENSE](LICENSE).
