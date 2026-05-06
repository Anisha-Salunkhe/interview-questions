"""Print of Job Chains.

Parses a job dependency graph, validates it, and prints all source-to-sink
chains in descending order of total run time (ties broken by the chain's
job-ID sequence, ascending).

Line formats (fields separated by one or more spaces; trailing whitespace
and blank lines are tolerated):

    <Job1> <Job2> <RunTime>    # edge Job1 -> Job2; RunTime is Job1's
    <Job1> <RunTime>           # leaf job Job1 (no successors) with RunTime

Job IDs are alphabetic; RunTime is a non-negative int/float (0 allowed).

On any validation failure this module raises ``InputError`` whose string
form is ``"Input Error at line <N>"`` — matching the required error format.
"""

from __future__ import annotations

import re
from collections import defaultdict

JOB_RE = re.compile(r"^[A-Za-z]+$")


class InputError(ValueError):
    def __init__(self, lineno: int, detail: str = "") -> None:
        self.lineno = lineno
        self.detail = detail
        super().__init__(f"Input Error at line {lineno}")


def _parse_runtime(s: str) -> float:
    # float() accepts "inf"/"nan"; reject those to stay in the spec.
    if s.lower() in {"inf", "-inf", "nan", "+inf"}:
        raise ValueError
    return float(s)


def parse(lines: list[str]) -> tuple[dict[str, list[str]], dict[str, float]]:
    adj: dict[str, list[str]] = defaultdict(list)
    runtime: dict[str, float] = {}
    seen_edge: set[tuple[str, str]] = set()
    edge_line: dict[tuple[str, str], int] = {}

    def set_runtime(job: str, rt: float, lineno: int) -> None:
        if rt < 0:
            raise InputError(lineno, "negative run time")
        if job in runtime and runtime[job] != rt:
            raise InputError(lineno, f"conflicting execution time for job {job}")
        runtime[job] = rt

    for i, raw in enumerate(lines, start=1):
        parts = raw.split()  # collapses whitespace; empty line -> []
        if not parts:
            continue

        if len(parts) == 2:
            job1, rt_str = parts
            if not JOB_RE.match(job1):
                raise InputError(i, "missing job field")
            try:
                rt = _parse_runtime(rt_str)
            except ValueError as exc:
                raise InputError(i, "missing numeric field") from exc
            set_runtime(job1, rt, i)
            adj.setdefault(job1, [])

        elif len(parts) == 3:
            job1, job2, rt_str = parts
            if not JOB_RE.match(job1) or not JOB_RE.match(job2):
                raise InputError(i, "bad job id")
            try:
                rt = _parse_runtime(rt_str)
            except ValueError as exc:
                raise InputError(i, "missing numeric field") from exc
            set_runtime(job1, rt, i)
            adj.setdefault(job2, [])
            if (job1, job2) not in seen_edge:
                adj[job1].append(job2)
                seen_edge.add((job1, job2))
                edge_line[(job1, job2)] = i

        else:
            raise InputError(i, "too many fields" if len(parts) > 3 else "missing field")

    # Every job referenced must have a known run time.
    for job in adj:
        if job not in runtime:
            raise InputError(len(lines), f"job {job} has no run time")

    _detect_cycle(adj, edge_line)
    return adj, runtime


def _detect_cycle(
    adj: dict[str, list[str]], edge_line: dict[tuple[str, str], int]
) -> None:
    """Find a cycle and report it at the line of the latest edge that closes it.

    The problem statement treats the *last* edge (in input order) that
    completes the cycle as "the back edge", not whichever edge the DFS
    happens to traverse last. So after DFS locates a cycle, we take the
    max line number among all edges on the cycle.
    """
    WHITE, GRAY, BLACK = 0, 1, 2
    color = {u: WHITE for u in adj}
    parent: dict[str, str] = {}

    def report(cycle_edges: list[tuple[str, str]]) -> None:
        raise InputError(max(edge_line[e] for e in cycle_edges), "cycle detected")

    def dfs(u: str) -> None:
        color[u] = GRAY
        for v in adj[u]:
            if color[v] == GRAY:
                # Recover the cycle v -> ... -> u -> v via parent pointers.
                cycle = [(u, v)]
                cur = u
                while cur != v:
                    p = parent[cur]
                    cycle.append((p, cur))
                    cur = p
                report(cycle)
            if color[v] == WHITE:
                parent[v] = u
                dfs(v)
        color[u] = BLACK

    for u in list(adj):
        if color[u] == WHITE:
            dfs(u)


def chains(
    adj: dict[str, list[str]], runtime: dict[str, float]
) -> list[tuple[list[str], float]]:
    """Enumerate source-to-sink paths; return (path, total_runtime) pairs."""
    incoming = {u: 0 for u in adj}
    for u in adj:
        for v in adj[u]:
            incoming[v] += 1
    sources = [u for u, d in incoming.items() if d == 0]

    out: list[tuple[list[str], float]] = []
    path: list[str] = []

    def walk(u: str, total: float) -> None:
        path.append(u)
        total += runtime[u]
        if not adj[u]:
            out.append((path.copy(), total))
        else:
            for v in adj[u]:
                walk(v, total)
        path.pop()

    for s in sorted(sources):
        walk(s, 0.0)
    return out


def _fmt_total(t: float) -> str:
    return str(int(t)) if t.is_integer() else str(t)


def format_chains(result: list[tuple[list[str], float]]) -> str:
    lines = [f"{_fmt_total(total)}: {' -> '.join(path)}" for path, total in result]
    return "\n".join(lines)


def solution(text: str) -> str:
    """Parse ``text``, enumerate chains, return the formatted output string.

    On invalid input returns the ``"Input Error at line <N>"`` string instead.
    """
    try:
        adj, runtime = parse(text.splitlines())
    except InputError as e:
        return str(e)
    result = chains(adj, runtime)
    result.sort(key=lambda pr: (-pr[1], pr[0]))  # desc by total, asc by path
    return format_chains(result)


if __name__ == "__main__":
    # Example from the problem statement.
    sample = """\
A B 10
B C 20
B D 20
C 30
D 40
A E 10
E F 20
F 30
"""
    expected = "70: A -> B -> D\n60: A -> B -> C\n60: A -> E -> F"
    assert solution(sample) == expected, solution(sample)

    # Whitespace tolerance.
    messy = "\n   A  B   10\n\nB C 20\n C 30\n"
    # chain A->B->C = 10+20+30 = 60
    assert solution(messy) == "60: A -> B -> C"

    # Error cases — all must report "Input Error at line N".
    assert solution("A B C 10\n") == "Input Error at line 1"           # too many fields
    assert solution("A 1\nA B\n") == "Input Error at line 2"           # missing numeric
    assert solution("10\n") == "Input Error at line 1"                 # missing job field
    assert solution("A 1\nA D -10\n") == "Input Error at line 2"       # negative runtime
    assert solution("A B 10\nA C 20\nB 1\nC 1\n") == "Input Error at line 2"  # conflict
    assert solution("A B 10\nB A 20\n") == "Input Error at line 2"     # cycle back edge

    print("ok")
