# Plan: FIFO and LRU page replacement, and Belady's anomaly

- Objective: O2: Trace FIFO and LRU page replacement on a reference string, count the page faults, and explain why LRU usually beats FIFO and why FIFO can get worse with more frames (Belady's anomaly).
- Minutes: 10
- Total budget: 1,085 words (range 1,000 to 1,170; aim at the middle)
- Win: Given a short reference string and a frame count, the learner produces the FIFO and LRU fault counts by hand, as on an OS exam.

Learner fit (from `PREFERENCES.md`): example first, then go into each part of the example; real examples, no analogies (a CS major, so a comparison to a CPU cache or a software LRU cache is fine, an everyday analogy is not); short but not so packed that the words get hard; blunt feedback with the fix and the reason; straight to the point. There is no `MISSION.md`, no lessons yet, and the learning records are all about O1, so no warm-up on O1 and nothing to build on. Warm-up is one question that needs no earlier knowledge.

Sources: Arpaci-Dusseau, OSTEP chapter 22 (primary); Voelker, UCSD CSE 120 Fall 2026, Lecture 11 (second).

Budget note: the worked example and the practice task together take about 26% instead of 15%, and the explanatory sections about 55% instead of 70%. Reason: the win is a hand-tracing skill, so the two traces carry the lesson, and each idea section can stay short.

## Sections

| # | Heading | Idea | Words |
|---|---|---|---|
| 1 | Opening and warm-up | What the lesson lets you do; one warm-up question | 90 |
| 2 | Memory as a cache of pages | A fault with full frames forces an eviction; the policy picks the victim; goal is fewest faults; OPT is a yardstick | 160 |
| 3 | FIFO | Evict the page loaded longest ago; a hit changes nothing | 150 |
| 4 | LRU | Evict the page unused longest; every access, hit or miss, makes the page most recent | 150 |
| 5 | Worked example: both policies on one trace | Trace 0 1 2 0 1 3 0 3 1 2 1 with 3 frames; FIFO 7 faults, LRU 5; why LRU wins | 170 |
| 6 | Try it: FIFO with 3 and with 4 frames | The practice task: Belady's string | 110 |
| 7 | Why more frames can hurt FIFO but never LRU | Belady's anomaly and the stack property | 175 |
| 8 | Summary and further sources | Recap and two links | 80 |

Section budgets add up to 1,085.

### 1. Opening and warm-up (90 words)
- Idea: By the end, the learner can count FIFO and LRU page faults by hand and say why the counts differ. State this in one or two sentences.
- Example: a warm-up question that uses only what a CS major already knows: "A cache holds 3 entries, all full, and a request misses. What must happen before the new entry goes in, and what decides which entry leaves?" Hidden answer: one entry is evicted, and the replacement policy decides which.
- Practice: that warm-up question, with its hidden answer (about 35 words of the 90).

### 2. Memory as a cache of pages (160 words)
- Idea: RAM holds a limited number of page frames and acts as a cache for pages. A reference to a page already in a frame is a hit; a reference to a page not in a frame is a page fault (a miss). When a fault happens and every frame is full, the OS must evict a page, and the replacement policy chooses which. The goal is the fewest faults. Belady's optimal policy (OPT or MIN) evicts the page used furthest in the future; it needs the future, so it is only the yardstick other policies are measured against. (OSTEP 22.1, 22.2.)
- Example: open with 3 frames and the first four references of the worked trace, 0 1 2 0, shown as a four-row list: 0 fault (load), 1 fault (load), 2 fault (load), 0 hit. Then explain: frames not yet full, so the first three faults need no eviction; the hit costs nothing; the fourth fault, when it comes, is where the policy matters. Define "reference string" and "frame" here, once.
- Practice: "Why can an OS not run OPT?" Hidden answer: it needs to know future references.

### 3. FIFO (150 words)
- Idea: Pages sit in a queue in the order they were loaded. On a fault with full frames, evict the page at the front, the one loaded longest ago. A hit does not change the queue. Strength: simple, because the list changes only when a page is added or evicted. Weakness, set up for the next sections: it ignores whether a page is still being used. (OSTEP 22.3, 22.7; UCSD slide 11.)
- Example: continue the string with 3 frames, 0 1 2 0 1 3. Queue after the first three loads: front 0, 1, 2 back. Then 0 hit, 1 hit (queue unchanged), then 3 faults. Explain: the front is 0, so 0 is evicted even though it was used two accesses ago; the queue becomes 1, 2, 3. Name the parts: the queue, the front, the unchanged queue on a hit.
- Practice: "Frames hold, in load order, 4 5 6. You reference 4 (hit), then 7. Which page is evicted?" Hidden answer: 4, because the hit did not move it; FIFO goes by load time only. Use fresh numbers, not the lesson's trace.

### 4. LRU (150 words)
- Idea: Evict the page not used for the longest time. It rests on temporal locality: a page used recently is likely to be used again soon, so the page unused longest is the safest to drop. Every access, hit or miss, makes that page the most recently used. This is the same idea as a software LRU cache, for example Python's `functools.lru_cache`. (OSTEP 22.5; UCSD slide 12.)
- Example: the same prefix, 0 1 2 0 1 3, 3 frames. Keep an order list from least recent to most recent. After 0 1 2: 0, 1, 2. After the hit on 0: 1, 2, 0. After the hit on 1: 2, 0, 1. Then 3 faults and the least recent page is 2, so 2 is evicted: 0, 1, 3. Explain: FIFO evicted 0 on the same step; LRU kept 0 because the hit moved it. Name the parts: least-recent end, most-recent end, a hit moves the page.
- Practice: "Pages in order, least recent first: 4 5 6. You reference 4, then 7. Which page does LRU evict?" Hidden answer: 5, because the hit on 4 made it the most recent. Same starting state as section 3's question, so the learner sees the policies differ.

### 5. Worked example: both policies on one trace (170 words)
- Idea: Run both policies on OSTEP's trace 0 1 2 0 1 3 0 3 1 2 1 with 3 frames and compare. FIFO: 4 hits, 7 faults (36.4% hit rate). LRU: 6 hits, 5 faults (54.5%), the same as OPT. (OSTEP figures 22.2, 22.5.)
- Example: one compact table, 11 rows, columns: access, FIFO (H or F and the evicted page, frames after), LRU (same). Rows to explain, in this order:
  - 3: FIFO evicts 0 (loaded first), LRU evicts 2 (0 and 1 were used more recently).
  - 0 next: FIFO faults again at once and evicts 1; LRU hits.
  - Then FIFO faults on 1 (evicts 2) and on 2 (evicts 3); LRU hits 3 and 1, faults on 2 and evicts 0.
  - Last access 1: hit in both.
  Explain the why in two or three sentences: FIFO threw out 0, a page still in use, because it only looks at load time; LRU looks at recent use, and programs tend to reuse recent pages, so it usually faults less. Say "usually", not "always".
- Practice: "In the FIFO column, why does page 0 fault immediately after being evicted?" Hidden answer: it was evicted on load order though it was still in use, and the next reference was to it.
- Check the counts against the figures: FIFO faults on accesses 0, 1, 2, 3, 0, 1, 2 (7); LRU faults on 0, 1, 2, 3, 2 (5).

### 6. Try it: FIFO with 3 and with 4 frames (110 words)
- Idea: The one practice task of the lesson. It is also the setup for Belady's anomaly, so do not tell the learner the counts before they try.
- Example: no example opens this section; the section is the task. Give the string 1 2 3 4 1 2 5 1 2 3 4 5 and ask: count FIFO faults with 3 frames, then with 4 frames, and say what you notice. Tell them to keep the queue written out, as in section 3.
- Practice (hidden answer, kept compact):
  - 3 frames: faults on 1 2 3 4 1 2 5 3 4, hits on the second 1, second 2 and the last 5, total 9 faults.
  - 4 frames: faults on 1 2 3 4 5 1 2 3 4 5 after the two early hits on 1 and 2, total 10 faults. Hits only on the 5th and 6th accesses (1 and 2).
  - Verified by hand: 3 frames gives 9, 4 frames gives 10. More memory, more faults.
  - Checked queue states for the writer: 3 frames, the queue after each fault is [2,3,4], [3,4,1], [4,1,2], [1,2,5], then 1 and 2 hit, [2,5,3], [5,3,4], then 5 hits. 4 frames: [1,2,3,4], 1 and 2 hit, [2,3,4,5], [3,4,5,1], [4,5,1,2], [5,1,2,3], [1,2,3,4], [2,3,4,5].
  Writer: show only a short version of this in the answer, not every queue.

### 7. Why more frames can hurt FIFO but never LRU (175 words)
- Idea: This is Belady's anomaly: for FIFO, adding frames can raise the fault count, as the last section showed (9 to 10). Cause: LRU has the stack property, meaning the set of pages held with N+1 frames always contains the set held with N frames, so any hit with N frames is also a hit with N+1; more frames can never add faults. FIFO and Random lack the stack property: with FIFO the pages held depend on load times, and a larger queue can hold a different set, not a bigger one. (OSTEP 22.3 aside; UCSD slide 11.)
- Example: the Belady string under LRU, using numbers the learner has not seen: 3 frames give 10 faults, 4 frames give 8. Put it in one sentence next to FIFO's 9 and 10. Then explain the parts: the set of pages held under LRU with 3 frames is the 3 most recently used pages, which is always inside the 4 most recently used pages; this is why the stack property holds. Do the explanation in plain steps, no formal proof. Add that LRU is not always better than FIFO on a given string (the Belady string shows LRU 10 against FIFO 9 at 3 frames); "usually" in the objective is that: it wins on programs with locality, not on every string.
- Practice: "LRU gets 10 faults with 3 frames on this string. Could it get more than 10 with 4 frames? Why?" Hidden answer: no; the 4-frame set always contains the 3-frame set (stack property). It gets 8.

### 8. Summary and further sources (80 words)
- Idea: Recap in three short bullets: (1) a fault with full frames forces an eviction, and the policy chooses; (2) FIFO evicts the oldest load and ignores hits, LRU evicts the least recently used and moves a page on every access; (3) LRU has the stack property, FIFO does not, so only FIFO can show Belady's anomaly.
- Sources list, the two links: OSTEP chapter 22, "Beyond Physical Memory: Policies" (https://pages.cs.wisc.edu/~remzi/OSTEP/vm-beyondphys-policy.pdf), and UCSD CSE 120 Fall 2026, Lecture 11, "Page Replacement" (https://cseweb.ucsd.edu/classes/fa26/cse120-001/lectures/replace.pdf).
- Example: none. Practice: none.

## Out of scope
- Exact LRU's cost (a timestamp or list reorder on every memory reference), the use (reference) bit and the clock algorithm: the next lesson, "approximating LRU".
- Looping-sequential workloads one page bigger than memory (0% hit rate for FIFO and LRU), and workload comparisons with No-Locality, 80-20 and looping traces (OSTEP 22.6).
- Random replacement beyond one mention that it lacks the stack property; the second-chance variant.
- Dirty pages, write-back, and considering dirty bits in the eviction choice.
- Page-fault handling mechanics, the page table, swap space, the TLB and the cost of a fault in time (OSTEP chapter 21 and earlier).
- Thrashing, working sets and the page-fault frequency method; admission control.
- Computing OPT by hand on a new string; OPT appears only as a yardstick and the 5-fault figure for the worked trace.
- A formal proof of the stack property.
- Any question on the quiz: the learner's quiz uses fresh reference strings, so the practice strings here (the lesson trace and the Belady string) must stay out of it.
