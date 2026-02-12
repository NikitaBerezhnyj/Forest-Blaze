import pygame

class Renderer:
    def __init__(self, screen, grid, cell_size, colors, offset_x=0, offset_y=0):
        self.screen = screen
        self.grid = grid
        self.cell_size = cell_size
        self.colors = colors
        self.offset_x = offset_x
        self.offset_y = offset_y
    
    def draw(self):
        for x in range(self.grid.size):
            for y in range(self.grid.size):
                state = self.grid.cells[x][y]
                color = self.colors[state]
                rect = pygame.Rect(
                    self.offset_x + x * self.cell_size,
                    self.offset_y + y * self.cell_size,
                    self.cell_size,
                    self.cell_size
                )
                pygame.draw.rect(self.screen, color, rect)
