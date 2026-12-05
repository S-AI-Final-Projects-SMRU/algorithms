from pathlib import Path
import subprocess
import sys

import pytest


ROOT = Path(__file__).resolve().parents[2]
WORK = Path(__file__).resolve().parent

command = [
    sys.executable,
    "-m",
    "pytest",
    "-v",
    "-s",
    "tests/test_insertion_sort_repeatability.py",
]

result = subprocess.run(
    command,
    cwd=ROOT,
    capture_output=True,
    text=True,
)

evidence = [
    "R24-T005 - Insertion Sort Repeatability",
    "",
    "Command: python3 work/R24-T005/check.py",
    f"Python version: {sys.version}",
    f"Pytest version: {pytest.__version__}",
    f"Focused pytest command: {command!r}",
    "External dependencies: None",
    "",
    result.stdout,
    result.stderr,
    f"Final exit code: {result.returncode}",
]

report = "\n".join(evidence) + "\n"

(WORK / "evidence.txt").write_text(
    report,
    encoding="utf-8",
)

print(report)

sys.exit(result.returncode)
