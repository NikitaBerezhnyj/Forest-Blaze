import pygame

class Renderer:
    def __init__(self, screen, grid, cell_size, colors):
        self.screen = screen
        self.grid = grid
        self.cell_size = cell_size
        self.colors = colors

    def draw(self):
        for x in range(self.grid.size):
            for y in range(self.grid.size):
                state = self.grid.cells[x][y]
                color = self.colors[state]

                rect = pygame.Rect(
                    x * self.cell_size,
                    y * self.cell_size,
                    self.cell_size,
                    self.cell_size
                )
                pygame.draw.rect(self.screen, color, rect)
