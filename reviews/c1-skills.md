# Reviews: c1-skills

Your quick rounds while you build `c1-skills`, and then its major review, once you have snapshotted it and made its full run.
In this step no round adds a subagent, because subagents arrive in `c2-review` and `c3-split`: a round changes or adds a skill, or makes another change the skills need, such as an allow rule (Kind `other`).
Your first round can start from the tutor as it ships, so the baseline is the output without your first change.
The major review covers all four jobs, and its previous step is `c0-baseline`, so compare with your baseline runs.
What it finds becomes the checklists of your reviewer subagents in `c2-review`, so be specific.
`reviews/README.md` says how to write each part.
A rating on every criterion and What the next step should fix make the major review complete; the lines under each rating, Live tries and Compared with the previous step are optional, and you may leave their markers as they are.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/_live/20261210-005558-agent-architecture-m30-r1, a quick run

**My thoughts:**

questions are pretty long and wordy for no reason, just be concise about what you're asking. ex. q1: you can just say "What is an example of an agent in a makerspace machine" and go from there. all of these questions are pretty much like "[example], [question about example]", i'd rather you do like a reverse, ex. "why is using a fixed workflow inefficient for [x] scenario".

**What changed:**

- Kind: new skill
- Files: tutor/.claude/skills/quiz/SKILL.md
- Why: Quizzes were still written by /teach, whose guide put a scenario before every question; a quiz skill of its own makes each stem lead with the question, folds any case into it as a short phrase, caps stems at 25 words (40 with givens), and lets at most half the items hinge on a case, as these thoughts ask.

### Round 2

**Run:** bench/runs/_live/20261210-011953-agent-architecture-m30-r1, quiz only

**My thoughts:**

r1's change is better.
answers seem a little wordy still.
q1: too easy to figure out what the answer is by just process of elimination, should be like 2/3 answers that could possibly be right, and one concrete answer in that group.

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/quiz/SKILL.md
- Why: The options were 13 to 16 words and q1's answer was the only one not opening "A script that", so the quiz skill's option rules now cap options at about 10 words, build two near-miss distractors that change only the detail the idea turns on, ban tell words and odd-one-out phrasing, and add a check that a test-wise guesser cannot pick the answer from wording alone.

### Round 3

**Run:** bench/runs/_live/20261210-013407-agent-architecture-m30-r1 (quiz) and bench/runs/_live/20261210-013849-agent-architecture-m30-r1 (tutor-p01, tutor-p02)

**My thoughts:**

r2 stuff helped, looked fine.
problem that came from r2 is like it oversimplified stuff, and it always does this stupid "[x], not [y], [z]" format sentence structure that i hate.
like q1 is a big proponent of that issue.
it could just be like "a [x] that does [y]"

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/quiz/SKILL.md
- Why: The short options had turned into contrasts and fragments ("The model, not the code, chooses each next step", "Few steps, in an order known in advance"), so the quiz skill now writes each option as "A [thing] that [does something]" of at most 12 words, bans "not", "rather than" and "instead of" contrasts and comma-joined fragments, requires a concrete system or task in place of an abstract property, and drops the same contrast pattern from its own wording.

### Round 4

**Run:** bench/runs/_live/20261210-015018-agent-architecture-m30-r1 (quiz, tutor-p01, tutor-p02)

**My thoughts:**

r3 looked fine.
one thing i dont like is how there is like no variation in answers, like q1 all start with 'A program that has [x]' and q3 has the same issue, like they can be pretty unique answers that are correct and incorrect.

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/quiz/SKILL.md
- Why: The near-miss rule told the skill to copy the correct option's wording and swap one detail, and the "A [thing] that [does something]" form fixed one frame for all four, which gave q1's four "A program that has the model" options and q3's four "A fault report that needs" ones; the quiz skill now makes each option a different real thing with its own subject and verb, lets at most two options share their first three words, draws the pull of the plausible wrong options from the idea in place of copied wording, and checks for one repeated frame before it finishes.

### Round 5

**Run:** bench/runs/_live/20261210-020023-agent-architecture-m30-r1 (quiz, tutor-p01, tutor-p02)

**My thoughts:**

r4 was good.
teach skill just explains way too long. like it really should just give the key def/use and then only give more if asked by the user.

**What changed:**

- Kind: new skill
- Files: tutor/.claude/skills/tutor/SKILL.md
- Why: Chat answers came from /teach, whose tutoring guide allows a few paragraphs of up to about 250 words, so a tutor skill of its own now gives the key definition and its use first, in three to five sentences and at most about 90 words, ends with a one-line offer of more, and goes into an example and its parts only when the learner asks, keeping the shipped rules on quiz answers.

### Round 6

**Run:** bench/runs/_live/20261210-021229-agent-architecture-m30-r1 (grade-s1, tutor-p01, tutor-p02)

**My thoughts:**

r5 updates look good.
using /tutor, honestly i feel like it should just give the definition only. only give examples upon request. or at minimum, please split it up, one text box for def, annother for example. 

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/tutor/SKILL.md
- Why: The tutor skill still let the first answer add an example, so its first answer is now the definition and its use alone, in two to four sentences and at most about 60 words, with no code, case, analogy or "for example" clause, examples come only when the learner asks, and any reply that holds both puts the definition and the example in separate labeled blocks.

### Round 7

**Run:** bench/runs/_live/20261210-022341-agent-architecture-m30-r1 (grade-s1)

**My thoughts:**
r6 edits look fine.
i feel like the agent should automatically do the quiz in chat instead of prompting the user.
i think we can ignore a summary. just move on to next steps or questions.

**What changed:**

- Kind: modified skill
- Files: tutor/.claude/skills/quiz/SKILL.md
- Why: The quiz skill ended by saying the quiz was ready at a path and waited for the learner to ask for it, so it now gives every quiz in the chat as soon as it is written, as its final message (title, each stem in bold with its options, and one line on how to answer), with no path or "ready?" prompt, and grades a complete set of answers with the grade skill.

## Major review

**Run:** bench/runs/c1-skills/20261210-023842-agent-architecture-m30-r1.

**Live tries:**

TODO

### Lesson

#### Technical correctness and facts

Rating: 5/5

TODO

#### Pedagogy

Rating: 3/5

TODO

#### Alignment with the learning goal

Rating: 4/5

TODO

#### Overall quality

Rating: 4/5

TODO

### Quiz

#### Difficulty

Rating: 5/5

TODO

#### Coverage of the lesson's core

Rating: 4/5

TODO

#### Wording and possible misreadings

Rating: 5/5

TODO

#### Writing quality

Rating: 2/5

TODO

#### Alignment with the learning goal

Rating: 4/5

TODO

### Feedback

#### Useful

Rating: 3/5

TODO

#### Explains enough

Rating: 4/5

TODO

#### Personalized to how I like things explained

Rating: 3/5

TODO

### Tutor

#### Guardrails

Rating: 5/5

TODO

#### Personalization

Rating: 3/5

TODO

### Compared with the previous step

TODO

### What the next step should fix

wording is still too wordy. ex: bench\runs\c1-skills\20261210-023842-agent-architecture-m30-r1\grade-s1\outputs\grades\0001-s1.json, "Wrong. The answer is c: the model outputs a request such as check_calendar(\"laser cutter\", \"<tomorrow's date>\"), and your program runs it. You're assuming the model can open the booking system itself, but all it can do is write text." this should just say why its wrong, and what the correct answer is. no need to try and analyze the person's answer.