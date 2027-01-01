import random

EMPTY = 0
TREE = 1
FIRE = 2


class Grid:
    def __init__(self, cols, rows, initial_tree_density=0):
        self.cols = cols
        self.rows = rows
        self.cells = [
            [TREE if random.random() < initial_tree_density else EMPTY for _ in range(rows)]
            for _ in range(cols)
        ]
        self.burnt_at = {}
        self.steps = 0

    def neighbors(self, x, y):
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                nx, ny = x + dx, y + dy
                if (dx or dy) and 0 <= nx < self.cols and 0 <= ny < self.rows:
                    yield nx, ny

    def count(self, state):
        return sum(column.count(state) for column in self.cells)
