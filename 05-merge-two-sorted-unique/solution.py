"""Merge two sorted lists into one sorted list without duplicates.

Original prompt (C++): "DO NOT use STL <algorithm>". Python equivalent:
do not use ``sorted()``, ``heapq.merge()``, or ``set``.

Linear two-pointer merge. O(n + m) time, O(n + m) output space.
"""


def merge_unique(lhs: list[int], rhs: list[int]) -> list[int]:
    out: list[int] = []

    def push_unique(v: int) -> None:
        if not out or out[-1] != v:
            out.append(v)

    i = j = 0
    while i < len(lhs) and j < len(rhs):
        if lhs[i] < rhs[j]:
            push_unique(lhs[i]); i += 1
        elif rhs[j] < lhs[i]:
            push_unique(rhs[j]); j += 1
        else:                         # equal — take once, advance both
            push_unique(lhs[i])
            i += 1; j += 1
    while i < len(lhs):
        push_unique(lhs[i]); i += 1
    while j < len(rhs):
        push_unique(rhs[j]); j += 1

    return out


if __name__ == "__main__":
    assert merge_unique([0, 1, 2], [3, 4, 5]) == [0, 1, 2, 3, 4, 5]
    assert merge_unique([0, 1, 2], [0, 1, 1, 2]) == [0, 1, 2]
    assert merge_unique([], [1, 1, 2]) == [1, 2]
    assert merge_unique([1, 1, 1], []) == [1]
    assert merge_unique([], []) == []
    print("ok")
