import pytest

from algorithms.sorting.insertion_sort import insertion_sort


FIXTURES = [
    ([3, 1, 2], [1, 2, 3]),
    ([2, 2, 1], [1, 2, 2]),
    ([1, 2, 3], [1, 2, 3]),
    ([3, 2, 1], [1, 2, 3]),
    ([], []),
    ([1], [1]),
    ([-3, 0, -1], [-3, -1, 0]),
]


def check_sort(array, expected, label):
    original = array.copy()
    result = insertion_sort(array)

    print(
        f"{label} | Input: {original} | "
        f"Expected: {expected} | Actual: {result} | "
        f"Same object: {result is array}"
    )

    assert result == expected
    assert array == expected
    assert result is array

    return result


@pytest.mark.parametrize("values,expected", FIXTURES)
def test_repeatability(values, expected):
    original = values.copy()

    first = values.copy()
    second = values.copy()
    third = values.copy()

    first_result = check_sort(first, expected, "First run")

    assert second == original
    assert third == original

    second_result = check_sort(second, expected, "Second run")

    assert first_result == expected
    assert first_result is not second_result
    assert third == original

    other = [9, -4, 9, 0]
    other_result = check_sort(
        other, [-4, 0, 9, 9], "Intervening run"
    )

    assert first_result == expected
    assert second_result == expected
    assert third == original

    third_result = check_sort(third, expected, "Third run")

    assert first_result == expected
    assert second_result == expected
    assert third_result == expected
    assert other_result == [-4, 0, 9, 9]

    assert third_result is not first_result
    assert third_result is not second_result
    assert values == original

    print("Repeatability and input isolation: verified")


@pytest.mark.parametrize("values,expected", FIXTURES)
def test_repeated_same_object(values, expected):
    array = values.copy()

    first = check_sort(array, expected, "Initial sort")
    second = check_sort(array, expected, "Repeated sort")

    assert first is second
    assert first is array
    assert array == expected

    print("Repeated in-place sorting: verified")
    