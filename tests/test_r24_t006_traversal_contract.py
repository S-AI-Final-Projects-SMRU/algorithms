"""Regression tests for the AVL traversal contract."""

import random

import pytest

from algorithms.data_structures.avl_tree import AvlTree


CASES = [
    [],
    [1],
    [0],
    [-1],
    [1, 2],
    [2, 1],
    [1, 2, 3],
    [3, 2, 1],
    [3, 1, 2],
    [1, 3, 2],
    [5, 3, 7, 1, 4],
    [5, 5, 5],
    [2, 1, 2, 3, 1],
    [-5, -2, -9],
    [-2, 0, 2],
    list(range(20)),
    list(range(20, 0, -1)),
    [10, 5, 15, 3, 7, 12, 20],
    [1000000, -1000000, 0],
    [8, 4, 12, 2, 6, 10, 14],
]

rng = random.Random(24)

CASES.extend(
    [rng.randint(-30, 30) for _ in range(50)]
    for _ in range(10)
)


def snapshot(tree):
    """Capture structure, node identity and AVL metadata."""
    if tree.node is None:
        return (id(tree), tree.height, tree.balance, None)

    return (
        id(tree),
        id(tree.node),
        tree.node.val,
        tree.height,
        tree.balance,
        snapshot(tree.node.left),
        snapshot(tree.node.right),
    )


@pytest.mark.parametrize("values", CASES)
def test_traversal_contract(values):
    tree = AvlTree()

    for value in values:
        tree.insert(value)

    # Independent oracle: sorted unique inserted keys.
    expected = sorted(set(values))

    before = snapshot(tree)

    actual = tree.in_order_traverse()
    repeated = tree.in_order_traverse()

    print(
        f"\nInput: {values}"
        f"\nExpected: {expected}"
        f"\nActual: {actual}"
        f"\nRepeated: {repeated}"
    )

    assert isinstance(actual, list)
    assert actual == expected
    assert repeated == expected
    assert actual is not repeated
    assert snapshot(tree) == before

    # Modifying the returned list must not modify the tree.
    actual.append(999999999)
    assert tree.in_order_traverse() == expected
    assert snapshot(tree) == before
