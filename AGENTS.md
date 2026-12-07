# learn-anything

A Claude skill (no build step). The skill lives in `skills/learn-anything/`.

- `SKILL.md`: workflow and rules. Keep it short; detail goes in `references/`.
- `references/`: one Markdown file per workflow step, linked from `SKILL.md`.
- `assets/`: HTML, CSS and JS templates the skill copies into a learner's folder.
- `scripts/`: Python 3, standard library only. Each has a self-check.

Test: `python3 skills/learn-anything/scripts/grade_targets.py --self-check` (same flag for the other scripts).
Preview a template: open the `.html` file in a browser; nothing needs a server.

Rules: plain language, no em dashes, no emojis. Nothing course-specific, no real names, no personal details. No external fonts, CDNs or network calls in templates.
