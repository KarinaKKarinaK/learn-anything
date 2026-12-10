# The method: big picture first

Use this for the chat explanation, the topic breakdown and every hub page.

## 1. The one question

Find the single question the whole subject keeps asking. Write it in plain words, as a question a curious friend would understand.

How to find it: look at what the exam questions have in common once the details are stripped away. What does every one of them make you produce, and under what constraint?

Examples of the shape (write your own from the learner's material):

- Algorithms: "How do I get the best or a valid answer without trying every possibility?"
- Operating systems: "Many programs want the same limited thing. What rule shares it safely and fast?"
- Probability: "I cannot know what will happen. How do I measure how likely each outcome is, and update that when I learn something?"
- Organic chemistry: "Where are the electrons, and where do they want to go?"
- Contract law: "Was a promise made that the law will enforce, and what happens now that it was broken?"

Test it: can each topic be phrased as a special case of this question? If one cannot, the question is too narrow.

## 2. One plain question per topic

For every topic, one line: the question that topic answers, in everyday words, plus what you do when the answer is yes.

Shape: **Topic:** "Plain question?" What you do about it.

Example: **Dynamic programming:** "If I knew the answer to a slightly smaller version, could I finish in one step?" If yes, write that step down and fill a table from small to large.

Keep each to two sentences. If you need jargon to state it, you have not understood the topic well enough yet. Reread the material.

## 3. Questions to ask of any problem

Three or four questions, in a fixed order, that turn an unfamiliar problem into a known type. They should work on every problem in the subject. A common shape:

1. What must I output? (A number, a proof, a design, a decision.)
2. What rule must it obey, and what makes one answer better than another?
3. Which topic's plain question fits?
4. What does a marker want to see? (Formula, then numbers, then the conclusion in words.)

## 4. Why it matters to this learner

A short list tying topics to things in the learner's profile: their degree, job, project or interests. Concrete, one line each, no selling. If a link is weak, leave it out.

## 5. Concept map

A small diagram of how topics connect: what feeds what, what contains what, what is an alternative to what. Choose the shape that is true for the subject (a ladder, nested sets, a pipeline, a tree). Draw it as inline SVG in a hub page or describe it as a short list in chat.

## 6. Read-the-question table

This is the most valuable table for learners who lose time working out what a question wants.

| The question says | It is this type | First line to write |
| --- | --- | --- |
| a phrase lifted from real questions | the topic or method | the opening sentence of a full-mark answer |

Rules:
- Build it from the learner's own past papers, homework and tutorials where they exist. Use the real verbs and phrases.
- Include "is" and "is not" forms separately when they need different methods (show X holds: construct something; show X fails: argue by contradiction).
- 10 to 25 rows. Order by how often the type appears.

## 7. Topic blocks

One block per topic, ordered by weight in the assessment (or by dependency when there is no exam). Every block has the same parts, in this order:

1. **Idea:** one or two plain sentences and an analogy taken from the learner's own world (see "Analogies from the learner's world").
2. **Formal statement:** the definition, theorem or formula, in the course's notation.
3. **How to spot it:** the keywords or situation that signal this topic.
4. **Answer template:** a fill-in-the-blank model answer in the wording a marker expects, with blanks where the specifics go. For calculations: the numbered steps in marking order.
5. **Worked examples:** one or two exam-style questions with the question visible and the solution hidden until asked for. Take them from the learner's materials where possible and say which.
6. **Traps:** the two or three mistakes people actually make.

Keep prose short. Depth goes into the template and the worked examples.

### What a good answer template looks like

- It is copyable: the learner fills blanks, they do not compose.
- It carries the marks: each step a marker awards points for is a line.
- It includes the lines people forget: the base case, the "no solution" case, the units, the final sentence that states the conclusion.
- It names the direction of an argument when direction matters (which thing is assumed, which is derived).

## 8. The click loop

Per topic, three steps and then stop:

1. Read the idea in plain words.
2. Read one worked example slowly.
3. Do one example alone.

Then move on. Understanding first, speed later. The learner will tell you when it clicks; when it does, record what made it click in the profile and use more of that.

## 9. Practice papers: the time box

Learners often spend a whole day on one paper because they try to understand everything before writing anything. Enforce this from the first paper:

1. **Menu pass (10 minutes per paper).** Read every question. For each, write only its type and the first line of the answer. Do not solve.
2. **Time box per question (default 15 minutes).** 5 minutes attempting it with the template, then read the solution, then close it and rewrite the answer from memory.
3. **Timer rings, move on.** Mark the question and return in the evening review.
4. **From the second paper on:** full timed run under exam conditions, then mark it.

The first paper happens on the first study day of the subject, never the night before.

## 10. Free marks and the stuck routine

Collect, for the subject, the habits that earn marks regardless of the question:

- State the method before using it.
- Define every symbol and function you introduce.
- Cover the no-answer or impossible case.
- End with one sentence that states the result (and its units, cost or running time).
- Attempt every part; later parts can usually assume earlier ones.

And a stuck routine, for when the learner blanks:

1. Rewrite the input and the wanted output in your own symbols.
2. Find a keyword and match it in the read-the-question table.
3. Open that topic's template and fill the blanks in order.
4. If nothing fits, write a slow but correct method and say what it costs.
5. Move to the next part.

## Analogies from the learner's world

A generic analogy explains. One from the learner's own world sticks. The profile lists what they work on, study and enjoy; use it.

- **Pick the source on purpose.** For each topic, ask: which thing this learner already knows has the same shape? A backend developer gets queues and caches. A chess player gets search trees. A cook gets recipes and scaling. Someone strong in another subject gets a bridge from that subject.
- **Map it part by part.** Say what each piece of the analogy stands for ("the waiter is the scheduler, the tables are the processes"). An analogy with no mapping is decoration.
- **Say where it breaks.** Every analogy fails somewhere. One line on where, so it does not create a misconception.
- **Then the formal version,** in the course's notation. The analogy is the way in. The exam answer is still written the course's way.
- **Use it in breakdowns too.** The one question, the concept map labels, worked example scenarios and widget presets can all use their world. Exam-style practice questions keep the exam's own style.
- **Vary the source.** Do not force every topic through one hobby. If nothing fits well, use a plain everyday analogy.
- **Check it landed.** Ask the learner to explain the idea back without the analogy. Record analogies that worked or fell flat in the profile and reuse the good ones.
- **Never invent facts about the learner.** Use only what memory or the learner says. If you are guessing at an interest, ask.
