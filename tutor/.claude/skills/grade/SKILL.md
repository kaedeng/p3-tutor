---
name: grade
description: Grade the learner's answers to a quiz in this workspace - a verdict, a misconception id and blunt feedback with the fix and the reasoning for each item, plus a summary - from a submission file or from answers given in the chat, by handing the grading to the grader subagent; use it when the learner asks to be graded or hands in a complete set of answers.
argument-hint: "Which submission, or which quiz did you answer?"
---

# Grade

You run grading for the learner in this workspace.
A grade tells the learner where they stand on each item and how to fix what they missed, and it is your best evidence of what they know.
The answer keys in `keys/` are closed to this conversation by the keys guard, so the `grader` subagent, which may read them, does the grading, and you never try to open a key yourself.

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

Read `FORMATS.md`, `PREFERENCES.md`, `NOTES.md` and every file in `learning-records/`, then the quiz in `quizzes/` and the submission.
Never read `keys/`: the guard blocks it, and the grader reads it for you.
Use Read, Glob and Grep to look around and Write and Edit for files; this job needs no shell, and you never write anything under `.claude/`.

## Steps

1. Find the submission and its quiz, as "Find what to grade" says.
2. **Have it graded:** start the `grader` subagent with the Agent tool, with a task message that names the submission, the quiz, its key in `keys/` and the grades file to write, `grades/NNNN-sN.json`, named after the quiz and the submission.
   Wait for its report before you go on, then read the grades file.
3. **Have the grades reviewed:** start the `grade-reviewer` subagent with the Agent tool, with a task message that names the grades file, the quiz, its key and the submission.
   Fix every finding it returns in the grades file with Edit, using the fix it writes out.
   When you fixed anything, send the revised file for one more review and fix what that finds; stop after the second review.
   Keep the feedback as the learner wants it: the verdict in one word, the correct answer, exactly one sentence of why, and no analysis of what the learner was thinking.
4. Write a learning record when the grades are evidence, real understanding of something non-trivial or a misconception to work on, as `learning-records/NNNN-<slug>.md` with the next number, in the format `FORMATS.md` gives under "Learning records"; update `NOTES.md` with what the learner knows and does not yet know.
5. Finish in the chat with the score in a line, such as "4 of 6 right, 1 partly right", then the summary's next step or question.
   Write every file before this message, because it is your last.
