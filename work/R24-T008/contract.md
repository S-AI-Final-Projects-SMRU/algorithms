# R24-T008 - Failure Path Verification

## Contract

The function accepts a capacity matrix and returns
the maximum flow from the first to the last vertex.

An unreachable sink produces a flow of zero.
The caller's matrix must remain unchanged.

## Failure cases

- Two disconnected vertices: expected flow 0.
- Five-vertex graph with isolated sink: expected flow 0.
- Partially reachable network: expected flow 0.

## Recovery

After an unsuccessful call, connect the sink using
an edge with capacity 10.

Expected flow after recovery: 10.

Verify matrix contents and row identities to check
that caller-owned data remains unchanged.

## Scope

Only failure-path and recovery tests are added.
The original implementation remains unchanged.

## Verification

Run:
`python3 work/R24-T008/check.py`

Results are recorded in evidence.txt.
