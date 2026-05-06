# Nails Hammering — Longest Equal-Run After K Hammers

**Source:** Codility-style **bug-fix** task (originally Java — "modify at most
four lines"). The screenshot history shows several failed attempts; the core
algorithm in the given code is actually wrong, so the clean Python version
here drops the 4-line constraint and solves it correctly.

## Problem

There are `N` nails hammered into the same block of wood. Each nail sticks out
by some length. You may choose **at most `K`** nails and hammer them down to
**any length between `0` and their original length**. Nails cannot be pulled
up. Maximise the number of nails that end up at the same length.

```python
def solution(a: list[int], k: int) -> int: ...
```

`a` is sorted in non-decreasing order.

### Example

`k = 2`, `a = [1, 1, 3, 3, 3, 4, 5, 5, 5, 5]` → `5`.
Hammer `a[8]` and `a[9]` down to `3` and you get five `3`s.

### Constraints

- `1 ≤ N ≤ 10,000`
- `0 ≤ K ≤ N`
- `1 ≤ a[i] ≤ 1,000,000,000`

## Why the original buggy code can't be fixed in 4 lines

```java
int best = 0;
int count = 1;
for (int i = 0; i < n - K - 1; i++) {        // walks the wrong range
    if (A[i] == A[i + 1]) count = count + 1;
    else count = 0;                          // resets to 0, not 1
    if (count > best) best = count;
}
int result = best + 1 + K;                   // assumes K taller nails always exist
return result;
```

The first three issues (loop bound, `count = 0`, stray `+1`) are local fixes.
The deeper bug is `best + K`: it assumes you can always hammer `K` taller
nails down onto the longest run. That's false when the longest run sits at
the top of the array. The failing test
`a = [1, 1, 3, 3, 3, 4, 5, 5, 5, 5], K = 2` has its longest run (four `5`s)
at the top — nothing taller to hammer down, so the correct answer targets
the run of three `3`s instead: `3 + min(K, 5 nails above) = 5`.

## Correct algorithm

Because `a` is sorted, the nails strictly greater than `a[i]` are exactly the
suffix `a[i+1:]`. So for the run ending at index `i`,

```
candidate(i) = run_length_ending_at_i + min(K, n - i - 1)
```

Answer = `max` over all `i`. Linear time, O(1) space.
