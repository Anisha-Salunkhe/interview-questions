# Minimum Letters to Remove for Sorted Word

**Source:** Codility-style coding round (originally Java; Python port here)

## Problem

Given a word, calculate the smallest number of letters that must be removed
so that the remaining letters are in non-decreasing lexicographical order.
The resulting word need not appear in any dictionary.

Write a function:

```python
def solution(s: str) -> int: ...
```

that, given string `s`, returns the minimum number of letters that must be
removed.

### Example

- `"banana"` → `3`. Remove the 1st, 3rd and 6th letters to get `"aan"`, which
  is sorted. Fewer than three removals is impossible.

### Constraints

- `1 <= |S| <= 100_000`
- `S` consists of lower-case letters `a..z`

## Key insight

`answer = |S| − length(Longest Non-Decreasing Subsequence of S)`

A non-decreasing subsequence is exactly the set of characters we keep; the rest
are removed. So minimise removals ⇔ maximise the LNDS length.

With 26 letters only, an O(|S| · log 26) patience-sort / binary-search on the
"tails" array is plenty fast.
