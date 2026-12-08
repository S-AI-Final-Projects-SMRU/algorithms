"""Verify A* correctness and measure scaling on linear graphs."""

import random
import subprocess
import sys
from copy import deepcopy
from pathlib import Path
from statistics import median
from time import perf_counter_ns
from unittest.mock import patch

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from algorithms.graph.a_star import a_star
import heapq


def experiment():
    print(f"Python: {sys.version}")
    print(f"pytest: {pytest.__version__}")
    print("Seed: 42")
    print("Input size: V vertices, E = V - 1 edges")
    print("Repetitions: 5 per size")
    print("Heuristic: zero")

    for size in (100, 500, 1000):
        timings = []
        expected_work = size * (size + 1) // 2 - 1

        for repetition in range(5):
            rng = random.Random(42 + repetition)
            weights = [rng.randint(1, 10) for _ in range(size - 1)]

            graph = {
                i: [(i + 1, weights[i])]
                for i in range(size - 1)
            }
            graph[size - 1] = []

            original = deepcopy(graph)
            expected = (list(range(size)), sum(weights))

            start = perf_counter_ns()
            actual = a_star(graph, 0, size - 1, lambda n: 0)
            elapsed = perf_counter_ns() - start

            assert actual == expected
            assert graph == original
            timings.append(elapsed / 1_000_000)

            # Count operations separately from timing.
            copied = 0
            pushes = 0
            original_push = heapq.heappush

            def counted_push(heap, entry):
                nonlocal copied, pushes
                if pushes > 0:
                    copied += len(entry[3])
                pushes += 1
                return original_push(heap, entry)

            with patch.object(heapq, "heappush", counted_push):
                measured = a_star(graph, 0, size - 1, lambda n: 0)

            assert measured == expected
            assert graph == original
            assert pushes == size
            assert copied == expected_work

            print(
                f"V={size}, repetition={repetition + 1}, "
                f"expected_cost={expected[1]}, actual_cost={actual[1]}, "
                f"expected_path_length={size}, actual_path_length={len(actual[0])}, "
                f"pushes={pushes}, copied_elements={copied}, "
                f"time_ms={timings[-1]:.6f}, correctness=PASS"
            )

        print(
            f"V={size}: median={median(timings):.6f} ms, "
            f"range=[{min(timings):.6f}, {max(timings):.6f}] ms"
        )

    print("All 15 measured cases passed correctness checks.")


def main():
    experiment()

    command = [
        sys.executable,
        "-m",
        "pytest",
        "-v",
        "tests/test_a_star.py",
    ]

    print("Command:", " ".join(command), flush=True)
    result = subprocess.run(command, cwd=ROOT)
    print(f"pytest exit code: {result.returncode}")
    return result.returncode


if __name__ == "__main__":
    sys.exit(main())
