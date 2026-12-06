# R24-T002 — Factorial Boundary Analysis

## Source Contract

Source: algorithms/math/factorial.py

The factorial docstring specifies a non-negative integer n
and an optional positive integer modulus.

The existing input guards require:
- isinstance(n, int) and n >= 0
- mod is None or (isinstance(mod, int) and mod > 0)

The function returns n! without a modulus and n! % mod
when a modulus is provided.

Inputs are not mutated. The function has no external
dependencies or external I/O.

## Boundary Table

| Input (n, mod) | Classification | Expected | Source |
|---|---|---|---|
| (-1, None) | Unsupported | ValueError | n guard |
| (0, None) | Lower boundary | 1 | n guard and factorial definition |
| (1, None) | Above boundary | 1 | Return contract |
| (2, None) | Valid interior | 2 | Return contract |
| (5, None) | Valid interior | 120 | Docstring example |
| (1.5, None) | Unsupported | ValueError | n type guard |
| ("5", None) | Unsupported | ValueError | n type guard |
| (None, None) | Unsupported | ValueError | n type guard |
| (5, -1) | Unsupported | ValueError | mod guard |
| (5, 0) | Below modulus boundary | ValueError | mod guard |
| (0, 1) | Valid boundary | 0 | Modular return contract |
| (1, 1) | Valid boundary | 0 | Modular return contract |
| (2, 1) | Valid boundary | 0 | Modular return contract |
| (0, 2) | Above modulus boundary | 1 | Modular return contract |
| (1, 2) | Above modulus boundary | 1 | Modular return contract |
| (2, 2) | Valid modular input | 0 | Modular return contract |
| (3, 5) | Valid modular input | 1 | Modular return contract |
| (5, 6) | Valid modular input | 0 | Modular return contract |
| (5, 1.5) | Unsupported | ValueError | mod type guard |
| (5, "2") | Unsupported | ValueError | mod type guard |

## Confirmed Defect

The original implementation returns 1 for factorial(0, 1)
and factorial(1, 1), although the documented modular
return contract requires 0.

The original implementation was tested before applying
the correction.

Baseline results:
- 10 tests passed.
- 2 tests failed.
- 1 unrelated recursive test was deselected.
- Exit code: 1.

See baseline.txt for the original test execution.

## Correction

Added a modulus-one check after the existing input guards.
This fixes the demonstrated defect without changing the
public interface or introducing new rejection rules.

Boolean handling remains unchanged from the original source.
The factorial_recur implementation remains unchanged.

## Complexity

Worst-case time complexity: O(n).
Auxiliary space complexity: O(1).

Complexities follow the original arithmetic convention.

## Verification

Run:

    python3 work/R24-T002/check.py

See evidence.txt for the actual execution results.