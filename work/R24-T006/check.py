from pathlib import Path
import subprocess
import sys

import pytest


ROOT = Path(__file__).resolve().parents[2]
WORK = Path(__file__).resolve().parent

if len(sys.argv) != 2 or sys.argv[1] not in (
    "baseline", "evidence"
):
    sys.exit("Usage: check.py baseline|evidence")

phase = sys.argv[1]

command = [
    sys.executable,
    "-m",
    "pytest",
    "-v",
    "-s",
    "tests/test_avl_tree_refactor.py",
    "tests/test_data_structures.py::TestAvlTree",
]

result = subprocess.run(
    command,
    cwd=ROOT,
    capture_output=True,
    text=True,
)

report = "\n".join([
    "R24-T006 - AVL Tree Refactoring",
    f"Phase: {phase}",
    f"Python version: {sys.version}",
    f"Pytest version: {pytest.__version__}",
    f"Command: {command!r}",
    "",
    result.stdout,
    result.stderr,
    f"Final exit code: {result.returncode}",
])

(WORK / f"{phase}.txt").write_text(
    report + "\n",
    encoding="utf-8",
)

print(report)
sys.exit(result.returncode)
