# Notes

## Why two heaps

The classic "streaming median" trick (`k = 50`) generalises: keep the
"bottom" and "top" chunks as separate heaps, and the boundary element is
always the max of the lower heap. Rebalancing is `O(log n)` per insert.

For general `k`, let

```
target = ceil(n * k / 100)    # nearest-rank definition
```

After each `observe`, move elements between heaps until `len(lower) ==
target`. The k-th-percentile student is the max of `lower`.

## Python `heapq` quirks

- `heapq` is a **min-heap only**. A max-heap is emulated by pushing
  `(-key, …)` tuples.
- Heap entries should be tuples `(key, tiebreak, payload)`: if two keys
  tie, Python compares the next element. `itertools.count()` gives a
  cheap unique increasing tiebreak so we never accidentally compare
  `Student` objects (which would need `__lt__`).

## Complexity

- `observe`: `O(log n)`
- `get`: `O(1)`
- Space: `O(n)`

## Alternatives

If all scores arrive first, `sorted(xs)[target-1]` or `heapq.nsmallest` is
simpler. The dual-heap scheme shines in the *online* setting where queries
can happen at any time.
