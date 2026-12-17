
import pytest

from environment.grid import Grid
from evaluation.benchmark import run_benchmark
from evaluation.metrics import compare_algorithms


def test_benchmark_returns_three_algorithms():
    grid = Grid(5, 5, (0, 0), (4, 4))

    results = run_benchmark(grid, repetitions=2)

    assert len(results) == 3
    assert set(results["Algorithm"]) == {"BFS", "DFS", "A*"}


def test_benchmark_metrics_exist():
    grid = Grid(5, 5, (0, 0), (4, 4))

    results = run_benchmark(grid, repetitions=1)

    expected = [
        "Execution Time (ms)",
        "Nodes Expanded",
        "Path Length",
        "Memory (KB)",
        "Success"
    ]

    for column in expected:
        assert column in results.columns


def test_all_algorithms_find_path():
    grid = Grid(5, 5, (0, 0), (4, 4))

    results = run_benchmark(grid, repetitions=1)

    assert results["Success"].all()


def test_invalid_repetitions():
    grid = Grid(5, 5, (0, 0), (4, 4))

    with pytest.raises(ValueError):
        run_benchmark(grid, repetitions=0)


def test_algorithm_comparison():
    grid = Grid(5, 5, (0, 0), (4, 4))

    results = run_benchmark(grid, repetitions=1)
    comparison = compare_algorithms(results)

    assert "Fastest Algorithm" in comparison
    assert "Fewest Nodes Expanded" in comparison
    assert "Shortest Path" in comparison
