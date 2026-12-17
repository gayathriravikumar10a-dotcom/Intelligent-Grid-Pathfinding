
from environment.grid import Grid
from algorithms.bfs import bfs


def test_bfs_finds_path():
    grid = Grid(5, 5, (0, 0), (4, 4))
    result = bfs(grid)

    assert result["success"] is True
    assert result["path"][0] == grid.start
    assert result["path"][-1] == grid.goal


def test_bfs_shortest_path():
    grid = Grid(5, 5, (0, 0), (4, 4))
    result = bfs(grid)

    assert result["path_length"] == 8


def test_bfs_with_obstacles():
    grid = Grid(
        5, 5, (0, 0), (4, 4),
        {(1, 0), (1, 1), (1, 2)}
    )

    result = bfs(grid)
    assert result["success"] is True


def test_bfs_no_path():
    grid = Grid(
        3, 3, (0, 0), (2, 2),
        {(0, 1), (1, 0)}
    )

    result = bfs(grid)

    assert result["success"] is False
    assert result["path"] == []


def test_bfs_start_and_goal():
    grid = Grid(3, 3, (0, 0), (2, 2))
    result = bfs(grid)

    assert result["path"][0] == (0, 0)
    assert result["path"][-1] == (2, 2)


def test_bfs_nodes_expanded():
    grid = Grid(5, 5, (0, 0), (4, 4))
    result = bfs(grid)

    assert result["nodes_expanded"] > 0
