from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

import pytest


ROOT = Path(__file__).resolve().parents[2]
WORK = Path(__file__).resolve().parent

SOURCE = Path("algorithms/linked_list/is_cyclic.py")
TEST = Path("tests/test_node_invariants.py")

command = [
    sys.executable,
    "-m",
    "pytest",
    "-v",
    "-s",
    str(TEST),
]

result = subprocess.run(
    command,
    cwd=ROOT,
    capture_output=True,
    text=True,
)

evidence = [
    "R24-T004 - Node Invariant Verification",
    "",
    "Command: python3 work/R24-T004/check.py",
    f"Python version: {sys.version}",
    f"Pytest version: {pytest.__version__}",
    f"Fixed random seed: 42",
    f"Focused pytest command: {command!r}",
    "",
    result.stdout,
    result.stderr,
    f"Normal test exit code: {result.returncode}",
]

success = result.returncode == 0

if success:
    with tempfile.TemporaryDirectory() as directory:
        temporary = Path(directory)

        shutil.copytree(
            ROOT / "algorithms",
            temporary / "algorithms",
            ignore=shutil.ignore_patterns("__pycache__"),
        )

        (temporary / "tests").mkdir()

        shutil.copy2(
            ROOT / TEST,
            temporary / TEST,
        )

        config = ROOT / "pyproject.toml"

        if config.exists():
            shutil.copy2(config, temporary / config.name)

        mutant = temporary / SOURCE

        original = mutant.read_text(encoding="utf-8")

        old = "self.next: Node | None = None"
        new = "self.next: Node | None = self"

        if original.count(old) != 1:
            evidence.append("Mutation target not found uniquely.")
            success = False

        else:
            mutant.write_text(
                original.replace(old, new, 1),
                encoding="utf-8",
            )

            mutation_command = [
                sys.executable,
                "-m",
                "pytest",
                "-v",
                str(TEST) + "::test_three_distinct_nodes",
            ]

            mutation = subprocess.run(
                mutation_command,
                cwd=temporary,
                capture_output=True,
                text=True,
            )

            detected = (
                mutation.returncode == 1
                and "assert node.next is None" in mutation.stdout
                and "1 failed" in mutation.stdout
            )

            evidence.extend([
                "",
                "Mutation Testing",
                f"Original: {old}",
                f"Mutated: {new}",
                f"Command: {mutation_command!r}",
                "Expected: 1 failed test, exit code 1",
                mutation.stdout,
                mutation.stderr,
                f"Actual exit code: {mutation.returncode}",
                f"Mutation detected: {detected}",
            ])

            success = success and detected

exit_code = 0 if success else 1

evidence.append(f"\nFinal exit code: {exit_code}")

report = "\n".join(evidence) + "\n"

(WORK / "evidence.txt").write_text(
    report,
    encoding="utf-8",
)

print(report)

sys.exit(exit_code)