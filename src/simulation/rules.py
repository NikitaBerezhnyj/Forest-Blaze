import random

from config import STUMP_STEPS

from .grid import EMPTY, FIRE, TREE


class Simulation:
    def __init__(self, grid, params):
        self.grid = grid
        self.params = params

    def step(self):
        grid = self.grid
        grid.steps += 1
        new_cells = [column[:] for column in grid.cells]

        if random.random() < self.params["p_lightning"]:
            x = random.randrange(grid.cols)
            y = random.randrange(grid.rows)
            if grid.cells[x][y] == TREE:
                new_cells[x][y] = FIRE

        for x in range(grid.cols):
            for y in range(grid.rows):
                state = grid.cells[x][y]

                if state == EMPTY:
                    if random.random() < self.params["p_grow"]:
                        new_cells[x][y] = TREE

                elif state == FIRE:
                    new_cells[x][y] = EMPTY
                    grid.burnt_at[x, y] = grid.steps
                    for nx, ny in grid.neighbors(x, y):
                        if grid.cells[nx][ny] == TREE and random.random() < self.params["p_spread"]:
                            new_cells[nx][ny] = FIRE

        grid.burnt_at = {cell: step for cell, step in grid.burnt_at.items() if grid.steps - step < STUMP_STEPS}
        grid.cells = new_cells
