# Notes

- **The core subtlety.** You can only hammer nails *down*, never up. So a
  target length `L` is only useful if there are ≥ 1 nails already at `L`
  (to anchor the equal-length group) and you have taller nails to pull
  down to `L`. The longest run at the top of the sorted array gains
  nothing from `K`.
- **Per-index accounting.** At each index `i`, `n - i - 1` is the count
  of nails strictly greater than `a[i]` (they all sit to the right in a
  sorted array and none equal `a[i]` by run construction). That's the
  hard cap on how many hammers help us here.
- **Edge cases covered by the tests:**
  - Longest run at the top (`[5,5,5,5]`, `K=3` → still 4).
  - Empty array, single-element array.
  - Many short runs (`K=2` on five distinct values → 3).
  - `K ≥ n` effectively means "hammer everyone to the minimum" (`n`).
- Time **O(n)**, space **O(1)**.