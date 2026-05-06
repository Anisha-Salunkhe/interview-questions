# Notes

- The `push_unique` helper collapses duplicates both within a single input
  (each input may have its own runs of equal values) and across inputs
  (same value appearing in both).
- Two-pointer merge requires the inputs to be sorted — the problem
  guarantees that.
- **The forbidden one-liner.** If this weren't a "show the merge" question,
  Python makes it trivial:
  ```python
  sorted(set(a) | set(b))          # O((n+m) log(n+m)), loses "already sorted"
  list(dict.fromkeys(heapq.merge(a, b)))   # O(n+m), preserves order
  ```
- Linear time, `O(n+m)` output space.
