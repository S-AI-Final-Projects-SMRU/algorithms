# R24-T006 - AVL Tree Traversal Refactoring

## Existing contract

- Input: An AVL tree populated using insert().
- Output: A list of stored keys in ascending order.
- Empty tree returns an empty list.
- Duplicate insertions do not create duplicate keys.
- Traversal does not modify the tree.
- Each traversal returns an independent list.

## Refactoring scope

Simplify in_order_traverse() while preserving its
existing behaviour and public interface.

Insertion, rotations, height updates and balancing
remain outside the refactoring scope.

## Verification

The focused suite contains 10 new regression tests
and 6 existing AVL tree tests.

Checks include empty trees, duplicate keys, rotation
scenarios, negative values, traversal independence
and preservation of tree structure.

## Commands

Before refactoring:
`python3 work/R24-T006/check.py baseline`

After refactoring:
`python3 work/R24-T006/check.py evidence`

Both runs must pass the same focused test suite.
