# Resources

## Knowledge

### Operating systems: page replacement (O2)

- [Book chapter: "Beyond Physical Memory: Policies", chapter 22 of _Operating Systems: Three Easy Pieces_ by Remzi and Andrea Arpaci-Dusseau](https://pages.cs.wisc.edu/~remzi/OSTEP/vm-beyondphys-policy.pdf)
  Free, widely used OS textbook; traces OPT, FIFO, Random and LRU on one reference string, then covers Belady's anomaly, workloads, use bits and the clock algorithm. Use for: any page-replacement question; the primary source for O2.
- [Lecture slides: "Page Replacement", UCSD CSE 120 Lecture 11, Fall 2026, Geoffrey M. Voelker](https://cseweb.ucsd.edu/classes/fa26/cse120-001/lectures/replace.pdf)
  Compact slide version of Belady's MIN, FIFO, LRU, LRU approximations with reference bits and counters, and the clock (NRU) algorithm. Use for: a quick second view and for how real kernels approximate LRU.

## Gaps

- No community yet for operating-systems practice, and no runnable page-replacement simulator with a link seen in this session (OSTEP's homework names `paging-policy.py`).
