# Interview Questions

A personal question bank of interview problems I've solved, with my
solutions and notes. Each folder is one question: a problem statement,
a working solution, and notes on the key insight or gotcha.

## Index

| # | Question | Topic | Language | Difficulty |
|---|----------|-------|----------|------------|
| 01 | [Letters to remove for sorted word](./01-letters-to-remove-for-sorted-word/) | Longest non-decreasing subsequence / binary search | Python | Medium |
| 02 | [Nails hammering (bug-fix)](./02-nails-hammering/) | Arrays, "fix the bug" | Python | Easy–Medium |
| 03 | [C++ virtual functions & inheritance](./03-cpp-virtual-inheritance/) | Polymorphism, vtables, override vs. hide | C++ (MCQ) | MCQ |
| 04 | [OS concepts — threads, paging, TLB](./04-os-concepts-mcq/) | Operating systems | — | MCQ |
| 05 | [Merge two sorted lists, no duplicates](./05-merge-two-sorted-unique/) | Two-pointer merge | Python | Easy |
| 06 | [Online k-th percentile](./06-online-kth-percentile/) | Streaming stats, dual heaps | Python | Medium |
| 07 | [Print of job chains](./07-job-chains-print/) | DAG parsing, cycle detection, path enumeration | Python (C++ port) | Medium–Hard |

## Folder layout

Every question folder contains:

```
NN-slug/
├── problem.md        full problem statement + examples + constraints
├── solution.py       working Python solution with a small __main__ smoke test
└── notes.md          approach, complexity, edge cases, gotchas
```

Questions 03 and 04 are multiple-choice — `problem.md` there is the
question + my selected answers + short justification; no `solution.py`.

## Topics covered

- **Algorithms** — longest non-decreasing subsequence, two-pointer
  merge, percentile via dual heaps.
- **Debugging** — bug-fix under a "change at most N lines" constraint.
- **C++** — virtual dispatch, vtables, `override`/`final`, non-virtual
  destructor pitfalls (MCQ only; solutions elsewhere are in Python).
- **Operating systems** — user vs. kernel threads, virtual memory, TLB
  vs. page fault, context switching.

## How I use this repo

- Before an interview, skim `problem.md` in each folder and try to
  resolve it without looking at the solution.
- After the interview, add the new problem as `NN-slug/` and write up
  what surprised me in `notes.md`.
