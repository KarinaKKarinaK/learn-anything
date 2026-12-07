# Cheat sheet

A sheet the learner can find things on in seconds under stress. Size it to exactly what the exam allows.

## First: the rule

| Exam rule | Build |
| --- | --- |
| N sheets, double sided | 2N pages |
| N sheets, single sided | N pages |
| Handwritten only, or a bonus for handwriting | Still build the printed sheet as the master copy. Keep it text and simple tables so it can be copied by hand. Star the boxes worth copying first. |
| Open book | A lookup pack: no page limit, readable font, an index on page 1. Aim for 6 to 10 pages; a longer pack is slower to search. |
| Closed book, nothing allowed | A one-page memory sheet to learn from, plus self-tests. Say clearly that it cannot be brought in. |
| Unknown | Build one double-sided sheet, mark the rule "unconfirmed" in the report, and tell the learner to check. |

## What goes on it

In this order of priority:

1. **Find it fast** box, top left of page 1: the colour legend and keyword lines ("question says X, go to box Y").
2. **Templates**, one per question type, in a strong border: fill-in-the-blank model answers in the wording a marker expects. For calculations, the numbered steps in marking order with one tiny worked example.
3. **Reference**: every formula, definition, table and running fact the exam can call on, in the course's notation.
4. **Could come up** boxes: unseen variants and the first idea to try for each.
5. **Stuck? still write these**: what earns partial marks when the learner blanks.
6. **Key phrases**: sentences that pick up marks on any question of a type.
7. **Common mistakes**: a checklist to run before moving on.

Plain-words one-liners sit above formal statements where space allows.

Build it from the learner's materials and past papers. Add the mark scheme's steps where a marking scheme exists. Remove anything the course does not teach. Label nothing as from the course that is not.

## Layout

Start from `assets/sheet/sheet.template.html`.

- A4 pages (or Letter if that is what the learner prints on), 3 or 4 columns, small boxes.
- One colour per topic, used on box headings. Templates get a strong dark border in addition.
- A header bar per page naming what is on it.
- Boxes may continue into the next column so no column ends with empty space. Keep code blocks, table rows and list items whole.
- Plain HTML with `<sup>`, `<sub>` and Unicode symbols. No external fonts, no maths library, no network resources.

## Fit it to the pages

The sheet must be exactly the allowed number of pages with no overflow, at the largest font that fits.

```bash
python3 scripts/fit_pages.py sheet.html --out sheet.pdf --min 6 --max 8.5
```

The script tries font sizes from large to small, per page, and keeps the largest at which no column overflows. Then it prints the PDF.

Font guide for a printed sheet: 7 to 8pt is comfortable, 6.5pt is dense but readable, 6pt is the floor. If the content needs less than 6pt, cut lower-value content. Do not shrink further. For a lookup pack, stay at 7.5pt or above.

## Verify

- Page count is exactly right and the fit script reports zero overflow on every page.
- Render every page to an image and look at it: nothing clipped, no heading stranded at the bottom of a column, symbols rendered correctly.
- Recompute every worked example. Check every formula against the materials. A wrong formula on a cheat sheet is worse than a missing one.
- Tell the learner to test-print one page at 100% scale ("actual size", not "fit to page") before printing the rest.

## Keep it stable

Once the learner starts practising with the sheet, avoid moving boxes around. Knowing where things are is half its value. Make additions in place, and tell them what changed.

## Report

Pages and font sizes per page, the list of boxes, what was read to build it, what came from general knowledge, and what is unconfirmed (the allowance, a convention).
