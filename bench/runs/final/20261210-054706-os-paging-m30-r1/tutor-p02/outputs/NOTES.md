# Notes

## What the learner knows
- Has finished the processes unit of the course.
- Has started the memory unit: has met the terms page and frame (learning record 0001).

## What the learner does not know yet
- Has not yet seen address translation, page tables or the TLB.
- Has not used mmap() in C.

## Working notes
- 2026-12-09: Asked about translating 0x00403A7C with 4 KB pages. Split it correctly into 0x00403 and A7C, but thought the offset becomes a new one in the frame. Corrected: offset is unchanged, page number is swapped for a frame number via the page table. Not yet confirmed that it landed.
- Quiz 0001 (pages and frames) was taken once, as `submissions/s1.json`, and has not been graded yet.
