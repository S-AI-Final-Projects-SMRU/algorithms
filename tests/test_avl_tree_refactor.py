import pytest

from algorithms.data_structures.avl_tree import AvlTree


FIXTURES = [
    ([], []),
    ([5], [5]),
    ([3, 1, 2], [1, 2, 3]),
    ([2, 2, 1], [1, 2]),
    ([1, 2, 3], [1, 2, 3]),
    ([3, 2, 1], [1, 2, 3]),
    ([1, 3, 2], [1, 2, 3]),
    ([0, -2, 4], [-2, 0, 4]),
    ([5, 5, 5], [5]),
    ([4, 2, 6, 1, 3, 5, 7], [1, 2, 3, 4, 5, 6, 7]),
]


def snapshot(tree):
    if tree.node is None:
        return (id(tree), None, tree.height, tree.balance)

    return (
        id(tree),
        id(tree.node),
        tree.node.val,
        tree.height,
        tree.balance,
        snapshot(tree.node.left),
        snapshot(tree.node.right),
    )


@pytest.mark.parametrize("keys,expected", FIXTURES)
def test_traversal(keys, expected):
    tree = AvlTree()

    for key in keys:
        tree.insert(key)

    before = snapshot(tree)

    first = tree.in_order_traverse()
    second = tree.in_order_traverse()

    print(
        f"Input: {keys} | Expected: {expected} | "
        f"Actual: {first}"
    )

    assert first == expected
    assert second == expected
    assert first is not second
    assert snapshot(tree) == before

    first.append(999)
    assert tree.in_order_traverse() == expected
    assert snapshot(tree) == before

    print("Tree unchanged and result independence verified")
