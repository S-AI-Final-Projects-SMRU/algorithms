# R24-T007 - Executable Documentation

## Original example

Insert hello: world into an empty hash table.

Expected:
- Initial length: 0
- Final length: 1
- Stored value: world
- Node next reference: None

## Neighboring example

Use a table with one bucket and insert two distinct keys.

Expected:
- Chain: hello -> python -> None
- Final length: 2
- Both stored values remain retrievable.

## Scope

Extend the _Node docstring with executable examples.
No algorithm or public interface changes.

## Verification

Run:
`python3 work/R24-T007/check.py`

The runner executes doctests and focused pytest tests
and records their outputs in evidence.txt.
