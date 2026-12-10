# Study hub

A small local website for the learner: one overview page and one page per subject. It opens from disk and works offline.

Build it when the learner has several subjects, more than a few days, or asks for a page. For one topic in one sitting, chat is enough.

## Files

Copy `assets/hub/` into a `study-hub/` folder next to the learner's materials:

```
study-hub/
  hub.css        shared styles (do not fork per page)
  hub.js         nav highlight, section spy, saved tick boxes, skill bars
  index.html     overview, from index.template.html
  <subject>.html one per subject, from subject.template.html
```

The two templates are small, complete examples. Save them as `index.html` and one `<subject>.html` per subject, replace all of their content, and update the nav links on every page. The file links inside the templates are placeholders and will not resolve until you point them at the learner's real files.

Rules:
- No external CSS, JS, fonts or images. Vanilla JavaScript only, inline at the end of each page after `hub.js`.
- Links to the learner's files are relative and URL-encoded (`%20` for spaces), so they open from disk.
- Set `<body data-subject="s1">` (s1 to s6) to give each subject page its own header tint.

## Overview page (`index.html`)

1. **Where you stand:** one card per subject with the exam date, a progress bar of points banked with lines at each grade cutoff, the score needed for each target, the one question, and what is allowed. In learn-a-topic mode, show the skill map bars here.
2. **Honest targets:** a table of how realistic each target is and what to aim for.
3. **Your method:** written from the learner profile, with examples and analogies drawn from what they work on and enjoy. What makes things click for them, what blocks them, and the rules that follow (big picture first, the click loop, the time box for papers). Use their own words. This section is never generic.
4. **Plan:** the day-by-day table with tick boxes, matching the calendar if one was used.
5. **Why the hard ones matter:** for subjects the learner dreads, a few concrete lines tying them to what the learner cares about.
6. **Files:** links to cheat sheets and packs.

## Subject page: nine sections, fixed order

Use these ids so navigation and other pages can link in.

| id | Section | Contents |
| --- | --- | --- |
| `exam` | Exam facts | Date, time, place, length, what is allowed, coverage, what to bring. Then where the learner stands: banked points, needed score per target, the progress bar. (In learn-a-topic mode: goal, deadline, starting map.) |
| `think` | How to think | The one question, one plain question per topic, the questions to ask of any problem, why it matters to this learner, and an inline SVG concept map. The most important section. |
| `read` | Read the question | The table: question says, it is this type, first line to write. |
| `topics` | Topic by topic | One block per topic in the fixed format from the method: idea, formal statement, how to spot it, answer template, worked examples (solutions hidden), traps. |
| `play` | Widgets | At least four interactive widgets for the hardest ideas. |
| `papers` | Papers and materials | Local links grouped as questions only, with solutions, mock papers, cheat sheet. One line on how to use each group. |
| `videos` | Videos | 8 to 15 links, each with one line on what it explains and when to watch it. |
| `exec` | Exam execution | Time budget per question, order of attack, free-mark habits, the stuck routine, and this subject's study blocks with tick boxes. |
| `selftest` | Self-test | 10 to 15 quick questions with hidden answers, mixing topics. |

Under the page title, put a row of links to these sections (class `sub`).

## Components (classes in `hub.css`)

| Class | Use |
| --- | --- |
| `.card` | A subject on the overview. Add `.s1` to `.s6` for the subject colour. |
| `.meter` | Progress bar: `<div class="meter"><i style="width:31%"></i><b style="left:50%" data-l="C"></b></div>` |
| `.skill` | Skill map row: `<div class="skill" data-level="3"><span>Topic</span></div>` (levels 0 to 5) |
| `.think` | Big-picture boxes: the one question, per-topic questions, questions to ask |
| `.tpl` | Answer template. Labelled automatically. |
| `.tell` | How to spot it |
| `.trap` | Common mistakes |
| `details` | Worked example or self-test answer, hidden until opened |
| `.widget` | An interactive widget: inputs, a button, an `.out` area |
| `.files` | A list of file links |
| `.plan` | The plan table; tick boxes are `<input type="checkbox" data-k="unique-key">` and are remembered |
| `.pill` | Small tag; `.ok`, `.warn`, `.bad` variants |

## Widgets

Pick the ideas that are hardest to see on paper and make them move. Good kinds:

- **Steppers:** run an algorithm or procedure one step at a time and show the state (a table, a tape, a tree, a frame list).
- **Calculators that show the working:** the formula, the numbers substituted, then the result, the way a marker wants it written.
- **Simulators:** edit the input and watch the outcome change.
- **Trainers:** a prompt, a choice, immediate feedback with the reason (for direction-of-argument and classification skills).

Each widget needs: sensible defaults, preset examples from the learner's own papers where possible, input validation with a plain error message, and one line saying what to notice.

Test the widget logic against known answers from the materials before shipping (run the functions under Node or in a headless browser). Say in the report which inputs were tested.

## Videos

Use web search to find well-known explanations. Include a direct link only if it appeared in results you saw. If you cannot verify one, link a search for the concept and label it "search". Never invent a video ID. Say in the report that titles were checked but content was not watched.

Do not copy images from other sites. Draw diagrams yourself as inline SVG.

## Design rules

The look is defined in `hub.css`; keep pages consistent with it.

- **Calm page, one loud element.** The dithered, grainy sky band behind the page title is the only decoration. Everything below it is quiet.
- **Type:** a classical flared display face for headings and a clean sans for text, both from system fonts so the hub works offline. Sentence case everywhere. No all-caps labels.
- **Colour:** pale sky background, white cards, one cobalt accent for progress and links, one warm ember accent for the big-picture boxes, sand behind them. One colour per subject, used for its header tint and its bar.
- **Cards** sit in a soft frame with a gentle shadow. Tables are rows, not grids.
- **Readable measure:** body lines stay under about 74 characters. Sections are separated by space, not rules.
- **Every box has one job** and looks the same everywhere: thinking boxes are sand with an ember bar, templates are white with a dark outline, tells are blue, traps are red.
- **Dark mode** follows the system setting. Print hides navigation.
- Motion only answers the learner: opening an example, ticking a box. Nothing animates on its own.

Writing on the pages follows the same rules as chat: plain words first, short sentences, no hype, no flattery, no filler headings.

## Verify

- Open each page in a headless browser and screenshot it. Look at the top, one topic block and the widgets.
- Confirm no console errors and that each widget's default output is correct.
- Run `python3 scripts/check_links.py study-hub/` and fix or explain every missing target.
- Check the plan on the overview matches the plan anywhere else it lives.

## Report

Pages built, widgets and what they were tested against, which video links are verified and which are searches, links that do not resolve yet and why, what came from general knowledge.
