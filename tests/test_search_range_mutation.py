import pytest

from algorithms.searching.search_range import search_range


@pytest.mark.parametrize(
    "nums,target,expected",
    [
        ([5, 7, 7, 8, 8, 8, 10], 8, [3, 5]),
        ([5, 7, 7, 8, 8, 8, 10], 11, [-1, -1]),
        ([8, 8], 8, [0, 1]),
        ([8], 8, [0, 0]),
        ([], 8, [-1, -1]),
        ([5, 7, 10], 8, [-1, -1]),
    ],
)
def test_search_range_contract(nums, target, expected):
    for _ in range(3):
        fresh = nums.copy()
        assert search_range(fresh, target) == expected
        assert fresh == nums


def test_search_range_left_boundary():
    assert search_range([8, 8], 8) == [0, 1]
