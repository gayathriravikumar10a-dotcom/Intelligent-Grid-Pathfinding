
from environment.grid import Grid
from algorithms.astar import astar, heuristic


def test_astar_finds_path():
    grid = Grid(5, 5, (0, 0), (4, 4))
    result = astar(grid)

    assert result["success"] is True


def test_astar_shortest_path():
    grid = Grid(5, 5, (0, 0), (4, 4))
    result = astar(grid)

    assert result["path_length"] == 8


def test_astar_with_obstacles():
    grid = Grid(
        5, 5, (0, 0), (4, 4),
        {(1, 0), (1, 1), (1, 2)}
    )

    result = astar(grid)

    assert result["success"] is True


def test_astar_no_path():
    grid = Grid(
        3, 3, (0, 0), (2, 2),
        {(0, 1), (1, 0)}
    )

    result = astar(grid)

    assert result["success"] is False


def test_astar_heuristic():
    assert heuristic((0, 0), (3, 4)) == 7


def test_astar_valid_path():
    grid = Grid(5, 5, (0, 0), (4, 4))
    result = astar(grid)

    for position in result["path"]:
        assert grid.is_walkable(position)

    assert result["path"][0] == grid.start
    assert result["path"][-1] == grid.goal


def test_astar_nodes_expanded():
    grid = Grid(5, 5, (0, 0), (4, 4))
    result = astar(grid)

    assert result["nodes_expanded"] > 0
