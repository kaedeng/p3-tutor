# Plan: Address translation, from virtual address to physical address

- Objective: O2: Translate a virtual address into a physical one. Split the address into page number and offset, use the page table to find the frame, and explain what a page fault and the TLB do along the way.
- Minutes: 30
- Total budget: 3250 words (range 3000 to 3500)
- Win: Given a virtual address, a page size and a page table, you can work out the physical address by hand and say what the TLB and a page fault do on the way.

## Notes for the writer

- The learner knows processes, pages and frames. Translation, page tables and the TLB are new.
- Open each section with its example, then explain each part of it. Plain words, short, straight to the point. No analogies.
- Information only: no misconception boxes, "watch out" asides or common-mistake notes.
- Sections 2 to 6 share one running setup: a C program on a machine with 4 KiB pages reads through pointers, and its process has this page table. Show it first in section 3.

| VPN | Frame | Present | Permissions |
|---|---|---|---|
| 0x0 | none | 0 | none (not part of the program) |
| 0x1 | 0x2A | 1 | read, execute (code) |
| 0x2 | none (page is on disk) | 0 | read, write |
| 0x3 | 0x5 | 1 | read, write |

- Do not reuse quiz 0001 items (including counting the pages in a 32-bit space, and two programs using 0x1000).
- Primary source: https://www.cs.virginia.edu/~cr4bd/3130/F2024/readings/vm.html
- Supporting: https://pages.cs.wisc.edu/~bart/537/lecturenotes/s18.html (present bit, page-fault steps) and https://en.wikipedia.org/wiki/Translation_lookaside_buffer (TLB, hit, miss, page walk)

## Sections

| # | Heading | Idea | Words |
|---|---|---|---|
| 1 | Opening and warm-up | A pointer holds a virtual address; the hardware has to turn it into a physical one | 260 |
| 2 | Split the address | High bits are the page number, low bits are the offset | 480 |
| 3 | Look up the frame | The page table swaps the page number for a frame number; the offset stays | 500 |
| 4 | What else is in an entry | Present bit and protection bits control whether the access is allowed | 340 |
| 5 | Page faults | A missing page traps to the OS, which loads it or kills the process | 500 |
| 6 | The TLB | A cache of recent translations skips the page table | 455 |
| 7 | Worked example | One full translation from binary | 300 |
| 8 | Your turn | Translate addresses unaided | 190 |
| 9 | Summary and sources | The whole path in order | 225 |
| | **Total** | | **3250** |

### 1. Opening and warm-up (260)
- Idea: every address a C program sees is virtual, so each memory access needs a translation to a physical address.
- Example: `int x = *p;` where `p` is `0x3A7C`, then explain: `p` is a virtual address, RAM needs a physical one, and this lesson fills in the step between. State the win.
- Practice (warm-up): with 4 KiB pages, virtual address 4100 (decimal) is in which page, and how many bytes into it? (Page 1, 4 bytes in.)

### 2. Split the address (480)
- Idea: a virtual address is a virtual page number (high bits) followed by an offset (low bits). Offset width = log2(page size).
- Example: `0x3A7C` with 4 KiB pages, shown in hex and binary with the cut marked, then explain: 4096 = 2^12 so the offset is 12 bits; 12 bits = 3 hex digits; offset `0xA7C`; page number `0x3`; the offset is the position of the byte inside the page.
- Practice: split `0x1F2B4` with 4 KiB pages. (VPN `0x1F`, offset `0x2B4`.)

### 3. Look up the frame (500)
- Idea: the page table, one per process and kept in memory, maps page number to frame number. Physical address = frame number joined to the unchanged offset = frame × page size + offset.
- Example: the table above, translating `0x3A7C` to `0x5A7C`, then explain: VPN 3 indexes the table; the entry gives frame `0x5`; attach offset `0xA7C`; same result as `0x5 × 0x1000 + 0xA7C`; the offset is unchanged because page and frame are the same size. One small figure: VA, table, PA.
- Practice: translate `0x14C8`. (`0x2A4C8`.)

### 4. What else is in an entry (340)
- Idea: each entry also has a present (also called valid) bit, saying whether the page is in a frame now, and protection bits saying what accesses are allowed.
- Example: the rows for VPN 1 and VPN 2, field by field, then explain: frame number, present bit, read/write/execute bits; the CPU checks them on every access; writing to a read-only page traps to the OS, which normally kills the process with SIGSEGV.
- Practice: the program writes to `0x1010`. What happens? (VPN 1 is not writable: trap, SIGSEGV.)

### 5. Page faults (500)
- Idea: if the entry is not present, the CPU traps to the OS. For a legal address, the OS loads the page into a frame, updates the table and the instruction is retried. For an invalid access, the process is killed (SIGSEGV).
- Example: a read of `0x2008`, as numbered steps, then explain each: VPN 2 has present = 0; trap; OS checks its own records and finds the address is legal; picks free frame `0x9`; reads the page from disk; writes frame `0x9` into the entry and sets present; retries the instruction; result `0x9008`. Then contrast in two or three sentences with reading `0x0004` (a null-pointer-style access): not part of the program, so SIGSEGV.
- Practice: right after that fault, the program reads `0x2FF0`. Does it fault, and what is the physical address? (No; `0x9FF0`.)

### 6. The TLB (455)
- Idea: the TLB is a small, fast cache in the CPU of recent page-table entries. A hit skips the page table; a miss walks it and fills the TLB.
- Example: start with an empty TLB and read `0x3A7C`, `0x3A80`, `0x14C8`, shown as a table of VPN, hit or miss, physical address; then explain: why it is needed (the page table is in memory, so without a cache each access costs an extra memory read); miss, then hit because same page, then miss because new page; Wikipedia's rough costs of 1 cycle for a hit and 30 for a miss. A miss is only a slower lookup; a page fault is when the page table says the page is not present.
- Practice: next the program reads `0x3004`. Hit or miss, and what physical address? (Hit; `0x5004`.)

### 7. Worked example (300)
- Idea: the whole translation when the cut does not fall on a hex digit boundary.
- Example (UVA): 16-bit virtual address `1010111100000101`, 512-byte pages, page table maps VPN 87 to PPN 819. Steps: 512 = 2^9 so 9 offset bits; split into `1010111` and `100000101`; VPN 87, offset 261; look up PPN 819; PA = 819 × 512 + 261 = 419589. Mention that PPN (physical page number) means frame number, and that physical addresses here can be wider than 16 bits.
- Practice: none, section 8 follows directly.

### 8. Your turn (190)
- Idea: do the full path unaided, answers hidden.
- Setup: 16-bit addresses, 1 KiB pages. Page table: VPN 11 is present in frame 37; VPN 12 is legal but not present; a fault on it loads it into frame 20. TLB starts empty.
- Practice: (a) translate `0x2C1A`. (VPN 11, offset 26, TLB miss, PA 37 × 1024 + 26 = 37914 = `0x941A`.) (b) translate `0x3005` and list what happens on the way. (VPN 12, offset 5, TLB miss, page fault, OS loads frame 20, retry, PA 20 × 1024 + 5 = 20485 = `0x5005`.)

### 9. Summary and sources (225)
- Idea: the path in order: split, check TLB, on a miss walk the page table, check present and permissions, fault if needed, join frame and offset.
- Example: a compact numbered list or flow figure of that path (about 130 words), then the three sources with one line each, UVA first (about 95 words).
- Practice: none.

## Out of scope
- Multi-level page tables, and page table size calculations (next lesson).
- Average access time and TLB hit-rate calculations.
- Page replacement and eviction when no frame is free, swapping policy, dirty and accessed bits.
- TLB flushing on context switches, TLB consistency across cores, associativity.
- Demand paging, copy-on-write.
- mmap() and munmap() (objective for a later lesson).
