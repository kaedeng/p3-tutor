# Notes on the learner

## What they know

- O1: knows the definition (an agent is the model directing its own steps) and spots routing as a workflow (record 0001).
- Open: M2, a grader-model loop read as agent behavior, and a grader's score taken for an agent's ground truth (record 0002); M3, a workflow taken as the default starting design (record 0003).

## Objectives

- O1: tell a workflow from an agent, and choose the simplest design that fits a task (source: Anthropic, "Building effective agents", Dec 2024).
- O2: trace FIFO and LRU page replacement on a reference string, count the page faults, and explain why LRU usually beats FIFO and why FIFO can get worse with more frames (Belady's anomaly) (source: OSTEP ch. 22, "Beyond Physical Memory: Policies").

## Misconceptions (ids for quizzes and grades)

- M1: a system is an agent whenever a model makes a choice or can call tools, even inside paths that code fixes.
- M2: a loop with feedback, such as retries or a grader model, makes a system an agent.
- M3: more complexity or autonomy is the better default, so an agent or workflow beats a single LLM call.
- M4: a system with many steps or many model calls is an agent.
- M5: an agent judges its progress from its own plan or reasoning, without feedback from the environment.
- M6: a hit moves a page to the back of the FIFO queue, so FIFO keeps recently used pages (FIFO run as LRU).
- M7: LRU evicts the page loaded longest ago, ranking pages by load time instead of last use (LRU run as FIFO).
- M8: more frames never cause more page faults, whatever the policy.
- M9: exact LRU needs to know future references (LRU confused with OPT).

## Working notes

- 2026-12-09: asked the difference between a workflow and an agent. I answered from Anthropic's "Building effective agents" (Dec 2024) and asked them a check question about a fixed write, test and retry pipeline. Their answer to it is not in yet.
- No `MISSION.md` yet. I asked why they are learning this.
- 2026-12-09: then asked "what is an agent", without answering the workflow check question; the definition may not have been clear yet. I gave the short definition (an LLM in a loop that picks its own next tool call), with Claude Code fixing a failing test as the example, and offered a minimal agent loop in Python or when an agent is the wrong tool.
- 2026-12-09: wrote quiz 0001 on O1 (five items), ahead of any lesson. Taken in the chat as s1: 2 of 5 (q1, q2 right; q3, q4, q5 wrong). M2 fits the unanswered write, test and retry check question too: revisit it.
- 2026-12-09: asked for a 10-minute lesson on FIFO and LRU page replacement, a new topic (operating systems), unrelated to O1. Wrote lesson 0001 (O2), the cheat sheet `cheatsheets/page-replacement.html` and quiz 0002 (four items, not taken yet). No evidence on O2 yet. Still no `MISSION.md`: asked again why they are learning this (an OS course or exam would change what to teach next). The next lesson after O2 is approximating LRU: the cost of exact LRU, the use bit and the clock algorithm.
