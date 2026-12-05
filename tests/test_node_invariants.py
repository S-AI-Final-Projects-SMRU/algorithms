import random

import pytest

from algorithms.linked_list.is_cyclic import Node


def check_chain(values):
    nodes = [Node(value) for value in values]

    for node, value in zip(nodes, values):
        assert node.val is value
        assert node.next is None

    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]

    head = nodes[0] if nodes else None
    current = head
    visited = []

    for _ in range(len(nodes)):
        assert current is not None
        visited.append(current)
        current = current.next

    actual_values = [node.val for node in visited]

    print(
        f"Input: {values!r} | "
        f"Expected: {values!r} | "
        f"Actual: {actual_values!r} | "
        f"Terminated: {current is None} | "
        f"Unique nodes: {len(set(map(id, visited)))}"
    )

    assert current is None
    assert actual_values == values
    assert len(visited) == len(nodes)
    assert len(set(map(id, visited))) == len(nodes)

    for i, node in enumerate(nodes):
        expected_next = (
            nodes[i + 1] if i + 1 < len(nodes) else None
        )

        assert visited[i] is node
        assert node.val is values[i]
        assert node.next is expected_next

    print("Value ownership and node links: preserved")


def test_three_distinct_nodes():
    check_chain(["A", "B", "C"])


def test_empty_list():
    check_chain([])


def test_single_node():
    check_chain(["A"])


def test_duplicate_values():
    check_chain(["A", "A", "A"])


def test_mutable_value_ownership():
    check_chain([[1, 2], {"key": 3}, [1, 2]])


rng = random.Random(42)

GENERATED = [
    [rng.randint(-10, 10) for _ in range(rng.randint(1, 20))]
    for _ in range(100)
]


@pytest.mark.parametrize("values", GENERATED)
def test_generated_chains(values):
    check_chain(values)