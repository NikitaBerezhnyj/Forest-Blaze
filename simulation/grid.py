import random

EMPTY = 0
TREE = 1
FIRE = 2

class Grid:
    def __init__(self, size, initial_tree_density=0):
        self.size = size
        self.cells = [
            [EMPTY for _ in range(size)]
            for _ in range(size)
        ]
        
        for x in range(size):
            for y in range(size):
                if random.random() < initial_tree_density:
                    self.cells[x][y] = TREE
    
    def neighbors(self, x, y):
        for dx in [-1, 0, 1]:
            for dy in [-1, 0, 1]:
                if dx == 0 and dy == 0:
                    continue
                nx, ny = x + dx, y + dy
                
                if 0 <= nx < self.size and 0 <= ny < self.size:
                    yield nx, ny