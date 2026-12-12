from pathlib import Path
import subprocess
import sys

import pytest


ROOT = Path(__file__).resolve().parents[2]

commands = [
    [
        sys.executable, "-m", "doctest", "-v",
        "algorithms/data_structures/separate_chaining_hash_table.py",
    ],
    [
        sys.executable, "-m", "pytest", "-v", "-s",
        "tests/test_separate_chaining_example.py",
        "tests/test_data_structures.py::TestSeparateChainingHashTable",
        "tests/test_map.py::TestSeparateChainingHashTable",
    ],
]

report = [
    "R24-T007 - Executable Documentation",
    f"Python version: {sys.version}",
    f"Pytest version: {pytest.__version__}",
]

exit_code = 0

for command in commands:
    result = subprocess.run(
        command, cwd=ROOT, capture_output=True, text=True
    )

    report.extend([
        f"\nCommand: {command!r}",
        result.stdout,
        result.stderr,
        f"Exit code: {result.returncode}",
    ])

    if result.returncode != 0:
        exit_code = 1

report.append(f"Final exit code: {exit_code}")

output = "\n".join(report)
Path(__file__).with_name("evidence.txt").write_text(
    output + "\n", encoding="utf-8"
)

print(output)
sys.exit(exit_code)
