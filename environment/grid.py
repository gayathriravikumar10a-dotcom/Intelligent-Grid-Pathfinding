
from typing import List, Tuple, Set

Position = Tuple[int, int]


class Grid:
    def __init__(
        self,
        rows: int = 15,
        cols: int = 15,
        start: Position = (0, 0),
        goal: Position = (14, 14),
        obstacles: Set[Position] = None
    ):
        if rows <= 0 or cols <= 0:
            raise ValueError("Grid dimensions must be positive")

        self.rows = rows
        self.cols = cols
        self.start = start
        self.goal = goal
        self.obstacles = obstacles or set()

        if not self.is_valid(start) or not self.is_valid(goal):
            raise ValueError("Start and goal must be inside the grid")

        if start == goal:
            raise ValueError("Start and goal must be different")

        if start in self.obstacles or goal in self.obstacles:
            raise ValueError("Start and goal cannot be obstacles")

    def is_valid(self, position: Position) -> bool:
        row, col = position
        return 0 <= row < self.rows and 0 <= col < self.cols

    def is_walkable(self, position: Position) -> bool:
        return self.is_valid(position) and position not in self.obstacles

    def get_neighbors(self, position: Position) -> List[Position]:
        row, col = position

        directions = [
            (-1, 0),
            (1, 0),
            (0, -1),
            (0, 1)
        ]

        neighbors = []

        for dr, dc in directions:
            neighbor = (row + dr, col + dc)

            if self.is_walkable(neighbor):
                neighbors.append(neighbor)

        return neighbors

    def display(self):
        for r in range(self.rows):
            line = []

            for c in range(self.cols):
                position = (r, c)

                if position == self.start:
                    line.append("S")
                elif position == self.goal:
                    line.append("G")
                elif position in self.obstacles:
                    line.append("#")
                else:
                    line.append(".")

            print(" ".join(line))
