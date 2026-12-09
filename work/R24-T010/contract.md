# Search Range - Mutation-resistant testing

## Public contract
Input: sorted integer list and integer target.
Output: [first, last] indices or [-1, -1] if absent.
Mutation: input list remains unchanged.
External dependencies: none.

## Protected condition
The comparison target <= nums[mid] ensures that
binary search continues towards the leftmost occurrence.

## Deliberate mutation
Replace <= with < in a temporary source copy.

## Minimal counterexample
Input: [8, 8]
Target: 8
Expected: [0, 1]
Predicted mutant result: [1, 1]

Both elements equal the target, so the first index
must be 0 and the last index must be 1.

A singleton cannot expose this boundary mistake.
The deliberate mutation must never enter production code.
