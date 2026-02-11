import random
from .grid import EMPTY, TREE, FIRE

class Simulation:
    def __init__(self, grid, params):
        self.grid = grid
        self.params = params

    def step(self):
        size = self.grid.size
        new_cells = [row[:] for row in self.grid.cells]
        
        if random.random() < self.params["p_lightning"]:
            lx = random.randrange(size)
            ly = random.randrange(size)
            if self.grid.cells[lx][ly] == TREE:
                new_cells[lx][ly] = FIRE

        for x in range(size):
            for y in range(size):
                state = self.grid.cells[x][y]

                if state == EMPTY:
                    if random.random() < self.params["p_grow"]:
                        new_cells[x][y] = TREE

                elif state == TREE:
                    for nx, ny in self.grid.neighbors(x, y):
                        if self.grid.cells[nx][ny] == FIRE:
                            if random.random() < self.params["p_spread"]:
                                new_cells[x][y] = FIRE
                                break 

                elif state == FIRE:
                    new_cells[x][y] = EMPTY

        self.grid.cells = new_cells
