# Notes

- **Threads.** User-level (N:1) threads: cheap switch, but one blocking
  syscall blocks the whole process. Kernel-level (1:1) threads: real
  preemption and multi-core parallelism, but every switch crosses the
  kernel boundary. Hybrid (M:N) models trade off both.
- **TLB vs. page fault.** Two different caches/levels:
  - TLB miss → hardware/OS walks the page table → may be a hit in memory.
  - Page fault → the page table says "not present" / "invalid" → OS trap,
    possibly a disk read (major fault) or just a zero-fill / COW
    resolution (minor fault).
- **Why virtual memory is "contiguous".** Processes see a flat address
  space. The MMU + page table translate each virtual page to a physical
  frame independently, so physical fragmentation is invisible to the
  process.
- **Context switches** happen on any multitasking OS, single- or
  multi-core. Real cost is cache/TLB pollution and scheduler/bookkeeping
  time — watch out for thundering-herd workloads that switch too often.
