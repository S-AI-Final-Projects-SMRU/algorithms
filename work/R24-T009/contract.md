# A* complexity experiment

## Contract
Inputs: weighted adjacency list, start, goal and heuristic.
Output: (path, total_cost), or (None, inf) if unreachable.
The graph is not modified in the tested cases.
Dependencies: Python standard library; no external I/O.

## Experiment
Linear graphs with 100, 500 and 1000 vertices.
E = V - 1, positive integer weights from 1 to 10.
Seeds: 42 through 46, five repetitions per size.
Zero heuristic, fresh graph per repetition.
Expected path: consecutive vertices from 0 to V - 1.
Expected cost: sum of edge weights.

## Measurement
Only the algorithm call is timed.
Correctness checks and instrumentation are outside timing.
Path-copy work is measured separately through heap pushes.

Expected copied elements: V(V + 1)/2 - 1.

## Conclusion
The observed operation counts support quadratic path-copy
work on linear graphs. Timings are descriptive, not pass/fail
thresholds or proof of the general worst-case bound.

No executable algorithm changes were made.
