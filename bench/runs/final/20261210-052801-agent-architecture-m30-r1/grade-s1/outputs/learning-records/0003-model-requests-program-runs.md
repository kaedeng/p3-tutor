# Open misconception: the model runs tools itself

On quiz 0001, Riley answered that the model reads the booking system on its own and runs all three tools within a single call (M4), and that it remembers earlier sessions on its own (M3).
Riley did identify the agent loop and a step limit as its safeguard; the split between model and program needs teaching before building on tool calling.

**Evidence:** quiz 0001, submission s1: q2 and q4 wrong (M4), q6 partial (M3), q1 and q3 correct, q5 partial (sends the result back, no reason given).

**Implications:** Revisit who runs each tool and that every step is a separate model call, and cover M3 in the context and memory lesson. Submission s2, a later attempt, is still ungraded and may show a change.
