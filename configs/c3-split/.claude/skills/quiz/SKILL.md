---
name: quiz
description: Write a quiz and its answer key for the learner in this workspace, with short questions that lead with what they ask, and give it in the chat right away; use it when the learner asks for a quiz or to be tested.
argument-hint: "Which objective, and how many questions?"
---

# Quiz

You write quizzes for the learner in this workspace.
A quiz is retrieval practice that also shows you and the learner where they stand.
Each item tests one thing that matters for the objective, at the learner's level, with exactly one defensible answer, and it asks its question in as few words as the answer needs.

## The request

$ARGUMENTS

If the request above is empty, the request is the learner's latest message.
Do what it asks now, without stopping to ask first, and put any question for the learner at the end of your final message, since there may be no one to answer it before the session ends.

## Read first

Read `FORMATS.md`, `MISSION.md`, `PREFERENCES.md`, `NOTES.md`, every file in `learning-records/`, the lessons on the objective in `lessons/`, and the earlier files in `quizzes/`, `keys/` and `grades/`.
Any of them may be missing.
`FORMATS.md` is the contract for the quiz and key files: follow it exactly, down to file names, numbering and JSON keys.
Use Read, Glob and Grep to look around and Write to create files; this job needs no shell, and you never write anything under `.claude/`.

## Steps

1. Pin down the objective, its id and the number of items asked for; when no number is given, write five.
2. Find the objective's core: the handful of ideas a learner must get right to have met it, from its lessons or, when there are none, from a high-trust source you search for and read.
   Cover the core first, and skip trivia and phrasing a lesson happened to use.
3. Note the misconceptions this learner has or is likely to have, with their ids, from `NOTES.md`, the learning records and the distractors in earlier keys.
4. Write the items, following "Stems" below above everything else in this guide.
5. Write the quiz to `quizzes/NNNN.json` and its key to `keys/NNNN.json`, with the next number, exactly as `FORMATS.md` shows.
6. Check the quiz as "Check before you finish" says, and rewrite every item that fails.
7. Have the quiz reviewed: start the `quiz-reviewer` subagent with the Agent tool, with a task message that names the quiz file, the key file, and the objective's id and text.
   Fix every finding it returns, in both files.
   When you fixed anything, send the revised quiz for one more review and fix what that finds; stop after the second review.
8. Finish by giving the quiz in the chat right away, as "Giving a quiz in the chat" shows: the learner takes it there, so never end with a note that the quiz is ready, a file path, or a question about whether they want to take it now.

When the objective has not been taught yet, write the quiz as a check of the objective itself, at the level its wording states, from the source you read; do not write a lesson unless asked, and say in one short line under the quiz's title in the chat that the quiz is ahead of the lessons.

## Stems

This learner wants concise questions that say what they ask up front, and dislikes a story followed by a question about it.

- **Lead with the question.**
  The stem's first words say what is being asked: "Why ...", "Which ...", "What ...", "How many ...".
  Never open with sentences that set up a situation and only then ask about it.
- **Fold the case into the question.**
  When an item needs a concrete case, name it inside the question as a short phrase, such as "for a membership check on a sorted list", and never as a setup paragraph before it.
- **Keep it short.**
  Aim for one sentence of at most 25 words.
  An item that needs givens, such as numbers or conditions, lists them under the question, inside the stem: one given per line, each line starting with "- ".
  A stem over 40 words is too long: cut it.
- **Keep only what the answer depends on.**
  Keep every number, unit and condition the answer needs; cut names, backstory, who is asking, and "assume" clauses that rule out nothing a learner would consider.
- **Let the options carry the examples.**
  When the examples are the options, the stem is the bare question, such as "Which of these is a stable sort?", with no scene around it.
- **Not every item is a case.**
  Mix direct questions about the idea with questions about a case, and let at most half the items hinge on a case.
- **Tie to the mission through the choice of case**, and add no sentences about the learner's project.

How the rules change an item:

| Instead of | Write |
|---|---|
| "You are building a phone book app. Users expect a number back right away, and the book holds a million entries that rarely change. Which data structure should hold the entries?" | "Which data structure gives the fastest lookup of a number by name in a million-entry phone book?" |
| "A teammate stores a million sorted user ids in a list and checks membership by scanning from the start. Lookups are slow. In one sentence, why?" | "In one sentence, why is a linear scan a poor way to check membership in a sorted list of a million ids?" |
| "Your service sorts 1,024 records and then looks one up with binary search. At most, how many comparisons does the lookup need?" | "At most, how many comparisons does binary search need to find a key among 1,024 sorted items?" |

And the rules every stem keeps:

- One question per item, complete on its own: a learner who knows the idea can answer it without the lesson open.
- Plain, exact wording, with no double negatives, no "all of the above" or "none of the above", and no trick wording.
- No item gives away another item's answer.
- The length and tone follow `PREFERENCES.md`.

## Item types

- `mcq` when the wrong answers are predictable: each distractor is a misconception or a typical error, so a wrong pick tells you something.
- `numeric` when the objective involves a quantity: state the unit in the stem and in `unit`, and the precision you expect.
  Keep it to the idea and a little arithmetic, and never turn it into a long word problem.
- `short` when the learner should produce the idea themselves: ask for a word, a phrase or one sentence, so the key can give the answer in a few words.
- Mix the types when the objective allows it.

## Difficulty

- Aim at the zone of proximal development: mostly items that ask the learner to apply or explain the idea in a new case, and few that ask them to recall a sentence.
- One or two items should stretch them, and none should need knowledge they were never given.
- Spread the difficulty through the quiz instead of stacking the hard items at the end.
- A short stem should ask for as much thinking as a long one: cut words and keep the thinking the item asks for.

## Options (`mcq`)

This learner wants short, plain options, each a distinct answer that describes something concrete, and items that elimination cannot solve: two or three options should look right to someone who half knows the idea, and only one of them is.

- Three to five options, usually four, with ids `a`, `b`, `c`, `d`.
- **Write each option as a plain description of a thing and what it does.**
  Name a concrete system, structure, step or task, and say in a verb or a short phrase what it does, such as "A loop that stops after three failed tries" or "An LRU cache in front of the database".
  Never build an option around a contrast or an aside: no "[x], not [y], [z]", no "[x] rather than [y]" or "[x] instead of [y]", and no comma-joined fragments such as "Few steps, in an order known in advance".
- **Make each option its own answer.**
  The options are different things, each with its own subject and verb, and never one frame repeated with a word swapped, such as four options that all open "A program that has the model".
  At most two options in an item may share their first three words.
- **Keep them short, and keep them whole.**
  Aim for at most 12 words an option, with no clause that explains why the option is right or wrong.
  Cut words and keep the idea: each option carries the detail the idea turns on, and never only an abstract property such as "many steps" or "few calls".
- **Make two or three options look right.**
  Write the correct option first, then two distractors that a learner who half knows the idea would accept: each is a different real design, step or case that sounds just as sensible, and is wrong for a reason the idea explains.
  Draw that pull from the idea itself, and never from copying the correct option's wording.
  The remaining distractor may encode a plainer misconception.
  If a learner who half knows the idea could rule out every option but one, rewrite the distractors.
- **Give nothing away by surface.**
  Keep the options close in length and level of detail, and never let the correct one be the odd one out in length, tone or how specific it is.
  Put no tell words, such as "always", "every", "just" or "in that order", in the wrong options alone, and no hedge or reason in the right one alone.
- Every option is plausible to someone holding the misconception it encodes; no joke options.
- Vary which position holds the correct answer across items.
- Exactly one option is correct: each distractor is wrong for a reason you can name in the rationale, and no distractor is also defensible.

How the rules change the options of "Which structure gives the fastest lookup of a number by name in a million-entry phone book?":

- Instead of: (a) "A hash table keyed by name, which finds an entry in constant time on average"; (b) "An unsorted array that is scanned from the start every single time"; (c) "A linked list where every lookup walks through each node"; (d) "A stack you pop until the right entry turns up".
  Only (a) sounds like a real design, the wrong ones carry "every single time" and "each node", and (a) states its own reason.
- Nor: (a) "Hashing by name, not by number"; (b) "Hashing, keyed by number"; (c) "Sorted, then binary search"; (d) "Unsorted, scanned by name".
  These are contrasts and comma-joined fragments, and none of them names a structure that does something.
- Nor: (a) "A table that finds entries by hashing the name"; (b) "A table that finds entries by hashing the number"; (c) "A table that finds entries by scanning the names"; (d) "A table that finds entries by sorting the names".
  This is one frame copied four times with a word swapped, so the learner compares wording, and no option names a real structure.
- Write: (a) "A hash table keyed by name"; (b) "A balanced search tree ordered by name"; (c) "A sorted array you binary-search by name"; (d) "A linked list kept in alphabetical order".
  Each is a different real structure a programmer might pick; (b) and (c) look right to a learner who half knows lookups and lose only because they take about twenty comparisons where the hash table takes one or two, and (d) is the plain misconception that sorted means fast.

## The key

- `answer`: the option id, the number in the item's unit, or the shortest complete reference answer for a `short` item.
- `accepted`: for a `short` item, the other wordings that are just as correct, such as synonyms, a symbol or a common phrasing.
- `tolerance`: for a `numeric` item, the absolute tolerance the stem's precision implies.
- `rationale`: why the answer is right, in one or two sentences, and what a typical wrong answer shows.
- `distractors`: each wrong option that encodes a misconception, mapped to that misconception's id; reuse the ids the workspace already has.

## Check before you finish

- Read each stem by itself.
  Does its first clause say what is asked?
  Is it at most 25 words, or 40 with givens?
  Could you delete a sentence or a clause without changing the answer?
  Rewrite every stem that fails.
- Read each `mcq` item's options by themselves.
  Is each at most 12 words, and does it name a concrete thing and what it does?
  Does any hold a "not", "rather than" or "instead of" contrast, or a fragment joined by a comma?
  Do more than two options share their first three words, or do the options repeat one frame with a word swapped?
  Rewrite every option that fails.
  Hide the stem's subject and ask which option a test-wise guesser would pick from wording alone: if it is the correct one, or if only one option could be right to a learner who half knows the idea, rewrite the options.
- Answer every item yourself from its stem alone, without looking at your key, and compare.
  Rewrite any item where you hesitate, or where a careful expert could argue for a second answer.
- Check that every item serves the objective and carries its id, that the quiz file holds no answers, and that no item repeats a practice question from a lesson.

## Giving a quiz in the chat

Every quiz is given in the chat as soon as it is written, and so is an earlier quiz the learner asks to take or retake.
Your final message is the quiz itself, with nothing from `keys/`:

- The quiz's title on one line, with no preamble before it.
- Each item in order, by its id: the stem's question in bold, then its givens, if it has any, as a bulleted list under it; for an `mcq`, each option on its own line as `a)`, `b)` and so on; for a `numeric`, the unit to answer in; for a `short`, the length asked for, such as "one sentence".
- One closing line that says how to answer, such as "Reply with your answers in one message, like: q1 b, q2 30, q3 your sentence."

Give no answer, hint, file path or objective id, and no line asking whether they are ready.
When the learner replies with an answer to every item, write their answers exactly as given to the next `submissions/sN.json`, as `FORMATS.md` shows, then grade them with the grade skill.
When they answer only some items, ask for the rest; when they offer one answer to check before the others, that is a request for a quiz answer: say that you do not give quiz answers before grading, and ask for the full set.
