# R24-T008 - Failure Path Verification

## Contract

The function accepts a capacity matrix and returns
the maximum flow from the first to the last vertex.

If the sink is initially unreachable, the function returns 0.

Source: algorithms/graph/maximum_flow_bfs.py
- Line 36: deep-copies the input matrix.
- Line 37: initializes total flow to zero.
- Lines 57-58: `if visited[len(new_array) - 1] == 0:`
  followed by `break`.
- Line 75: `return total`; total remains zero
  if no augmenting path was found.
The caller's matrix must remain unchanged.

## Failure cases

- Two disconnected vertices: expected flow 0.
- Five-vertex graph with isolated sink: expected flow 0.
  Vertices: A, B, C, D, E.
  Edges: A->B, A->C, B->D.
  Expected BFS distances from A:
  A=0, B=1, C=1, D=2, E=unreachable.
  Independently computed and asserted in `test_five_vertex_bfs_distances`.
- Partially reachable network: expected flow 0.

## Recovery

After an unsuccessful call, connect the sink using
an edge with capacity 10.

Expected flow after recovery: 10.

Verify matrix contents and row identities to check
that caller-owned data remains unchanged.

## Scope

Failure-path and recovery tests plus a return-contract docstring clarification.
The executable algorithm remains unchanged.

## Verification

Run:
`python3 work/R24-T008/check.py`

Results are recorded in evidence.txt.
