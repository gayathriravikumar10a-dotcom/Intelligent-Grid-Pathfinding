
from environment.grid import Grid
from evaluation.benchmark import run_benchmark
from pathlib import Path

grid = Grid(
    30, 30,
    (0, 0),
    (29, 29),
    obstacles={(r, 15) for r in range(25)}
)

results = run_benchmark(grid, repetitions=10)

Path("results").mkdir(exist_ok=True)
results.to_csv("results/benchmark_results.csv", index=False)

print("\nBENCHMARK RESULTS")
print(results.to_string(index=False))
print("\nResults saved successfully!")
