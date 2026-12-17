
import time
import tracemalloc

import pandas as pd

from algorithms.bfs import bfs
from algorithms.dfs import dfs
from algorithms.astar import astar


ALGORITHMS = {
    "BFS": bfs,
    "DFS": dfs,
    "A*": astar
}


def run_benchmark(grid, repetitions=5):
    if repetitions < 1:
        raise ValueError("Repetitions must be at least 1")

    results = []

    for name, algorithm in ALGORITHMS.items():
        times = []
        memory_values = []
        final_result = None

        for _ in range(repetitions):
            tracemalloc.start()
            start_time = time.perf_counter()

            result = algorithm(grid)

            elapsed = (time.perf_counter() - start_time) * 1000

            _, peak_memory = tracemalloc.get_traced_memory()
            tracemalloc.stop()

            times.append(elapsed)
            memory_values.append(peak_memory / 1024)
            final_result = result

        results.append({
            "Algorithm": name,
            "Execution Time (ms)": round(
                sum(times) / len(times), 4
            ),
            "Nodes Expanded": final_result["nodes_expanded"],
            "Path Length": final_result["path_length"],
            "Memory (KB)": round(
                sum(memory_values) / len(memory_values), 2
            ),
            "Success": final_result["success"]
        })

    return pd.DataFrame(results)


if __name__ == "__main__":
    from environment.grid import Grid

    grid = Grid(
        rows=20,
        cols=20,
        start=(0, 0),
        goal=(19, 19),
        obstacles={
            (1, 1), (2, 2), (3, 3),
            (4, 4), (5, 5), (6, 6),
            (7, 7), (8, 8), (9, 9)
        }
    )

    print(run_benchmark(grid))
