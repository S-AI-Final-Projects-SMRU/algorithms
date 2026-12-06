# R24-T004 — Node Invariant Testing

## Source Contract

Source: algorithms/linked_list/is_cyclic.py
Target: Node

Input: Any Python object supplied to the constructor.

Result: A Node instance storing the supplied object
in val, with next initially set to None.

Ownership: The supplied value is stored by reference,
without copying or modifying it.

Mutation: Node links can be assigned through next.
Reading and traversing these links must preserve them.

Dependencies: No external dependencies or external I/O.

## Invariant

For a valid finite acyclic chain:

- Traversal terminates at None.
- Every expected node is visited exactly once.
- Values appear in their original order.
- Node identities and links remain unchanged.
- Original value references are preserved.

## Fixed Fixtures

| Input | Expected traversal | Expected node count |
|---|---|---|
| A -> B -> C | A, B, C | 3 |
| Empty | Empty | 0 |
| A | A | 1 |
| A -> A -> A | A, A, A | 3 |
| Mutable objects | Original objects in order | 3 |

The empty list is represented by None rather than
a Node instance.

## Generated Cases

100 cases generated using random.Random(42).

Chain lengths: 1 to 20.
Integer values: -10 to 10.

Duplicate values are allowed. Node identity is checked
separately from value equality.

## Mutation Testing

A temporary copy of the source is deliberately modified
so that a new node points to itself instead of None.

The three-node fixture must fail with an AssertionError.

The original repository source remains unchanged.

## Verification

Run:

    python3 work/R24-T004/check.py

Inputs, expected and actual results, tool versions,
test counts and mutation testing results are recorded
in evidence.txt.

No functional source changes are introduced.