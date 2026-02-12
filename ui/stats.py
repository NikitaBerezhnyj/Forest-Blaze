import pygame
from config import *

class Stats:
    def __init__(self, x, y, width, height):
        self.rect = pygame.Rect(x, y, width, height)
        self.font_stat = pygame.font.SysFont(None, FONT_SIZE_BODY)
        self.line_spacing = 4 

    def draw(self, surface, grid):
        trees = 0
        fires = 0
        empty = 0
        
        for row in grid.cells:
            for cell in row:
                if cell == 0:
                    empty += 1
                elif cell == 1:
                    trees += 1
                elif cell == 2:
                    fires += 1
        
        total = grid.size * grid.size
        
        y_offset = self.rect.y + SPACE_MD
        x_offset = self.rect.x
        
        line_height = self.font_stat.get_height() + self.line_spacing
        
        tree_text = self.font_stat.render(
            f"Trees: {trees} ({trees/total*100:.1f}%)", True, COLOR_TREE
        )
        surface.blit(tree_text, (x_offset, y_offset))
        
        fire_text = self.font_stat.render(
            f"Fires: {fires} ({fires/total*100:.1f}%)", True, COLOR_FIRE
        )
        surface.blit(fire_text, (x_offset, y_offset + line_height))
        
        empty_text = self.font_stat.render(
            f"Empty: {empty} ({empty/total*100:.1f}%)", True, TEXT_SECONDARY
        )
        surface.blit(empty_text, (x_offset, y_offset + line_height * 2))
        
        total_text = self.font_stat.render(
            f"Total cells: {total}", True, TEXT_PRIMARY
        )
        surface.blit(total_text, (x_offset, y_offset + line_height * 3))
