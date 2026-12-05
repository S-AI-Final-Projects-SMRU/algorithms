# R24-T005 — Insertion Sort Repeatability

## Source Contract

Source: algorithms/sorting/insertion_sort.py
Target: insertion_sort

Input: A list of integers, including an empty list.

Output: The supplied list sorted in ascending order,
preserving all elements and their multiplicities.

Mutation: The function sorts the original list in place
and returns the same list object.

## External Dependencies

Time: None.
Randomness: None.
Network: None.
File operations: None.
GUI interaction: None.
Shared global state: None.

No dependency injection or mocking is necessary.

## Test Fixtures

| Input | Expected output |
|---|---|
| [3, 1, 2] | [1, 2, 3] |
| [2, 2, 1] | [1, 2, 2] |
| [1, 2, 3] | [1, 2, 3] |
| [3, 2, 1] | [1, 2, 3] |
| [] | [] |
| [1] | [1] |
| [-3, 0, -1] | [-3, -1, 0] |

## Repeatability and Isolation

Each fixture is tested twice using independent copies
and once after sorting another valid input.

Earlier results must remain unchanged after later calls.
Unprocessed input copies must also remain unchanged.

Repeated sorting of the same list must preserve its
sorted values and object identity.

## Complexity

Best-case time: O(n)
Average-case time: O(n^2)
Worst-case time: O(n^2)
Auxiliary space: O(1)

## Verification

Run:

    python3 work/R24-T005/check.py

The runner records inputs, expected and actual outputs,
tool versions, test results and exit status.

The original implementation and public interface
remain unchanged.
