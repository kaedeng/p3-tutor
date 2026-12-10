# Riley knows the loop's outline but thinks the model runs the tools

On quiz 0001's first attempt, Riley identified the agent loop and chose a step limit as the safeguard for a stuck agent, but said the model opens the booking system and runs tools itself, all in one call (M4).
Riley also said the model remembers earlier sessions on its own (M3); both need fixing before context and memory will make sense.

**Evidence:** quiz 0001, submission s1: q1 and q3 correct; q2 and q4 wrong (M4); q6 partial (M3); q5 partial, with no reason given for returning the result to the model.

**Implications:** Teach the split between model and program, one model call per step, before moving on to memory. Submission s2, a later attempt, is still ungraded and may show whether this has changed.
