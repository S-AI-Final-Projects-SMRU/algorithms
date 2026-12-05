# R24-T003 — Meeting Rooms Contract

## Original Source Contract

Source: algorithms/sorting/meeting_rooms.py

Input: A list of interval objects with start and end
attributes, where start < end.

Output: True if no meetings overlap, otherwise False.

Mutation: The original list and its interval objects
remain unchanged because sorted() creates a new list.

Dependencies: No external dependencies or external I/O.

## Expected Results

| Input | Expected |
|---|---|
| [[3,4],[1,2],[2,3]] | True |
| [[2,3],[2,3],[1,2]] | False |
| [[1,2],[2,3],[3,4]] | True |
| [[3,4],[2,3],[1,2]] | True |
| [] | True |
| [[1,2]] | True |
| [[1,4],[2,3]] | False |
| [[1,3],[2,4]] | False |
| [[1,2],[2,4]] | True |

The original fixtures were adapted to valid interval
objects because the function returns a Boolean,
not a sorted list.

## Independent Oracle

The oracle checks every pair of intervals for overlap.

Two intervals overlap when:

a.start < b.end and b.start < a.end

The oracle does not sort or call the original function.

All 85 generated inputs and 9 fixed fixtures are
checked for correctness and input preservation.

## Complexity

Original algorithm:
- Best time: O(n)
- Average and worst time: O(n log n)
- Auxiliary space: O(n)

Independent oracle:
- Worst time: O(n^2)

## Verification

Run:

    python3 work/R24-T003/check.py

Actual inputs, results, test counts and tool versions
are recorded in evidence.txt.

No functional algorithm changes are introduced.