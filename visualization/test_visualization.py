
from environment.grid import Grid
from algorithms.bfs import bfs
from visualization.grid_visualizer import visualize_grid

grid = Grid(
    10, 10,
    (0, 0),
    (9, 9),
    obstacles={(r, 5) for r in range(7)}
)

result = bfs(grid)
visualize_grid(grid, result, "BFS Pathfinding")
