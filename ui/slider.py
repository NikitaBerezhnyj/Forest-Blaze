import pygame

class Slider:
    def __init__(self, x, y, width, min_val, max_val, value, label, tooltip=""):
        self.rect = pygame.Rect(x, y, width, 6)
        self.handle_radius = 8
        self.min = min_val
        self.max = max_val
        self.value = value
        self.label = label
        self.tooltip = tooltip
        self.dragging = False
        self.hovered = False
        
        self.tooltip_font = pygame.font.SysFont(None, 18)
    
    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self._handle_rect().collidepoint(event.pos):
                self.dragging = True
        elif event.type == pygame.MOUSEBUTTONUP:
            self.dragging = False
        elif event.type == pygame.MOUSEMOTION:
            handle_rect = self._handle_rect()
            self.hovered = handle_rect.collidepoint(event.pos)
            
            if self.dragging:
                x = max(self.rect.left, min(event.pos[0], self.rect.right))
                ratio = (x - self.rect.left) / self.rect.width
                self.value = self.min + ratio * (self.max - self.min)
    
    def draw(self, surface, font, label_override=None):
        label_text = label_override if label_override else self.label
        label_surf = font.render(f"{label_text}: {self.value:.4f}", True, (220, 220, 220))
        surface.blit(label_surf, (self.rect.x, self.rect.y - 22))
        
        pygame.draw.rect(surface, (100, 100, 100), self.rect)
        
        handle_color = (220, 220, 220) if self.hovered else (200, 200, 200)
        pygame.draw.circle(surface, handle_color, self._handle_rect().center, self.handle_radius)
        
        if self.hovered and self.tooltip:
            self._draw_tooltip(surface)
    
    def _draw_tooltip(self, surface):
        tooltip_surf = self.tooltip_font.render(self.tooltip, True, (255, 255, 255))
        padding = 8
        tooltip_width = tooltip_surf.get_width() + padding * 2
        tooltip_height = tooltip_surf.get_height() + padding * 2
        
        tooltip_x = self.rect.centerx - tooltip_width // 2
        tooltip_y = self.rect.y - tooltip_height - 10
        
        tooltip_rect = pygame.Rect(tooltip_x, tooltip_y, tooltip_width, tooltip_height)
        
        pygame.draw.rect(surface, (50, 50, 60), tooltip_rect, border_radius=6)
        pygame.draw.rect(surface, (120, 120, 140), tooltip_rect, 1, border_radius=6)
       
        text_pos = (tooltip_x + padding, tooltip_y + padding)
        surface.blit(tooltip_surf, text_pos)
    
    def _handle_rect(self):
        ratio = (self.value - self.min) / (self.max - self.min)
        x = self.rect.left + ratio * self.rect.width
        return pygame.Rect(x - 8, self.rect.centery - 8, 16, 16)