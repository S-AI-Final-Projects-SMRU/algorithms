from pathlib import Path
import subprocess
import sys

import pytest


ROOT = Path(__file__).resolve().parents[2]
WORK = Path(__file__).resolve().parent

sys.path.insert(0, str(ROOT))

from algorithms.math.factorial import factorial


cases = [
    ((0,), 1),
    ((1,), 1),
    ((2,), 2),
    ((5,), 120),
    ((-1,), ValueError),
    ((1.5,), ValueError),
    (("5",), ValueError),
    ((None,), ValueError),
    ((5, None), 120),
    ((5, -1), ValueError),
    ((5, 0), ValueError),
    ((5, 1.5), ValueError),
    ((5, "2"), ValueError),
    ((0, 1), 0),
    ((1, 1), 0),
    ((2, 1), 0),
    ((0, 2), 1),
    ((1, 2), 1),
    ((2, 2), 0),
    ((3, 5), 1),
    ((5, 6), 0),
]

lines = [
    "R24-T002 - Factorial Boundary Checks",
    "",
    "Command: python3 work/R24-T002/check.py",
    f"Python version: {sys.version}",
    f"Pytest version: {pytest.__version__}",
    "",
    "Direct checks:",
]

failed = 0

for args, expected in cases:
    try:
        actual = factorial(*args)
    except Exception as exc:
        actual = type(exc)

    passed = actual == expected

    if not passed:
        failed += 1

    expected_text = (
        expected.__name__
        if isinstance(expected, type)
        else repr(expected)
    )

    actual_text = (
        actual.__name__
        if isinstance(actual, type)
        else repr(actual)
    )

    lines.append(
        f"factorial{args!r} | "
        f"Expected: {expected_text} | "
        f"Actual: {actual_text} | "
        f"{'PASS' if passed else 'FAIL'}"
    )

lines.extend([
    "",
    f"Direct check count: {len(cases)}",
    f"Passed: {len(cases) - failed}",
    f"Failed: {failed}",
    "",
])

command = [
    sys.executable,
    "-m",
    "pytest",
    "-v",
    "tests/test_math.py::TestFactorial",
    "-k",
    "not recur",
]

result = subprocess.run(
    command,
    cwd=ROOT,
    capture_output=True,
    text=True,
)

exit_code = result.returncode or int(failed > 0)

lines.extend([
    "Focused pytest command:",
    repr(command),
    "",
    result.stdout,
    result.stderr,
    f"Pytest exit code: {result.returncode}",
    f"Final exit code: {exit_code}",
])

evidence = "\n".join(lines) + "\n"

(WORK / "evidence.txt").write_text(
    evidence,
    encoding="utf-8",
)

print(evidence)

sys.exit(exit_code)