
import pytest
from environment.grid import Grid


def test_grid_creation():
    grid = Grid(5, 5, (0, 0), (4, 4))
    assert grid.rows == 5
    assert grid.cols == 5


def test_valid_position():
    grid = Grid(5, 5, (0, 0), (4, 4))
    assert grid.is_valid((2, 2))
    assert not grid.is_valid((5, 5))


def test_obstacle_detection():
    grid = Grid(
        5, 5, (0, 0), (4, 4),
        obstacles={(1, 1)}
    )
    assert not grid.is_walkable((1, 1))
    assert grid.is_walkable((2, 2))


def test_neighbors():
    grid = Grid(5, 5, (0, 0), (4, 4))
    neighbors = grid.get_neighbors((0, 0))

    assert set(neighbors) == {(1, 0), (0, 1)}


def test_obstacle_blocks_movement():
    grid = Grid(
        5, 5, (0, 0), (4, 4),
        obstacles={(1, 0)}
    )
    assert (1, 0) not in grid.get_neighbors((0, 0))


def test_invalid_start():
    with pytest.raises(ValueError):
        Grid(5, 5, (-1, 0), (4, 4))


def test_start_cannot_be_obstacle():
    with pytest.raises(ValueError):
        Grid(5, 5, (0, 0), (4, 4), {(0, 0)})


def test_start_and_goal_different():
    with pytest.raises(ValueError):
        Grid(5, 5, (0, 0), (0, 0))
