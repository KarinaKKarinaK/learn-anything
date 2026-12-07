# Grade targets and the day plan

## Grade targets

The learner should know exactly what score they need on what is left.

Formula: `needed = (cutoff - banked) / weight_of_remaining_assessment`

- **banked** = sum over graded items of score percentage × weight.
- Ungraded work: assume the learner's usual level, and say so.
- **cutoff** = the overall score for each grade. Use the course's published cutoffs. If none are published, use planning numbers, label them as planning numbers, and say real cutoffs may differ.

Run `scripts/grade_targets.py` so the arithmetic is not done by hand:

```bash
python3 scripts/grade_targets.py --banked 31 --weight 60 --cutoff C=50 --cutoff B=70 --cutoff A=85
```

or give the components and let it compute the banked points:

```bash
python3 scripts/grade_targets.py --item quizzes:20:55 --item assignments:20:100 --weight 60 --cutoff B=70
```

Report, per target: the needed score, and one of "already reached", "realistic", "hard", "out of reach". Also report:

- every assumption (ungraded work, dropped lowest scores, blank entries)
- how the number moves if an assumption is wrong
- special rules (a minimum on the final, a bonus, a replaced midterm)

Be honest when a target is out of reach. Then say what is still worth aiming for.

## Prioritise across subjects

When there are several exams, time goes where it moves a grade:

1. Subjects where the target is within reach but not yet safe.
2. Subjects at risk of failing.
3. Subjects where the target is already nearly secured: enough to keep it.

A subject the learner dreads gets short daily sessions from the start, not one long cram at the end.

## Build the plan

Inputs: exam dates and times, hours per day, fixed commitments, the paper inventory.

Rules:

- **Check the calendar first** if you can read it. Plan around work, travel, deadlines and other fixed events. Never schedule over them.
- **Blocks:** two or three per day, each 2 to 3.5 hours, with real breaks. Hardest subject in the first block.
- **Two or three subjects per day** at most.
- **Papers:** the first paper in a subject happens in its first block, using the time box rule. Timed full runs come from the second paper on.
- **Paper inventory:** list every real past paper and every mock, and assign each to a block. If there are not enough papers for the plan, generate more or say the plan has gaps. Do not schedule a paper that does not exist without a stated fallback.
- **Day before an exam:** one clean timed run in the morning at the exam's own start time if possible, weak spots only after that, stop early, pack, sleep.
- **Exam day:** a light warm-up only. Arrive early.
- **After an exam:** rest before the next block.

Each block names its subject, the exact paper or topics, and how to do it ("timed, then mark", "time box, sheet open").

## Put it on a calendar

If a calendar tool is available and the learner asks for it:

- Read existing events for the whole period first.
- Create one event per block. Title: subject plus the exact task. Description: how to do it and where the file is.
- Use one colour per subject.
- Do not edit or delete the learner's existing events. If something conflicts, schedule around it and tell them.
- Afterwards, list what was created and which days fall short of the plan and why.

If no calendar tool is available, put the plan in the study hub overview with tick boxes.

## Keep it in sync

When a paper turns out not to exist, a day is lost or the skill map changes, update the plan in every place it lives (calendar, hub, chat) in the same step.
