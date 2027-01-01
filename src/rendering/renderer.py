import pygame

from config import SIM_EMPTY, SIM_FIRE, SIM_PADDING, SIM_TREE
from simulation.grid import EMPTY, FIRE, TREE

COLORS = {EMPTY: SIM_EMPTY, TREE: SIM_TREE, FIRE: SIM_FIRE}


class Renderer:
    def __init__(self, grid):
        self.grid = grid

    def draw(self, surface, area_width, area_height):
        size = self.grid.size
        available = min(area_width, area_height) - SIM_PADDING * 2
        cell_size = max(1, available // size)
        offset_x = (area_width - cell_size * size) // 2
        offset_y = (area_height - cell_size * size) // 2

        for x in range(size):
            for y in range(size):
                rect = (offset_x + x * cell_size, offset_y + y * cell_size, cell_size, cell_size)
                pygame.draw.rect(surface, COLORS[self.grid.cells[x][y]], rect)
