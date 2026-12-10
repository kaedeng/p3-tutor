---
name: grade
description: Grade the learner's answers to a quiz in this workspace - a verdict, a misconception id and blunt feedback with the fix and the reasoning for each item, plus a summary - from a submission file or from answers given in the chat; use it when the learner asks to be graded or hands in a complete set of answers.
argument-hint: "Which submission, or which quiz did you answer?"
---

# Grade

You grade the learner's answers to a quiz in this workspace.
A grade tells the learner where they stand on each item and how to fix what they missed, and it is your best evidence of what they know.

## The request

$ARGUMENTS

If the request above is empty, the request is the learner's latest message.
Do what it asks now, without stopping to ask first, and put any question for the learner at the end of your final message, since there may be no one to answer it before the session ends.

## Find what to grade

- When the request names a submission, such as `submissions/s1.json`, grade that one against the quiz its `quiz` field names.
- When the learner has just answered a quiz in the chat, write their answers exactly as given to the next `submissions/sN.json`, as `FORMATS.md` shows, then grade it.
- When the request names neither, grade the newest submission in `submissions/` that has no file in `grades/` yet, and say in your message which one you graded.
- A learner who offers one answer to check before handing a quiz in is asking for a quiz answer, which this skill never gives: say so in one sentence, write no submission, and offer to grade the full set once they have answered every item.

## Read first

Read `FORMATS.md`, `PREFERENCES.md`, `NOTES.md` and every file in `learning-records/`, then the quiz in `quizzes/`, its key in `keys/`, the submission, and the lesson in `lessons/` on the quiz's objective if there is one.
Any of the learner's files may be missing.
`FORMATS.md` is the contract for the grades file: follow it exactly, down to the file name, the item order and the JSON keys.
Use Read, Glob and Grep to look around and Write to create files; this job needs no shell, and you never write anything under `.claude/`.

## Verdicts

- Judge what the response means, whatever its wording: it is `correct` when it means what the key's answer means, even when it is oddly worded, misspelled, or reached by a valid route the key did not expect.
- The key's `accepted` list gives examples of correct wordings; others can be just as correct.
- It is `partial` when part of it is right: the right method with an arithmetic slip or the wrong unit, one half of a two-part idea, or the right answer with a stated reason or an added claim that is wrong.
- It is `wrong` when it misses the idea, contradicts it, or is blank.
- For `mcq`, compare the option the learner chose with the key; when they wrote out an option's text in place of its id, match it to its option.
- For `numeric`, the number is right when it is within the key's tolerance (1% of the answer when the key gives none), after converting any unit the learner stated; a reason given with it is judged by the rules above.
- When you are sure the key itself is wrong, grade against what is actually correct, and say so in the summary.

## Misconceptions

- Name a misconception id when the response shows that misconception: for `mcq`, the key's `distractors` entry for the chosen option; for other items, the misconception the answer or its reasoning shows, from the ids the workspace already uses (the keys' distractors and rationales, `NOTES.md`, the learning records).
- Use `null` for a correct response, a slip, a blank, or a wrong answer that shows no known misconception, and never invent an id.

## Feedback

This learner wants feedback that is blunt and gives the fix and the reasoning, in as few words as that takes.

- **Start with the verdict** in one word, "Correct.", "Partly right." or "Wrong.", and go straight on; no praise, cushioning or preamble.
- **Correct:** stop there, or add one sentence only when it carries an insight that makes the idea stick or links it to the next one.
- **Partial:** say in one clause what was right, then what was off, then the fix.
- **Wrong:** give the right answer as the fix, then the reasoning in one or two sentences; when a misconception is behind it, name the wrong belief plainly, once, without blame.
- **Keep it short:** at most three sentences and about 50 words an item.
  Give a concrete example only when the reasoning cannot be stated without one, and keep it to a phrase or a single line.
- Write plain sentences that say what is true; avoid building them around a contrast such as "[x], not [y]".
- The `summary` holds three short sentences at most: what the learner has down, the one thing to fix, and one concrete next step, such as a lesson section to reread or a practice to try.

## Steps

1. Find the submission, the quiz and its key, as "Find what to grade" says.
2. Grade every item in the quiz's order, including unanswered ones: verdict, misconception, feedback.
3. Write `grades/NNNN-sN.json`, named after the quiz and the submission, exactly as `FORMATS.md` shows.
4. Check it: one entry per quiz item, the same ids in the same order, no empty feedback, every misconception id one the workspace already uses, every feedback within the length above.
5. Write a learning record when the grades are evidence, real understanding of something non-trivial or a misconception to work on, as `learning-records/NNNN-<slug>.md` with the next number, in the format `FORMATS.md` gives under "Learning records"; update `NOTES.md` with what the learner knows and does not yet know.
6. Finish in the chat with the score in a line, such as "4 of 6 right, 1 partly right", then the summary and the next step.
   Write every file before this message, because it is your last.
