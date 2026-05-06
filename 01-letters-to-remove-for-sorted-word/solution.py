"""Minimum letters to remove so the remaining string is non-decreasing.

answer = len(s) - length(longest non-decreasing subsequence of s)

We find the LNDS length via patience-sort / binary search on the ``tails``
array. O(n log n) time, O(n) space.
"""

from bisect import bisect_right


def solution(s: str) -> int:
    tails: list[str] = []  # tails[k] = smallest tail of any LNDS of length k+1
    for c in s:
        # bisect_right so equal chars extend the same pile => non-decreasing
        i = bisect_right(tails, c)
        if i == len(tails):
            tails.append(c)
        else:
            tails[i] = c
    return len(s) - len(tails)


if __name__ == "__main__":
    assert solution("banana") == 3          # keep "aan"
    assert solution("aabbcc") == 0
    assert solution("cba") == 2             # keep any single letter
    assert solution("") == 0
    print("ok")
