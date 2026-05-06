# Notes

- `bisect_right` (upper bound) is what makes the subsequence **non-decreasing**
  — equal chars extend the same pile. `bisect_left` (lower bound) would give
  the strictly-increasing variant and fail `"banana"` (the two `a`s must be
  kept together).
- Because the alphabet is tiny (26), an O(26·n) counting approach also works:
  for each letter `c`, track the best LNDS ending in `c` as
  `dp[c] = 1 + max(dp[x] for x <= c)`.
- Complexity: **O(n log n)** time, **O(n)** extra space.
