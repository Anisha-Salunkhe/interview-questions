"""Online k-th percentile using two heaps.

Invariant (nearest-rank percentile):
    lower_ (max-heap) holds the smallest ceil(n * k / 100) scores.
    upper_ (min-heap) holds the remaining scores.
    The k-th percentile student is lower_'s max.

Python's ``heapq`` is a min-heap only, so the "max-heap" is implemented
by negating the key we push.

    observe:  O(log n)
    get:      O(1)
"""

from __future__ import annotations

import heapq
import math
from dataclasses import dataclass, field
from itertools import count


@dataclass(frozen=True)
class Student:
    score: int
    name: str


@dataclass
class Percentile:
    k: int                                # 1..100
    _tiebreak: "count[int]" = field(default_factory=count)
    # entries are (key, tiebreak, student); tiebreak keeps the heap stable
    # and dodges comparing Student objects when scores collide.
    _lower: list[tuple[int, int, Student]] = field(default_factory=list)  # max-heap via negated key
    _upper: list[tuple[int, int, Student]] = field(default_factory=list)  # min-heap
    _size: int = 0

    def __post_init__(self) -> None:
        if not 1 <= self.k <= 100:
            raise ValueError("k must be in [1, 100]")

    def observe(self, student: Student) -> None:
        entry_lower = (-student.score, next(self._tiebreak), student)
        entry_upper = (student.score, next(self._tiebreak), student)

        # Route into the right heap.
        if not self._lower or student.score <= -self._lower[0][0]:
            heapq.heappush(self._lower, entry_lower)
        else:
            heapq.heappush(self._upper, entry_upper)
        self._size += 1

        # Rebalance so |lower| == target.
        target = self._target_lower_size()
        while len(self._lower) > target:
            _, _, s = heapq.heappop(self._lower)
            heapq.heappush(self._upper, (s.score, next(self._tiebreak), s))
        while len(self._lower) < target and self._upper:
            _, _, s = heapq.heappop(self._upper)
            heapq.heappush(self._lower, (-s.score, next(self._tiebreak), s))

    def get(self) -> Student:
        if not self._lower:
            raise RuntimeError("get() before any observe()")
        return self._lower[0][2]

    def _target_lower_size(self) -> int:
        # Nearest-rank: position = ceil(n * k / 100), at least 1.
        return max(1, math.ceil(self._size * self.k / 100))


if __name__ == "__main__":
    students = [Student(i, f"s{i}") for i in range(1, 6)]
    for k, expected in [(30, 2), (60, 3), (70, 4), (100, 5)]:
        p = Percentile(k)
        for s in students:
            p.observe(s)
        assert p.get().score == expected, (k, p.get().score)

    # 1..100
    hundred = [Student(i, f"s{i}") for i in range(1, 101)]
    for k, expected in [(30, 30), (60, 60), (100, 100)]:
        p = Percentile(k)
        for s in hundred:
            p.observe(s)
        assert p.get().score == expected, (k, p.get().score)

    print("ok")
