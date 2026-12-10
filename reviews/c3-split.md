# Reviews: c3-split

Your quick rounds while you split up the teach job, and then the major review of `c3-split`.
Add one subagent of the teach pipeline per round, so the run before it shows the lesson without it and the run after it shows the lesson with it.
The major review covers the lesson only, and its previous step is `c2-review`.
`reviews/README.md` says how to write each part.
A rating on every criterion and What the next step should fix make the major review complete; the lines under each rating, Live tries and Compared with the previous step are optional, and you may leave their markers as they are.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/c2-review/20261210-033756-agent-architecture-m30-r1 (teach) 

**My thoughts:**

its too long right now. for a 30 minute lesson, i expect around 3000-3500 words. i expect a planner subagent to check this

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-planner.md, tutor/.claude/skills/teach/SKILL.md, tutor/.claude/agents/lesson-reviewer.md
- Why: The c2-review lesson ran to 4,949 words, because the lesson guide and the lesson reviewer both aimed at 150 words a minute, so a lesson-planner subagent now writes drafts/plan.md with a total of about 100 to 117 words a minute (3,000 to 3,500 for 30 minutes), a budget for each section and an out-of-scope list, the teach skill writes the lesson from that plan, and the lesson reviewer now checks each section against the plan's budget and asks for cuts in place of added words.

### Round 2

**Run:** bench/runs/_live/20261210-041238-agent-architecture-m30-r1 (teach)

**My thoughts:** 

It looked like it worked, the words were within my range of 3000-3500, at 3250.
I want a writer subagent to make sure there is no excess use of commas, remove oxford commas if you have to, just no run on sentences. ex. 4 commas is excessive.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-writer.md, tutor/.claude/skills/teach/SKILL.md
- Why: The teach skill wrote the lesson itself, with sentences of four commas and more, so a lesson-writer subagent now writes it from drafts/plan.md to each section's budget, with at most two commas a sentence, no Oxford comma, lists of four or more as bullets and no run-on sentences, rereads it sentence by sentence to fix any that break those rules, and the teach skill fixes the reviewer's findings to the same rules.

## Major review

**Run:** bench/runs/c3-split/20261210-042856-agent-architecture-m30-r1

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

Rating: 4/5

TODO

### Compared with the previous step

TODO

### What the next step should fix

in bench\runs\c3-split\20261210-042856-agent-architecture-m30-r1\score.json, the judge said 
"…it packs many ideas (compaction, BM25, embeddings, just-in-time retrieval) quickly into a 30-minute lesson."
which is a lot to learn in a 30 minute session, it'd definitely be hard to digest all of that efficiently.