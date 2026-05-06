# Online k-th Percentile Student

**Source:** Originally C++ coding round with two `std::priority_queue`s.
Python port uses `heapq` (negated keys for the max-heap side).

## Problem

Determine the **Student** at the **k-th percentile** of student scores.
Use two heaps:

- a max-heap holding the smallest `k%` of students,
- a min-heap holding the remaining `(100 − k)%`.

On each `observe(student)`:

1. Route the new student into the correct heap.
2. Rebalance until the max-heap holds exactly `ceil(n · k / 100)` entries.

### Simplifying assumptions

- Students have unique names and unique scores.

### Percentile definition (nearest rank)

In a sorted list of `n` numbers, the k-th percentile's position is

```
position = ceil(n * k / 100),    1 ≤ k ≤ 100
```

The k-th-percentile value is the one sitting at that position.

### Worked examples

- `1..100`, `k = 30` → `position = 30`, value = `30`. Likewise `p₆₀ = 60`,
  `p₁₀₀ = 100`.
- `1..5`, `k = 30` → `p₃₀ = 2`, `p₆₀ = 3`, `p₇₀ = 4`, `p₁₀₀ = 5`.

### Signature

```python
class Percentile:
    def __init__(self, k: int): ...
    def observe(self, student: Student) -> None: ...
    def get(self) -> Student: ...
```
