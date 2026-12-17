
from collections import deque
from typing import Optional

from environment.grid import Grid, Position


def bfs(grid: Grid) -> dict:
    queue = deque([grid.start])

    visited = {grid.start}
    parent = {grid.start: None}

    nodes_expanded = 0

    while queue:
        current = queue.popleft()
        nodes_expanded += 1

        if current == grid.goal:
            break

        for neighbor in grid.get_neighbors(current):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                queue.append(neighbor)

    if grid.goal not in visited:
        return {
            "algorithm": "BFS",
            "path": [],
            "path_length": 0,
            "nodes_expanded": nodes_expanded,
            "success": False
        }

    path = []
    current: Optional[Position] = grid.goal

    while current is not None:
        path.append(current)
        current = parent[current]

    path.reverse()

    return {
        "algorithm": "BFS",
        "path": path,
        "path_length": len(path) - 1,
        "nodes_expanded": nodes_expanded,
        "success": True
    }
