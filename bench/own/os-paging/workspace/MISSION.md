# Mission: Paging and virtual memory

## Why
I'm a CS student in an operating systems course, and I've just started the memory unit.
I want to understand how a program's addresses become real memory locations well enough to work through translation problems by hand and to use memory mapping in my own C code.

## Success looks like
- I can explain what pages and frames are, and why each process gets its own virtual pages.
- I can translate a virtual address into a physical one, and say what a page fault and the TLB do along the way.
- I can map a file into memory with mmap() in C, read it through the pointer, and release it with munmap().

## Out of scope
- Kernel internals beyond what the course covers, such as how the kernel keeps TLBs consistent across cores.
