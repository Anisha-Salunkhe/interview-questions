# Merge Two Sorted Lists Without Duplicates

**Source:** Original round was C++ with "DO NOT use STL `<algorithm>`".
Python port follows the same spirit: no `sorted()`, no `heapq.merge`, no
`set(...)` trick — show the two-pointer merge.

## Problem

> Write a program that merges two sorted lists, so that it returns a sorted
> list without duplicates. Focus on correctness and readability first.

### Examples

```
a = [0, 1, 2]
b = [3, 4, 5]      → [0, 1, 2, 3, 4, 5]

a = [0, 1, 2]
b = [0, 1, 1, 2]   → [0, 1, 2]
```

### Signature

```python
def merge_unique(lhs: list[int], rhs: list[int]) -> list[int]: ...
```
