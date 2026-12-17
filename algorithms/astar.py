
import heapq
from typing import Optional

from environment.grid import Grid, Position


def heuristic(a: Position, b: Position) -> int:
    """Manhattan distance."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def astar(grid: Grid) -> dict:
    start = grid.start
    goal = grid.goal

    priority_queue = [(heuristic(start, goal), 0, start)]

    parent = {start: None}
    g_score = {start: 0}
    closed = set()

    nodes_expanded = 0

    while priority_queue:
        _, current_cost, current = heapq.heappop(priority_queue)

        if current in closed:
            continue

        closed.add(current)
        nodes_expanded += 1

        if current == goal:
            break

        for neighbor in grid.get_neighbors(current):
            tentative_g = current_cost + 1

            if tentative_g < g_score.get(neighbor, float("inf")):
                g_score[neighbor] = tentative_g
                parent[neighbor] = current

                f_score = tentative_g + heuristic(neighbor, goal)

                heapq.heappush(
                    priority_queue,
                    (f_score, tentative_g, neighbor)
                )

    if goal not in closed:
        return {
            "algorithm": "A*",
            "path": [],
            "path_length": 0,
            "nodes_expanded": nodes_expanded,
            "success": False
        }

    path = []
    current: Optional[Position] = goal

    while current is not None:
        path.append(current)
        current = parent[current]

    path.reverse()

    return {
        "algorithm": "A*",
        "path": path,
        "path_length": len(path) - 1,
        "nodes_expanded": nodes_expanded,
        "success": True
    }
