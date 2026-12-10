# The loop holds from memory, but who runs the tools and how it stops do not

Riley recalled four days later what makes a system an agent, that the model outputs a tool request, and that the result goes back in as input for the next call.
Two misconceptions are open: M4 (Riley said the model runs the tools itself) and M6 (Riley expects a stuck agent to fix the bug if left running, instead of needing a step limit).
Riley also explained tool choice by the tool's name only, leaving out the description and parameters the model is given.

**Evidence:** quiz 0001, submission s2: q1, q2 and q5 correct; q3 wrong (M6); q4 partial (M4); q6 partial.

**Implications:** Revisit what the program does (runs tools, enforces limits) and what a tool definition contains before building on the loop.
