import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SOURCE = Path("algorithms/searching/search_range.py")
TEST = Path("tests/test_search_range_mutation.py")
CASE = f"{TEST}::test_search_range_left_boundary"


def run(cwd, target):
    command = [sys.executable, "-m", "pytest", "-v", str(target)]
    print("Command:", " ".join(command), flush=True)

    result = subprocess.run(
        command, cwd=cwd, capture_output=True, text=True
    )
    print(result.stdout)
    print(result.stderr)
    print("Exit code:", result.returncode)
    return result


def main():
    print("Python:", sys.version)
    print("pytest:", pytest.__version__)

    original = run(ROOT, TEST)
    assert original.returncode == 0
    assert "7 passed" in original.stdout

    print("Input: [8, 8], target: 8")
    print("Expected original output: [0, 1]")

    with tempfile.TemporaryDirectory() as directory:
        temp = Path(directory)

        shutil.copytree(ROOT / "algorithms", temp / "algorithms")
        shutil.copy2(ROOT / "pyproject.toml", temp)
        (temp / "tests").mkdir()
        shutil.copy2(ROOT / TEST, temp / TEST)

        source = temp / SOURCE
        text = source.read_text()

        old = "if target <= nums[mid]:"
        new = "if target < nums[mid]:"

        assert text.count(old) == 1
        source.write_text(text.replace(old, new, 1))

        result = run(temp, CASE)

        assert result.returncode == 1
        assert "1 failed" in result.stdout
        assert "assert [1, 1] == [0, 1]" in result.stdout

    print("Mutation detected: True")
    print("Original output: [0, 1]")
    print("Mutant output: [1, 1]")
    print("Production source remains unchanged.")
    print("Final verification: PASS")


if __name__ == "__main__":
    main()
