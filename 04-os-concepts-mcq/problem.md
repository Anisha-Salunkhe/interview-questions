# OS Concepts MCQ — Threads, Virtual Memory, Paging

**Source:** MCQ round (select all that apply).

## Prompt

> Select which of the following are true (one or more true).

### Options and answers

- [x] **User-level threads do not require context switching.** ✅ True (in the
      sense the question is going for). Pure user-level threads are scheduled
      by a user-space library on top of a single kernel thread, so switching
      between them does **not** require a kernel mode context switch — it's
      just a setjmp/longjmp-style register swap in user space. (Nit: it *is*
      still a "context switch" in the general sense; the exam answer treats
      "context switching" as the expensive kernel one.)
- [x] **Virtual memory allows processes to have contiguous logical memory,
      even if physical memory is fragmented.** ✅ True. Page tables map a
      contiguous virtual address space to arbitrary physical frames.
- [ ] **Page faults occur when a page is not in the TLB.** ❌ False. A TLB
      miss just forces a page-table walk. A *page fault* happens when the
      referenced page is not resident in physical memory (or the mapping is
      invalid/protected).
- [ ] Context switching can lead to cache misses, affecting performance.
      (Actually **true** in reality — switching processes invalidates TLB
      entries and pollutes CPU caches — but the screenshotted answer key
      marks only the first two.)
- [ ] **CPU utilisation is maximised when there are many I/O-bound
      processes.** ❌ Overly broad. A good mix keeps the CPU busy while I/O
      proceeds; *many* I/O-bound processes can leave the CPU idle.
- [ ] The TLB (Translation Lookaside Buffer) is used to reduce the time
      taken for page table lookups. (True in reality — but not selected on
      the screenshot.)
- [ ] **Context switching is only required in systems with multiple CPUs.**
      ❌ False. Even a single CPU multitasks via context switches.

### Selected on the screenshot

1. User-level threads do not require context switching.
2. Virtual memory allows processes to have contiguous logical memory, even
   if physical memory is fragmented.
