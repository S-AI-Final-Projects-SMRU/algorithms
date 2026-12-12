from algorithms.data_structures.separate_chaining_hash_table import (
    SeparateChainingHashTable,
    _Node,
)


def test_documented_example():
    table = SeparateChainingHashTable()

    assert len(table) == 0
    print("Initial length: 0")

    table.put("hello", "world")

    node = table._table[table.hash("hello")]

    assert isinstance(node, _Node)
    assert node.key == "hello"
    assert node.value == "world"
    assert node.next is None
    assert len(table) == 1
    assert table.get("hello") == "world"

    print("Node: ('hello', 'world', None)")
    print("Expected length: 1 | Actual:", len(table))

    del table["hello"]

    assert len(table) == 0
    assert table.get("hello") is None


def test_neighboring_collision_example():
    table = SeparateChainingHashTable(size=1)

    table.put("hello", "world")
    table.put("python", "language")

    first = table._table[0]
    second = first.next

    assert isinstance(first, _Node)
    assert isinstance(second, _Node)

    assert first.key == "hello"
    assert first.value == "world"
    assert second.key == "python"
    assert second.value == "language"
    assert second.next is None

    assert len(table) == 2
    assert table.get("hello") == "world"
    assert table.get("python") == "language"

    print("Chain: hello -> python -> None")
    print("Expected length: 2 | Actual:", len(table))
