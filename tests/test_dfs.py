
import pytest

from environment.grid import Grid
from algorithms.dfs import dfs


def test_dfs_finds_path():
    grid = Grid(5, 5, (0, 0), (4, 4))
    result = dfs(grid)

    assert result["success"] is True
    assert result["path"][0] == grid.start
    assert result["path"][-1] == grid.goal


def test_dfs_valid_path():
    grid = Grid(5, 5, (0, 0), (4, 4))
    result = dfs(grid)

    for position in result["path"]:
        assert grid.is_walkable(position)

    for first, second in zip(result["path"], result["path"][1:]):
        assert abs(first[0] - second[0]) + abs(first[1] - second[1]) == 1


def test_dfs_with_obstacles():
    grid = Grid(
        5, 5, (0, 0), (4, 4),
        {(1, 0), (1, 1), (1, 2)}
    )

    result = dfs(grid)
    assert result["success"] is True


def test_dfs_no_path():
    grid = Grid(
        3, 3, (0, 0), (2, 2),
        {(0, 1), (1, 0)}
    )

    result = dfs(grid)

    assert result["success"] is False
    assert result["path"] == []


def test_dfs_nodes_expanded():
    grid = Grid(5, 5, (0, 0), (4, 4))
    result = dfs(grid)

    assert result["nodes_expanded"] > 0


def test_dfs_path_length():
    grid = Grid(5, 5, (0, 0), (4, 4))
    result = dfs(grid)

    assert result["path_length"] == len(result["path"]) - 1
