
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap


def visualize_grid(grid, result, title=None):
    matrix = [
        [0 for _ in range(grid.cols)]
        for _ in range(grid.rows)
    ]

    for r, c in grid.obstacles:
        matrix[r][c] = 1

    for r, c in result["path"]:
        matrix[r][c] = 2

    matrix[grid.start[0]][grid.start[1]] = 3
    matrix[grid.goal[0]][grid.goal[1]] = 4

    cmap = ListedColormap([
        "white",
        "black",
        "limegreen",
        "dodgerblue",
        "red"
    ])

    plt.figure(figsize=(8, 8))
    plt.imshow(matrix, cmap=cmap, vmin=0, vmax=4)

    plt.xticks(range(grid.cols))
    plt.yticks(range(grid.rows))
    plt.grid(True, color="gray", linewidth=0.5)

    plt.title(title or result["algorithm"])
    plt.tight_layout()
    plt.show()
