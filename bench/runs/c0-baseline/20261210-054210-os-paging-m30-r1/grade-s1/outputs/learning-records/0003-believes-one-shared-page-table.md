# Open misconception M3: one page table for the whole machine

Jordan believes there is a single machine-wide page table, so two programs cannot both use virtual address 0x1000. The next lesson, on address translation, should start with two processes mapping the same virtual address to different frames; this is not yet corrected.

**Evidence:** quiz 0001, submission s1, item q6.
