"""Run focused AVL tests and save reproducible evidence."""

import argparse
import platform
import shlex
import subprocess
import sys
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[2]
WORK = Path(__file__).resolve().parent

TARGETS = ['tests/test_r24_t006_traversal_contract.py', 'tests/test_data_structures.py::TestAvlTree', 'tests/test_avl_tree_refactor.py']


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "mode",
        nargs="?",
        choices=("baseline", "evidence"),
        default="evidence",
    )

    args = parser.parse_args()

    command = [
        sys.executable,
        "-m",
        "pytest",
        "-v",
        "-s",
        *TARGETS,
    ]

    result = subprocess.run(
        command,
        cwd=ROOT,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )

    report = (
        f"Mode: {args.mode}\n"
        f"Python: {platform.python_version()}\n"
        f"Pytest: {pytest.__version__}\n"
        f"Command: {shlex.join(command)}\n"
        f"Exit code: {result.returncode}\n\n"
        f"{result.stdout}"
    )

    output = WORK / f"{args.mode}.txt"
    output.write_text("\n".join(line.rstrip() for line in report.splitlines()) + "\n", encoding="utf-8")

    print(report)
    print(f"Evidence saved: {output}")

    return result.returncode


if __name__ == "__main__":
    sys.exit(main())
