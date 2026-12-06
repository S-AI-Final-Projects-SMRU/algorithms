from pathlib import Path
import subprocess
import sys

import pytest


root = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(root))

from algorithms.array.max_ones_index import max_ones_index


cases = [
    ([1, 1, 0, 0, 1, 0, 1, 1, 1, 0, 1, 1, 1], 9),
    ([1, 1, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 1], 3),
    ([1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], -1),
    ([1, 1, 1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 1, 1], 9),
    ([], -1),
    ([0], 0),
    ([0, 0, 0], 0),
    ([1, 0, 1, 0, 1], 1),
]

command = [
    sys.executable,
    "-m",
    "pytest",
    "-v",
    "tests/test_array.py::TestMaxOnesIndex",
]

lines = [
    "Task: R24-T001",
    "Runner: python3 work/R24-T001/check.py",
    f"Python: {sys.version}",
    f"pytest: {pytest.__version__}",
    f"Command: {command!r}",
    "",
    "Expected versus actual results:",
]

failed = False

for array, expected in cases:
    actual = max_ones_index(array.copy())
    passed = actual == expected
    failed = failed or not passed

    lines.append(
        f"Input: {array} | Expected: {expected} | "
        f"Actual: {actual} | {'PASS' if passed else 'FAIL'}"
    )

array = [1, 0, 1, 0, 1]
expected = [1, 0, 1, 0, 1]

max_ones_index(array)

passed = array == expected
failed = failed or not passed

lines.append(
    f"Mutation | Expected: {expected} | "
    f"Actual: {array} | {'PASS' if passed else 'FAIL'}"
)

result = subprocess.run(
    command,
    cwd=root,
    capture_output=True,
    text=True,
)

exit_code = result.returncode or int(failed)

lines.extend([
    "",
    f"Direct checks: {len(cases) + 1}",
    "",
    result.stdout,
    result.stderr,
    f"Exit code: {exit_code}",
])

evidence = "\n".join(lines) + "\n"

Path(__file__).with_name("evidence.txt").write_text(
    evidence,
    encoding="utf-8",
)

print(evidence)

raise SystemExit(exit_code)