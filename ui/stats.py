import pygame

class Stats:
    def __init__(self, x, y, width, height):
        self.rect = pygame.Rect(x, y, width, height)
        self.font_title = pygame.font.SysFont(None, 26)
        self.font_stat = pygame.font.SysFont(None, 22)
        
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
        
        y_offset = self.rect.y + 50
        
        tree_text = self.font_stat.render(f"Trees: {trees} ({trees/total*100:.1f}%)", True, (100, 220, 100))
        surface.blit(tree_text, (self.rect.x, y_offset))
        
        fire_text = self.font_stat.render(f"Fires: {fires} ({fires/total*100:.1f}%)", True, (255, 120, 80))
        surface.blit(fire_text, (self.rect.x, y_offset + 30))
        
        empty_text = self.font_stat.render(f"Empty: {empty} ({empty/total*100:.1f}%)", True, (160, 160, 160))
        surface.blit(empty_text, (self.rect.x, y_offset + 60))
        
        total_text = self.font_stat.render(f"Total cells: {total}", True, (200, 200, 200))
        surface.blit(total_text, (self.rect.x, y_offset + 90))