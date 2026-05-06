# Notes

- Problem has three distinct pieces: **parse**, **validate**, **enumerate**.
  Keeping them as separate functions makes the validation errors easy to test.
- `str.split()` with no argument collapses any run of whitespace and returns
  an empty list for a blank line — exactly what the problem asks for ("handle
  multiple spaces, trailing whitespace, blank lines").
- Two validation gotchas that are easy to miss:
  1. A job's run time must be **consistent** everywhere it appears as `Job1`.
     Record the first one and compare on every subsequent mention.
  2. A job that only ever appears as `Job2` still needs a run time declared
     somewhere (as a leaf `<Job> <RunTime>` line) — otherwise the sum for any
     chain through it is undefined.
- **Cycle error line number**: the spec wants the line of "the back edge",
  which (per the invalid-input example `A B 10` / `B A 20` → line 2) means
  the *last* input-order edge that closes the cycle, not whatever edge the
  DFS happens to traverse. After DFS finds a cycle via a gray neighbour,
  walk parent pointers back to rebuild the cycle's edge list, then report
  `max(edge_line[e] for e in cycle)`. Reporting the DFS's own back edge
  naïvely gives the wrong line for inputs like `A B 10` / `B A 20` because
  the DFS may start from `B`, traverse `B→A`, and flag `A→B` (line 1) as
  the back edge.
- **Error format is fixed**: `Input Error at line <N>`. Any detail beyond
  that is internal. The wrapper `InputError.__str__` returns exactly that
  string so callers can just `str(e)`.
- **Chain enumeration**: DFS from every source (in-degree 0) down to every
  sink (out-degree 0). Worst case is exponential in the number of chains
  (e.g. a "diamond lattice"), but for interview-sized inputs that is fine.
- **Ordering rule**: descending by total run time, ties broken by ascending
  lexicographic order of the job-ID list. `key=lambda pr: (-pr[1], pr[0])`
  does both in one sort. Sorting tuples compares lists element-wise, which
  is exactly the required "ascending based on the job IDs in the chain".
- The interview asked for C++ with STL only; this is a Python port that
  preserves the logic. Equivalent C++ would use `std::ifstream` +
  `std::istringstream` for whitespace-tolerant parsing and
  `std::unordered_map<std::string, ...>` for the graph.
