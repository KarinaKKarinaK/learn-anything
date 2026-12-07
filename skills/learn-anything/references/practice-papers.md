# Practice papers

Two jobs: write new mock papers, and make questions-only copies of papers that have the answers printed in.

## Mock papers

### Decide the model

| Materials available | How to build the mock |
| --- | --- |
| Real past papers | Copy their structure exactly: duration, number of problems, point split, question types, sub-part marks, cover instructions. New scenarios and numbers, same skills. |
| No past papers, but tutorials, homework or quizzes with solutions | Infer the question types and depth from those. State on the cover that the format is inferred. |
| Only slides or a textbook | Standard exam-style questions per topic, weighted by lecture time. State that the format is a guess. |
| Nothing | Ask for a topic list. Build a general paper and say it is not based on the course. |

Before writing, read the model papers in full, with solutions and marking schemes, and write down: the structure, the recurring types, the marks per type, the conventions.

### Coverage across papers

Plan a set, not one paper at a time. Across two or three mocks, every examinable type should appear, in both directions where a skill has two (build it and prove it cannot be built; compute forward and work backward). Never repeat a source question verbatim. If the learner has a weak spot on the skill map, weight it up.

Match difficulty honestly. If the real papers are hard, the mocks are hard.

### Each paper has two files

**Questions**
- Cover page: subject, "Mock paper N", time allowed, total points, instructions, what is allowed, a marks table.
- Marked clearly on the cover: "Practice paper for revision. Not an official examination paper."
- If the real format is unconfirmed, a box on the cover says so.
- Any assumed facts and conventions are stated in the question (tie-breaking, rounding, which results may be used without proof).
- Answer space after each part.

**Solutions**, for every part:
1. A model answer written as a full-mark exam answer, with every intermediate step.
2. **Marking notes:** what each mark is for.
3. **How to spot it:** the keyword and the first line to write.
4. **Common mistakes.**

Start from `assets/paper/paper.template.html`. Draw tables, graphs and diagrams as HTML or inline SVG. No external resources.

### Verify

This is the part that makes a mock trustworthy.

- **Numbers:** generate every numeric answer with a script and paste the script's output into the solution. Then have a second, independent script (written differently, brute force where possible) recompute the key answers and compare.
- **Constructions:** test them. Automata and grammars against all short strings, algorithms against random small inputs, reductions against random instances, code by running it, including under stress if it is concurrent.
- **Multiple choice:** exactly one option is correct; say briefly why each other option is wrong.
- **Design datasets** so there are no accidental ties unless the tie rule is stated.
- **Proofs:** cannot be machine-checked. Check by hand, and if you are not certain a claim is true, change the question to one you can solve with certainty.
- **Look at the output:** render pages to images and view the cover, every diagram and at least one page per question type.

### Build

HTML to PDF with a headless Chromium-based browser:

```bash
chrome --headless=new --disable-gpu --no-pdf-header-footer --print-to-pdf=OUT.pdf file:///ABS/PATH.html
```

(`chrome` stands for the local binary: Google Chrome, Chromium or Edge.)

### Report

Files and page counts, the question list with points, which sources shaped the style, what came from general knowledge, what was verified by script and what by hand, and anything unconfirmed.

## Questions-only copies

A timed run is pointless when the answer sits under the question. If past papers have solutions printed in, make a questions-only copy and leave the original untouched.

1. Dump the text of each page with coordinates and render each page to an image. Look at the images to tell question from solution.
2. Find a reliable marker for where solutions start and end: a word such as "Solution" or "Answer", a colour, a box. Check the marker holds on several pages before trusting it.
3. Redact the solution regions so the text is deleted from the file, not just covered. Remove solution drawings in those regions, but never a figure that belongs to a question.
4. Verify three ways: no solution text remains; every question heading, sub-part label and point value in the original is still present; every page, viewed as an image, shows nothing cut and nothing left.
5. Report pages where you were unsure, and any leftovers (for example a title line that says "Solutions").

Name the copy after the original with "(questions only)" and keep both. Tell the learner to sit the paper from the copy and mark it against the original.
