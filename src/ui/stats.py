import pygame
from config import (
    FONT_SIZE_BODY,
    SIM_FIRE,
    SIM_TREE,
    SPACE_MD,
    TEXT_PRIMARY,
    TEXT_SECONDARY,
)
from simulation.grid import EMPTY, FIRE, TREE

class Stats:
    def __init__(self):
        self.position = (0, 0)
        self.font_stat = pygame.font.SysFont(None, FONT_SIZE_BODY)
        self.line_spacing = 4 

    def draw(self, surface, grid):
        trees = sum(row.count(TREE) for row in grid.cells)
        fires = sum(row.count(FIRE) for row in grid.cells)
        empty = sum(row.count(EMPTY) for row in grid.cells)
        
        total = grid.size * grid.size
        
        y_offset = self.position[1] + SPACE_MD
        x_offset = self.position[0]
        
        line_height = self.font_stat.get_height() + self.line_spacing
        
        tree_text = self.font_stat.render(
            f"Trees: {trees} ({trees/total*100:.1f}%)", True, SIM_TREE
        )
        surface.blit(tree_text, (x_offset, y_offset))
        
        fire_text = self.font_stat.render(
            f"Fires: {fires} ({fires/total*100:.1f}%)", True, SIM_FIRE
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
