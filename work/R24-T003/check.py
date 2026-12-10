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
    "tests/test_meeting_rooms.py",
]

result = subprocess.run(
    command,
    cwd=ROOT,
    capture_output=True,
    text=True,
)

evidence = "\n".join([
    "R24-T003 - Meeting Rooms Verification",
    "",
    "Command: python3 work/R24-T003/check.py",
    f"Python version: {sys.version}",
    f"Pytest version: {pytest.__version__}",
    f"Focused pytest command: {command!r}",
    "",
    result.stdout,
    result.stderr,
    f"Exit code: {result.returncode}",
]) + "\n"

(WORK / "evidence.txt").write_text(
    evidence,
    encoding="utf-8",
)

print(evidence)

sys.exit(result.returncode)