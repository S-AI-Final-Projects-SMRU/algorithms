from pathlib import Path
import subprocess
import sys

import pytest


ROOT = Path(__file__).resolve().parents[2]

command = [
    sys.executable,
    "-m",
    "pytest",
    "-v",
    "-s",
    "tests/test_maximum_flow_failure.py",
    "tests/test_graph.py",
    "-k",
    "maximum_flow",
]

result = subprocess.run(
    command,
    cwd=ROOT,
    capture_output=True,
    text=True,
)

report = "\n".join([
    "R24-T008 - Maximum Flow Failure Paths",
    f"Python version: {sys.version}",
    f"Pytest version: {pytest.__version__}",
    f"Command: {command!r}",
    "",
    result.stdout,
    result.stderr,
    f"Final exit code: {result.returncode}",
])

Path(__file__).with_name("evidence.txt").write_text(
    report + "\n", encoding="utf-8"
)

print(report)
sys.exit(result.returncode)
