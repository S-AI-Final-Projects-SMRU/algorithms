from collections import deque
from copy import deepcopy

import pytest

from algorithms.graph.maximum_flow_bfs import maximum_flow_bfs


FAILURE_CASES = [
    [[0, 0], [0, 0]],

    [
        # Columns: A, B, C, D, E
        # Expected BFS distances: A=0, B=C=1, D=2.
        # E is unreachable from A.
        [0, 1, 1, 0, 0],  # A
        [0, 0, 0, 1, 0],  # B
        [0, 0, 0, 0, 0],  # C
        [0, 0, 0, 0, 0],  # D
        [0, 0, 0, 0, 0],  # E
    ],

    [
        [0, 5, 0],
        [0, 0, 0],
        [0, 0, 0],
    ],
]


@pytest.mark.parametrize("graph", FAILURE_CASES)
def test_unreachable_sink(graph):
    before = deepcopy(graph)
    row_ids = [id(row) for row in graph]

    result = maximum_flow_bfs(graph)

    print("Input:", before)
    print("Expected flow: 0 | Actual:", result)

    assert result == 0
    assert graph == before
    assert [id(row) for row in graph] == row_ids

    print("Input matrix unchanged")


def test_recovery_after_failure():
    graph = [
        [0, 10, 0],
        [0, 0, 0],
        [0, 0, 0],
    ]

    before = deepcopy(graph)

    assert maximum_flow_bfs(graph) == 0
    assert graph == before

    graph[1][2] = 10
    before = deepcopy(graph)
    row_ids = [id(row) for row in graph]

    result = maximum_flow_bfs(graph)

    assert result == 10
    assert graph == before
    assert [id(row) for row in graph] == row_ids

    print("Failure flow: 0")
    print("Recovery expected: 10 | Actual:", result)
    print("Input matrix unchanged")


def test_five_vertex_bfs_distances():
    graph = FAILURE_CASES[1]
    vertices = ("A", "B", "C", "D", "E")
    distances = dict.fromkeys(vertices)
    distances["A"] = 0
    queue = deque([0])

    while queue:
        src = queue.popleft()
        for dst, capacity in enumerate(graph[src]):
            if capacity > 0 and distances[vertices[dst]] is None:
                distances[vertices[dst]] = distances[vertices[src]] + 1
                queue.append(dst)

    expected = {"A": 0, "B": 1, "C": 1, "D": 2, "E": None}

    print("Expected BFS distances:", expected)
    print("Actual BFS distances:", distances)

    assert distances == expected
    assert maximum_flow_bfs(graph) == 0
