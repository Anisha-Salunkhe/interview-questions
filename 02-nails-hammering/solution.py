"""Nails hammering — longest equal-run + hammers from taller nails.

Originally a "fix the bug in the given Java code, at most 4 lines" task.
The screenshot history shows several failed fixes that all kept the same
flawed core (``best + K``) — none of them passed
``([1, 1, 3, 3, 3, 4, 5, 5, 5, 5], 2) -> 5`` because the four 5s have
*no* taller nails to hammer down onto them.

Correct insight: at each index ``i`` let ``run`` be the length of the
non-decreasing equal run ending at ``i``. The candidate answer for
extending this run is

    run + min(K, n - i - 1)     # nails strictly to the right can be hammered down

Because ``a`` is sorted, ``n - i - 1`` is exactly the count of nails
strictly greater than ``a[i]``. Take the max over all ``i``.
"""


def solution(a: list[int], k: int) -> int:
    n = len(a)
    if n == 0:
        return 0

    best = 0
    run = 1
    for i in range(n):
        if i > 0:
            if a[i] == a[i - 1]:
                run += 1
            else:
                run = 1
        candidate = run + min(k, n - i - 1)
        if candidate > best:
            best = candidate
    return best


if __name__ == "__main__":
    # The tricky one — naive ``best + K`` returns 6 here.
    assert solution([1, 1, 3, 3, 3, 4, 5, 5, 5, 5], 2) == 5
    assert solution([5, 5, 5, 5], 0) == 4
    assert solution([5, 5, 5, 5], 3) == 4         # no taller nails to hammer
    assert solution([1, 2, 3, 4, 5], 2) == 3      # single-element runs everywhere
    assert solution([1, 1, 1, 2, 2, 2], 3) == 6   # hammer all three 2s down
    assert solution([7], 0) == 1
    assert solution([], 5) == 0
    print("ok")
