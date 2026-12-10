# Reviews: c2-review

Your quick rounds while you build the review loops on teach, quiz and grade, and then the major review of `c2-review`.
Add one reviewer subagent per round, so the run before it shows the output without it and the run after it shows the output with it.
The major review covers the lesson, the quiz and the feedback, and its previous step is `c1-skills`.
Say in it whether the problems your `c1-skills` review found are gone.
`reviews/README.md` says how to write each part.
A rating on every criterion and What the next step should fix make the major review complete; the lines under each rating, Live tries and Compared with the previous step are optional, and you may leave their markers as they are.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/c1-skills/20261210-023842-agent-architecture-m30-r1

**My thoughts:**

bench\runs\c1-skills\20261210-023842-agent-architecture-m30-r1\quiz\outputs\quizzes\0002.json
q4, too wordy, would be nicer if it was bullet pointed or formatted better.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/quiz-reviewer.md, tutor/.claude/skills/quiz/SKILL.md
- Why: q4 packed its two givens into sentences after the question, so a quiz-reviewer subagent now reads each draft quiz cold, answers it before opening the key, and checks a list built from the c1-skills review and these thoughts (givens as a bulleted list under the question, stems of at most 25 words, the option rules, and numeric stems two readers would count alike), and the quiz skill sends it every draft, fixes its findings for at most two reviews, and shows givens as bullets in the chat.

### Round 2

**Run:** bench/runs/_live/20261210-030850-agent-architecture-m30-r1 (quiz, grade-s1)

**My thoughts:**

looks like r1 feedback worked.
as for the quiz reviewer, it looks like it helped the output a lot, made it only include the contents i would really want to see. 
If possible, i want grade reviewer subagent to enforce the explanation part to 1 sentence, like q2 made 2 sentences for the explanations.
**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/grade-reviewer.md, tutor/.claude/skills/grade/SKILL.md
- Why: q2's feedback gave the answer and then a second sentence on what the learner believed, so a grade-reviewer subagent now checks every draft grades file against a list built from these thoughts and the c1-skills review (the verdict word, the correct answer, exactly one sentence of why, no analysis of the learner's answer, no recap in the summary, and each verdict and misconception id), and the grade skill writes to those rules, sends it every draft, and fixes its findings for at most two reviews.

### Round 3

**Run:** bench/runs/_live/20261210-032442-agent-architecture-m30-r1 (grade-s1) and bench/runs/c1-skills/20261210-023842-agent-architecture-m30-r1 (teach)

**My thoughts:**

r2 feedback worked
for the step 1 run, i dont really need anything extra like the "a common mixup" type stuff, we can just go with content itself. i want the lesson reviewer subagent to make sure that the contents of the lesson is purely just information, no need for extra guesswork on stuff the student could mess up.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-reviewer.md, tutor/.claude/skills/teach/SKILL.md
- Why: Step 1's lesson had two "A common mix-up" boxes, which the shipped lesson guide asks for, so a lesson-reviewer subagent now checks every draft lesson for mix-up asides and guesses about the learner's thinking and has each cut replaced with explanation, examples or practice so the lesson keeps its length, and the teach skill skips the guide's misconceptions part, sends the reviewer every draft lesson, and fixes its findings for at most two reviews.
## Major review

**Run:** bench/runs/c2-review/20261210-033756-agent-architecture-m30-r1

**Live tries:**

TODO

### Lesson

#### Technical correctness and facts

Rating: 5/5

TODO

#### Pedagogy

Rating: 4/5

TODO

#### Alignment with the learning goal

Rating: 5/5

TODO

#### Overall quality

Rating: 5/5

TODO

### Quiz

#### Difficulty

Rating: 5/5

TODO

#### Coverage of the lesson's core

Rating: 5/5

TODO

#### Wording and possible misreadings

Rating: 5/5

TODO

#### Writing quality

Rating: 4/5

TODO

#### Alignment with the learning goal

Rating: 5/5

TODO

### Feedback

#### Useful

Rating: 3/5

TODO

#### Explains enough

Rating: 5/5

TODO

#### Personalized to how I like things explained

Rating: 4/5

TODO

### Compared with the previous step

TODO

### What the next step should fix

for a 30 minute lesson, it got a bit long.
bench\runs\c2-review\20261210-033756-agent-architecture-m30-r1\teach\outputs\lessons\0001-context-and-memory.html
measured at around 5000 words and 
bench\runs\c1-skills\20261210-023842-agent-architecture-m30-r1\teach\outputs\lessons\0001-context-and-memory.html
measured at about 3100 words
it shouldn't have gotten longer, especially with my previous advice of cutting useless info.