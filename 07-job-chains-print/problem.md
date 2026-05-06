# Print of Job Chains

**Source:** On-site coding round, language: C++.

## Problem

You are given a job dependency graph described in a text file. Each line of
the file follows one of the two formats below:

```
<Job1> <Job2> <RunTime>
<Job1> <RunTime>
```

- `Job1` and `Job2` are job IDs, each one or more alphabet letters only.
- `Job2` depends on `Job1` (i.e. `Job1 → Job2`).
- `RunTime` is a non-negative integer or floating-point number (zero allowed)
  representing the execution time of `Job1`.
- If a job has no other jobs depending on it, the second format
  `<Job1> <RunTime>` is used to record its run time.

## Task

1. **Construct** the job dependency graph from the input file.
2. **Validate** the input according to the rules listed below.
3. **Print all chains** in *descending* order of total run time.
   - Total run time of a chain = sum of the run times of all jobs in it.
   - If multiple chains have the same total run time, print them in
     *ascending* order based on the job IDs in the chain (lexicographic).

A chain is a maximal path in the DAG — from a source (no incoming edges) to
a sink (no outgoing edges).

### Output format

```
<TotalTime>: <Job> -> <Job> -> ...
```

### Example

Input:

```
A B 10
B C 20
B D 20
C 30
D 40
A E 10
E F 20
F 30
```

Expected output:

```
70: A -> B -> D
60: A -> B -> C
60: A -> E -> F
```

## Error handling

If the input violates any expectation, print an error in the form:

```
Input Error at line <N>
```

where `<N>` is the 1-based line number.

Examples of invalid input:

| Line            | Reason                                 |
|-----------------|----------------------------------------|
| `A B C 10`      | too many fields                        |
| `A B`           | missing numeric field                  |
| `10`            | missing job field                      |
| `A D -10`       | negative run time                      |
| `A B 10` / `A C 20` | conflicting execution time for job A |
| `A B 10` / `B A 20` | cycle detected (back edge at this line) |

## Deliverables

- A C++ program implementing the above logic, plus tests demonstrating
  correctness across valid and invalid inputs.

The provided skeleton is:

```cpp
#include <bits/stdc++.h>

/*
 * Complete the 'printJobChains' function below.
 *
 * The function accepts STRING_ARRAY lines as parameter.
 */
void printJobChains(vector<string> lines) {

}
```

## Implementation constraints

- No third-party libraries. C++ STL only.
