# Paging and virtual memory Resources

## Knowledge

- [Brooklyn College CISC 3310 notes: address translation](https://www.sci.brooklyn.cuny.edu/~briskman/cisc/3310/lecture_notes/topic_07/17.html)
  Short statement of the page number / offset split and frame lookup. Use for: the core procedure.
- [UC Davis ECS 150 handout: Paging and Address Translation](https://nob.cs.ucdavis.edu/classes/ecs150-2008-02/handouts/memory/mm-pagat.html)
  Page table in memory, base register, associative memory. Use for: how lookup is implemented.
- [GVSU CIS 452 notes: Beyond Physical Memory](https://kurmasgvsu.github.io/Teaching/Courses/W26/CIS452/LectureNotes/cis452_ch21_beyond_pm_mechanisms.html)
  Present bit, page faults, swapping. Use for: page fault handling.
- [Wikipedia: Page table](https://en.wikipedia.org/wiki/Page_table)
  Entries, per-process mappings, restart after a fault. Use for: page table details.
- [Wikipedia: Translation lookaside buffer](https://en.wikipedia.org/wiki/Translation_lookaside_buffer)
  Hits, misses, hardware vs software handling, context switches. Use for: TLB questions.
- [Wikipedia: Page fault](https://en.wikipedia.org/wiki/Page_fault)
  Minor, major and invalid faults, and their cost. Use for: fault types.
- [OSTEP: Paging: Introduction](https://pages.cs.wisc.edu/~remzi/OSFEP/vm-paging.pdf)
  Textbook chapter. Found and fetched, but its text has not been read or checked yet (PDF).

## Wisdom (Communities)

- [OSDev forum, a paging questions thread](https://forum.osdev.org/viewtopic.php?p=338334)
  Seen in search results, not opened. Use for: practical paging questions.

## Gaps

- No source on mmap() yet.
