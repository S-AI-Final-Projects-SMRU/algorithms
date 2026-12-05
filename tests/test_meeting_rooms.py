from itertools import product
from types import SimpleNamespace

import pytest

from algorithms.sorting.meeting_rooms import can_attend_meetings


FIXTURES = [
    ([(3, 4), (1, 2), (2, 3)], True),
    ([(2, 3), (2, 3), (1, 2)], False),
    ([(1, 2), (2, 3), (3, 4)], True),
    ([(3, 4), (2, 3), (1, 2)], True),
    ([], True),
    ([(1, 2)], True),
    ([(1, 4), (2, 3)], False),
    ([(1, 3), (2, 4)], False),
    ([(1, 2), (2, 4)], True),
]


def oracle(intervals):
    for i, a in enumerate(intervals):
        for b in intervals[i + 1:]:
            if a.start < b.end and b.start < a.end:
                return False
    return True


def check_case(pairs, expected):
    intervals = [
        SimpleNamespace(start=s, end=e)
        for s, e in pairs
    ]

    before = [(id(x), x.start, x.end) for x in intervals]

    actual = can_attend_meetings(intervals)

    unchanged = [
        (id(x), x.start, x.end) for x in intervals
    ] == before

    print(
        f"Input: {pairs!r} | "
        f"Expected: {expected} | "
        f"Actual: {actual} | "
        f"Unchanged: {unchanged}"
    )

    assert actual is expected
    assert unchanged is True


@pytest.mark.parametrize("pairs,expected", FIXTURES)
def test_fixed_cases(pairs, expected):
    check_case(pairs, expected)


POOL = [(0, 1), (0, 2), (1, 2), (2, 3)]

GENERATED = [
    pairs
    for size in range(4)
    for pairs in product(POOL, repeat=size)
]


@pytest.mark.parametrize("pairs", GENERATED)
def test_generated_cases(pairs):
    intervals = [
        SimpleNamespace(start=s, end=e)
        for s, e in pairs
    ]

    check_case(pairs, oracle(intervals))