from copy import deepcopy

from algorithms.graph.a_star import a_star


def test_a_star_documented_example():
    graph = {
        "A": [("B", 1)],
        "B": [("C", 2)],
        "C": [],
    }
    original = deepcopy(graph)

    assert a_star(graph, "A", "C", lambda n: 0) == (
        ["A", "B", "C"], 3
    )
    assert graph == original


def test_a_star_neighboring_example():
    graph = {
        "A": [("B", 1), ("C", 5)],
        "B": [("C", 2)],
        "C": [],
    }
    original = deepcopy(graph)

    assert a_star(graph, "A", "C", lambda n: 0) == (
        ["A", "B", "C"], 3
    )
    assert graph == original
