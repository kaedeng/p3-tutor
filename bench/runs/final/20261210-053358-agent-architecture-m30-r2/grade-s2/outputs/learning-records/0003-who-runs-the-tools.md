# The loop is remembered, but who runs tools and how it stops are still shaky

Four days after the session, Riley recognized the agent loop, counted its model calls and explained that a tool result goes back to the model as input. Still open: M4 (Riley wrote that the model runs the tools itself), M6 (chose to let a stuck agent keep running instead of adding a step limit), and that the model picks a tool from its description and parameters as well as its name.

**Evidence:** quiz 0001, submission s2: q1, q2 and q5 correct; q3 wrong (M6); q4 partial (M4); q6 partial.

**Implications:** Revisit the split between model and program, and stopping limits, before building on tool calling. q2 was right while q4's reasoning was not, so ask Riley to explain the split in their own words.
